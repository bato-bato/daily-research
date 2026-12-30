#!/usr/bin/env python3
"""
Daily Research Digest — Thu thập, lọc 2 lớp và tóm tắt bài báo NCKH hằng ngày.

Nguồn dữ liệu:
  1. arXiv Atom API (lọc theo chuyên mục, cửa sổ thời gian UTC cấu hình trong config.yaml)
  2. Hugging Face Daily Papers API (bổ sung tín hiệu upvote & link GitHub)

Lọc 2 lớp:
  - Lớp 1: Lọc cứng theo include_keywords / exclude_keywords bằng regex ranh giới từ.
  - Lớp 2: Dùng LLM (OpenAI / OpenAI-compatible hoặc Gemini) với Structured Output để chọn top bài & tóm tắt tiếng Việt.
"""

from __future__ import annotations

import argparse
import json
import logging
import os
import re
import sys
import time
import xml.etree.ElementTree as ET
from dataclasses import dataclass, field
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any, TypeVar

import requests
import yaml
from dotenv import load_dotenv
from pydantic import BaseModel, Field

# ---------------------------------------------------------------------------
# Hằng số & Cấu hình log
# ---------------------------------------------------------------------------

ARXIV_API_URL = "https://export.arxiv.org/api/query"
ATOM_NS = {
    "atom": "http://www.w3.org/2005/Atom",
    "arxiv": "http://arxiv.org/schemas/atom",
}

LATEST_START_MARKER = "<!-- LATEST_DIGEST_START -->"
LATEST_END_MARKER = "<!-- LATEST_DIGEST_END -->"
ARCHIVE_START_MARKER = "<!-- ARCHIVE_INDEX_START -->"
ARCHIVE_END_MARKER = "<!-- ARCHIVE_INDEX_END -->"

HTTP_HEADERS = {
    "User-Agent": "daily-research-digest/1.0 (+https://github.com/bato-bato/daily-research)"
}

GITHUB_URL_RE = re.compile(
    r"https?://github\.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", re.IGNORECASE
)
ARXIV_ID_RE = re.compile(
    r"(?:abs/|pdf/|arXiv:)?(\d{4}\.\d{4,5}|[a-z\-]+(?:\.[A-Z]{2})?/\d{7})(?:v\d+)?",
    re.IGNORECASE,
)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)-7s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)
logger = logging.getLogger("daily_digest")


# ---------------------------------------------------------------------------
# Data Models
# ---------------------------------------------------------------------------


@dataclass
class Paper:
    paper_id: str
    title: str
    abstract: str
    url: str
    pdf_url: str
    authors: list[str] = field(default_factory=list)
    categories: list[str] = field(default_factory=list)
    published_utc: datetime | None = None
    comment: str = ""
    sources: set[str] = field(default_factory=set)
    hf_upvotes: int = 0
    github_url: str = ""
    project_url: str = ""
    matched_keywords: list[str] = field(default_factory=list)
    rank_score: float = 0.0

    @property
    def published_date_str(self) -> str:
        if self.published_utc is None:
            return "N/A"
        return self.published_utc.strftime("%Y-%m-%d")


TModel = TypeVar("TModel", bound=BaseModel)


class PaperSelectionResponse(BaseModel):
    selected_indices: list[int] = Field(
        default_factory=list,
        description=(
            "Danh sách các số thứ tự nguyên (candidate_index) của tối đa max_papers bài báo "
            "chất lượng và sát chủ đề nhất, xếp theo độ ưu tiên giảm dần."
        ),
    )


class SelectedPaperSummary(BaseModel):
    candidate_index: int = Field(
        description="Chính xác số thứ tự (1, 2, 3...) của bài báo trong danh sách cần tóm tắt."
    )
    problem: str = Field(
        description="Bài toán nghiên cứu cần giải quyết (đúng 1 câu ngắn gọn bằng tiếng Việt)."
    )
    core_idea: str = Field(
        description="Ý tưởng cốt lõi / phương pháp chính (1-2 câu súc tích bằng tiếng Việt)."
    )
    highlights: str = Field(
        description=(
            "Điểm nổi bật: kết quả benchmark chính, ứng dụng thực tế hoặc mã nguồn/dữ liệu mở "
            "(1-2 câu bằng tiếng Việt)."
        )
    )


class DailyDigestResponse(BaseModel):
    selected_papers: list[SelectedPaperSummary] = Field(
        default_factory=list,
        description="Danh sách tóm tắt đầy đủ cho từng bài báo trong lô, giữ nguyên đúng candidate_index.",
    )


# ---------------------------------------------------------------------------
# Hàm tiện ích chung
# ---------------------------------------------------------------------------


def clean_whitespace(text: str | None) -> str:
    if not text:
        return ""
    return " ".join(text.split())


def normalize_arxiv_id(raw: str | None) -> str:
    """Chuẩn hóa arXiv ID, bỏ URL/prefix và bỏ hậu tố version (v1, v2...)."""
    if not raw:
        return ""
    match = ARXIV_ID_RE.search(raw.strip())
    if not match:
        return ""
    return match.group(1)


def extract_github_url(*texts: str) -> str:
    """Tìm link GitHub repo đầu tiên trong các chuỗi văn bản."""
    for text in texts:
        if not text:
            continue
        match = GITHUB_URL_RE.search(text)
        if match:
            url = match.group(0).rstrip(".,);:]}>'\"")
            if url.endswith(".git"):
                url = url[:-4]
            return url
    return ""


def parse_iso_datetime(value: str | None) -> datetime | None:
    if not value:
        return None
    cleaned = value.strip()
    if cleaned.endswith("Z"):
        cleaned = cleaned[:-1] + "+00:00"
    try:
        dt = datetime.fromisoformat(cleaned)
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=timezone.utc)
        return dt.astimezone(timezone.utc)
    except ValueError:
        return None


def compile_keyword_pattern(keyword: str, allow_plural: bool = False) -> re.Pattern[str]:
    """Tạo regex khớp cụm từ không phân biệt hoa/thường, linh hoạt khoảng trắng/gạch ngang."""
    parts = [re.escape(part) for part in re.split(r"[\s\-]+", keyword.strip()) if part]
    if not parts:
        raise ValueError("Từ khóa rỗng trong config.yaml")
    body = r"[\s\-]+".join(parts)
    plural_suffix = r"(?:s)?" if (allow_plural and not keyword.strip().lower().endswith("s")) else ""
    return re.compile(rf"(?<!\w){body}{plural_suffix}(?!\w)", re.IGNORECASE)


def load_config(config_path: Path) -> dict[str, Any]:
    if not config_path.exists():
        raise FileNotFoundError(f"Không tìm thấy file cấu hình: {config_path}")
    with config_path.open("r", encoding="utf-8") as f:
        data = yaml.safe_load(f) or {}
    if not isinstance(data, dict):
        raise ValueError("Nội dung config.yaml không hợp lệ (cần định dạng key-value).")
    return data


def load_seen_papers(path: Path, today_str: str) -> dict[str, str]:
    """Đọc seen_papers.json. Hỗ trợ cả dạng dict {id: date} lẫn list [id, ...]."""
    if not path.exists():
        return {}
    try:
        with path.open("r", encoding="utf-8") as f:
            raw = json.load(f)
    except (json.JSONDecodeError, OSError) as exc:
        logger.warning("Không thể đọc %s (%s). Khởi tạo danh sách rỗng.", path, exc)
        return {}

    if isinstance(raw, dict):
        result: dict[str, str] = {}
        for key, val in raw.items():
            norm_id = normalize_arxiv_id(str(key)) or str(key).strip()
            if norm_id:
                result[norm_id] = str(val) if val else today_str
        return result

    if isinstance(raw, list):
        result = {}
        for item in raw:
            norm_id = normalize_arxiv_id(str(item)) or str(item).strip()
            if norm_id:
                result[norm_id] = today_str
        return result

    logger.warning("Định dạng %s không hỗ trợ. Bắt đầu lại với dữ liệu rỗng.", path)
    return {}


def save_seen_papers(
    path: Path,
    seen: dict[str, str],
    new_ids: list[str],
    today_str: str,
    retention_days: int,
) -> None:
    """Cập nhật seen_papers.json và tự dọn các bản ghi cũ hơn retention_days."""
    updated = dict(seen)
    for pid in new_ids:
        updated[pid] = today_str

    cutoff_date = datetime.strptime(today_str, "%Y-%m-%d").date() - timedelta(days=retention_days)
    pruned: dict[str, str] = {}
    for pid, date_str in sorted(updated.items()):
        try:
            recorded = datetime.strptime(date_str, "%Y-%m-%d").date()
            if recorded >= cutoff_date:
                pruned[pid] = date_str
        except ValueError:
            pruned[pid] = today_str

    with path.open("w", encoding="utf-8") as f:
        json.dump(pruned, f, ensure_ascii=False, indent=2)
        f.write("\n")


def request_with_retry(
    url: str,
    *,
    params: dict[str, Any] | None = None,
    timeout: int = 30,
    retries: int = 3,
    backoff_seconds: float = 2.0,
) -> requests.Response:
    """Gửi GET request có retry với exponential backoff."""
    last_exc: Exception | None = None
    for attempt in range(1, retries + 1):
        try:
            resp = requests.get(url, params=params, headers=HTTP_HEADERS, timeout=timeout)
            if resp.status_code in {429, 500, 502, 503, 504} and attempt < retries:
                wait = backoff_seconds * attempt
                logger.warning(
                    "HTTP %s từ %s (lần %d/%d). Thử lại sau %.1fs...",
                    resp.status_code,
                    url,
                    attempt,
                    retries,
                    wait,
                )
                time.sleep(wait)
                continue
            resp.raise_for_status()
            return resp
        except requests.RequestException as exc:
            last_exc = exc
            if attempt < retries:
                wait = backoff_seconds * attempt
                logger.warning(
                    "Lỗi kết nối %s (lần %d/%d): %s. Thử lại sau %.1fs...",
                    url,
                    attempt,
                    retries,
                    exc,
                    wait,
                )
                time.sleep(wait)
    assert last_exc is not None
    raise last_exc


# ---------------------------------------------------------------------------
# Bước 1: Thu thập dữ liệu (arXiv + Hugging Face Daily Papers)
# ---------------------------------------------------------------------------


def fetch_arxiv_papers(
    categories: list[str],
    lookback_hours: int,
    *,
    page_size: int = 200,
    max_total_results: int = 600,
    timeout: int = 30,
    now_utc: datetime | None = None,
) -> list[Paper]:
    """Kéo danh sách bài báo mới từ arXiv API trong khung lookback_hours (UTC)."""
    if not categories:
        logger.warning("Danh sách chuyên mục arXiv rỗng. Bỏ qua nguồn arXiv.")
        return []

    now_utc = now_utc or datetime.now(timezone.utc)
    cutoff_utc = now_utc - timedelta(hours=lookback_hours)
    query = " OR ".join(f"cat:{cat.strip()}" for cat in categories if cat.strip())

    logger.info(
        "Đang kéo bài từ arXiv [%s] trong %d giờ gần nhất (từ %s UTC)...",
        ", ".join(categories),
        lookback_hours,
        cutoff_utc.strftime("%Y-%m-%d %H:%M"),
    )

    papers: list[Paper] = []
    seen_in_fetch: set[str] = set()
    start = 0

    while start < max_total_results:
        batch_size = min(page_size, max_total_results - start)
        params = {
            "search_query": query,
            "sortBy": "submittedDate",
            "sortOrder": "descending",
            "start": start,
            "max_results": batch_size,
        }

        try:
            resp = request_with_retry(ARXIV_API_URL, params=params, timeout=timeout)
        except requests.RequestException as exc:
            logger.error("Không thể kéo dữ liệu arXiv (start=%d): %s", start, exc)
            break

        try:
            root = ET.fromstring(resp.content)
        except ET.ParseError as exc:
            logger.error("Lỗi phân tích XML từ arXiv (start=%d): %s", start, exc)
            break

        entries = root.findall("atom:entry", ATOM_NS)
        if not entries:
            logger.info("arXiv không trả thêm bài nào ở trang start=%d.", start)
            break

        reached_cutoff = False
        batch_added = 0

        for entry in entries:
            raw_id = entry.findtext("atom:id", default="", namespaces=ATOM_NS)
            if "arxiv.org/api/errors" in raw_id:
                err_msg = clean_whitespace(
                    entry.findtext("atom:summary", default="", namespaces=ATOM_NS)
                )
                logger.warning("arXiv API trả về thông báo lỗi: %s", err_msg)
                continue
            paper_id = normalize_arxiv_id(raw_id)
            if not paper_id:
                continue

            published_dt = parse_iso_datetime(
                entry.findtext("atom:published", default="", namespaces=ATOM_NS)
            )
            if published_dt is not None and published_dt < cutoff_utc:
                reached_cutoff = True
                continue

            if paper_id in seen_in_fetch:
                continue
            seen_in_fetch.add(paper_id)

            title = clean_whitespace(entry.findtext("atom:title", default="", namespaces=ATOM_NS))
            abstract = clean_whitespace(
                entry.findtext("atom:summary", default="", namespaces=ATOM_NS)
            )
            if not title or not abstract:
                continue

            comment = clean_whitespace(
                entry.findtext("arxiv:comment", default="", namespaces=ATOM_NS)
            )
            authors = [
                clean_whitespace(a.findtext("atom:name", default="", namespaces=ATOM_NS))
                for a in entry.findall("atom:author", ATOM_NS)
            ]
            authors = [a for a in authors if a]

            cats = [
                elem.attrib.get("term", "").strip()
                for elem in entry.findall("atom:category", ATOM_NS)
                if elem.attrib.get("term")
            ]

            github_url = extract_github_url(comment, abstract)

            papers.append(
                Paper(
                    paper_id=paper_id,
                    title=title,
                    abstract=abstract,
                    url=f"https://arxiv.org/abs/{paper_id}",
                    pdf_url=f"https://arxiv.org/pdf/{paper_id}",
                    authors=authors,
                    categories=cats,
                    published_utc=published_dt,
                    comment=comment,
                    sources={"arxiv"},
                    github_url=github_url,
                )
            )
            batch_added += 1

        logger.info(
            "  arXiv trang start=%d: nhận %d entry, giữ %d bài trong khung %dh.",
            start,
            len(entries),
            batch_added,
            lookback_hours,
        )

        if reached_cutoff or len(entries) < batch_size:
            break

        start += batch_size
        if start >= max_total_results:
            break
        # Tôn trọng giới hạn tốc độ của arXiv API khi phân trang
        time.sleep(3.0)

    logger.info("Tổng số bài kéo được từ arXiv trong khung %dh: %d", lookback_hours, len(papers))
    return papers


def fetch_hf_daily_papers(api_url: str, timeout: int = 20) -> list[Paper]:
    """Kéo bài báo nổi bật từ Hugging Face Daily Papers API."""
    logger.info("Đang kéo bài từ Hugging Face Daily Papers...")
    try:
        resp = request_with_retry(api_url, timeout=timeout, retries=2)
        payload = resp.json()
    except (requests.RequestException, ValueError) as exc:
        logger.warning("Không thể kéo Hugging Face Daily Papers (tiếp tục với arXiv): %s", exc)
        return []

    if not isinstance(payload, list):
        logger.warning("Phản hồi Hugging Face Daily Papers không phải danh sách JSON.")
        return []

    papers: list[Paper] = []
    for item in payload:
        if not isinstance(item, dict):
            continue
        paper_obj = item.get("paper") if isinstance(item.get("paper"), dict) else item
        paper_id = normalize_arxiv_id(str(paper_obj.get("id", "")))
        if not paper_id:
            continue

        title = clean_whitespace(item.get("title") or paper_obj.get("title"))
        abstract = clean_whitespace(
            paper_obj.get("summary") or item.get("summary") or paper_obj.get("ai_summary")
        )
        if not title or not abstract:
            continue

        authors_raw = paper_obj.get("authors") or []
        authors: list[str] = []
        if isinstance(authors_raw, list):
            for author in authors_raw:
                if isinstance(author, dict) and author.get("name"):
                    authors.append(clean_whitespace(str(author["name"])))
                elif isinstance(author, str):
                    authors.append(clean_whitespace(author))

        published_dt = parse_iso_datetime(
            item.get("publishedAt") or paper_obj.get("publishedAt")
        )
        upvotes_raw = paper_obj.get("upvotes", 0)
        try:
            upvotes = int(upvotes_raw or 0)
        except (TypeError, ValueError):
            upvotes = 0

        github_url = str(paper_obj.get("githubRepo") or "").strip()
        if not github_url:
            github_url = extract_github_url(abstract)
        project_url = str(paper_obj.get("projectPage") or "").strip()

        papers.append(
            Paper(
                paper_id=paper_id,
                title=title,
                abstract=abstract,
                url=f"https://arxiv.org/abs/{paper_id}",
                pdf_url=f"https://arxiv.org/pdf/{paper_id}",
                authors=authors,
                categories=[],
                published_utc=published_dt,
                sources={"huggingface"},
                hf_upvotes=upvotes,
                github_url=github_url,
                project_url=project_url,
            )
        )

    logger.info("Tổng số bài kéo được từ Hugging Face Daily Papers: %d", len(papers))
    return papers


def merge_papers(arxiv_papers: list[Paper], hf_papers: list[Paper]) -> list[Paper]:
    """Hợp nhất bài từ arXiv và Hugging Face Daily Papers theo arXiv ID."""
    merged: dict[str, Paper] = {}

    for paper in arxiv_papers:
        merged[paper.paper_id] = paper

    for hf in hf_papers:
        existing = merged.get(hf.paper_id)
        if existing is not None:
            existing.sources.add("huggingface")
            existing.hf_upvotes = max(existing.hf_upvotes, hf.hf_upvotes)
            if not existing.github_url and hf.github_url:
                existing.github_url = hf.github_url
            if not existing.project_url and hf.project_url:
                existing.project_url = hf.project_url
        else:
            merged[hf.paper_id] = hf

    return list(merged.values())


# ---------------------------------------------------------------------------
# Bước 2: Lọc Lớp 1 (Rule-based + Chấm điểm ưu tiên)
# ---------------------------------------------------------------------------


def filter_and_rank_papers(
    papers: list[Paper],
    seen_ids: set[str],
    include_keywords: list[str],
    exclude_keywords: list[str],
    *,
    include_hf_without_keyword_match: bool = False,
) -> tuple[list[Paper], int]:
    """
    Loại bài đã xử lý (seen_papers), áp dụng exclude/include keywords,
    và xếp hạng sơ bộ theo mức độ liên quan + tín hiệu HF Daily + link code.
    Trả về (danh_sach_ung_vien_da_xep_hang, so_bai_chua_tung_thay).
    """
    unseen_papers = [p for p in papers if p.paper_id not in seen_ids]
    include_patterns = [
        (kw, compile_keyword_pattern(kw, allow_plural=True))
        for kw in include_keywords
        if kw and kw.strip()
    ]
    exclude_patterns = [
        (kw, compile_keyword_pattern(kw, allow_plural=False))
        for kw in exclude_keywords
        if kw and kw.strip()
    ]

    candidates: list[Paper] = []

    for paper in unseen_papers:
        combined_text = f"{paper.title}\n{paper.abstract}"

        # 1. Loại trừ cứng theo exclude_keywords
        if any(pattern.search(combined_text) for _, pattern in exclude_patterns):
            continue

        # 2. Khớp include_keywords
        matched: list[str] = []
        title_hits = 0
        abstract_hits = 0

        for kw, pattern in include_patterns:
            in_title = bool(pattern.search(paper.title))
            in_abstract = bool(pattern.search(paper.abstract))
            if in_title or in_abstract:
                matched.append(kw)
                if in_title:
                    title_hits += 1
                if in_abstract:
                    abstract_hits += 1

        is_hf = "huggingface" in paper.sources
        if include_patterns and not matched:
            if not (include_hf_without_keyword_match and is_hf):
                continue

        paper.matched_keywords = matched

        # 3. Chấm điểm ưu tiên gửi LLM
        score = (title_hits * 2.5) + (abstract_hits * 1.0)
        if is_hf:
            score += 3.0 + min(paper.hf_upvotes / 10.0, 5.0)
        if paper.github_url:
            score += 1.0
        paper.rank_score = round(score, 2)

        candidates.append(paper)

    # Sắp xếp: điểm ưu tiên giảm dần, sau đó mới nhất trước
    min_dt = datetime(1970, 1, 1, tzinfo=timezone.utc)
    candidates.sort(
        key=lambda p: (p.rank_score, p.published_utc or min_dt),
        reverse=True,
    )

    return candidates, len(unseen_papers)


# ---------------------------------------------------------------------------
# Bước 3: Lọc Lớp 2 & Tóm tắt bằng LLM (2 bước: Chọn lọc -> Tóm tắt theo lô)
# ---------------------------------------------------------------------------


def build_selection_prompt(
    candidates: list[Paper],
    max_papers: int,
    include_keywords: list[str],
    categories: list[str],
) -> str:
    """Tạo prompt Bước 2A: chọn ra tối đa max_papers số thứ tự (candidate_index) tốt nhất."""
    topics_str = ", ".join(include_keywords) if include_keywords else ", ".join(categories)

    blocks: list[str] = []
    for idx, paper in enumerate(candidates, start=1):
        meta_parts: list[str] = []
        if paper.categories:
            meta_parts.append(f"Chuyên mục: {', '.join(paper.categories[:4])}")
        if paper.matched_keywords:
            meta_parts.append(f"Từ khóa: {', '.join(paper.matched_keywords)}")
        if "huggingface" in paper.sources:
            meta_parts.append(f"HF Daily: {paper.hf_upvotes} upvotes")
        if paper.github_url:
            meta_parts.append("Có GitHub code")
        meta_line = f" | {' | '.join(meta_parts)}" if meta_parts else ""
        snippet = paper.abstract[:450] + ("..." if len(paper.abstract) > 450 else "")
        blocks.append(f"[{idx}] {paper.title}{meta_line}\nTóm tắt ngắn: {snippet}")

    candidates_text = "\n\n".join(blocks)
    return f"""Bạn là một nhà nghiên cứu AI cấp cao đang tuyển chọn bài báo cho bản tin NCKH hằng ngày.

### Nhiệm vụ
Từ danh sách {len(candidates)} ứng viên dưới đây (đánh số từ 1 đến {len(candidates)}), hãy chọn ra tối đa **{max_papers} bài báo** chất lượng nhất, có đóng góp kỹ thuật rõ ràng và sát nhất với các chủ đề: **{topics_str}**.

### Tiêu chí ưu tiên
1. Sát chủ đề quan tâm và có phương pháp/ý tưởng mới rõ ràng (ưu tiên bài nghiên cứu kỹ thuật thực chất hơn bài survey chung chung).
2. Ưu tiên bài có benchmark/thực nghiệm thuyết phục, có mã nguồn mở (GitHub) hoặc được cộng đồng quan tâm (HF Daily upvotes).
3. Đa dạng hóa các hướng nhỏ trong danh sách chủ đề thay vì chọn trùng lặp quá nhiều bài cùng một ngách hẹp.
4. Trả về danh sách `selected_indices` gồm đúng các số nguyên trong khoảng 1..{len(candidates)}, sắp xếp từ đáng đọc nhất đến ít hơn (chọn đúng tối đa {max_papers} bài nếu có đủ bài xứng đáng).

### Danh sách ứng viên
{candidates_text}
"""


def build_summarization_prompt(batch: list[Paper]) -> str:
    """Tạo prompt Bước 2B: tóm tắt đầy đủ từng bài trong lô theo đúng candidate_index."""
    blocks: list[str] = []
    for idx, paper in enumerate(batch, start=1):
        meta_parts = [f"ID: {paper.paper_id}"]
        if paper.categories:
            meta_parts.append(f"Chuyên mục: {', '.join(paper.categories[:4])}")
        if "huggingface" in paper.sources:
            meta_parts.append(f"HF Daily: {paper.hf_upvotes} upvotes")
        if paper.github_url:
            meta_parts.append(f"Code: {paper.github_url}")
        if paper.comment:
            meta_parts.append(f"Ghi chú: {paper.comment[:200]}")

        blocks.append(
            f"=== BÀI SỐ {idx} ({' | '.join(meta_parts)}) ===\n"
            f"Tiêu đề: {paper.title}\n"
            f"Tóm tắt gốc: {paper.abstract}"
        )

    batch_text = "\n\n".join(blocks)
    return f"""Bạn là biên tập viên nghiên cứu AI viết bản tin NCKH bằng tiếng Việt.

### Nhiệm vụ
Hãy tóm tắt **ĐẦY ĐỦ tất cả {len(batch)} bài báo** dưới đây, theo đúng thứ tự `candidate_index` từ `1` đến `{len(batch)}`. Không bỏ sót bài nào và tuyệt đối không trộn nội dung giữa các bài.

### Yêu cầu cho từng bài
- `candidate_index`: Đúng số thứ tự của bài (`1` đến `{len(batch)}`).
- `problem`: Đúng **1 câu** tiếng Việt nêu rõ bài toán/nút thắt nghiên cứu của bài đó.
- `core_idea`: **1–2 câu** tiếng Việt nêu phương pháp/kiến trúc cốt lõi (giữ thuật ngữ tiếng Anh quen thuộc như VLM, VLA, zero-shot, 3D Gaussian Splatting, benchmark... khi tự nhiên hơn).
- `highlights`: **1–2 câu** tiếng Việt nêu kết quả benchmark chính, ứng dụng thực tế hoặc mã nguồn/dataset mở (chỉ dùng thông tin có trong bài, không bịa số liệu hay bịa link).

### Danh sách {len(batch)} bài cần tóm tắt
{batch_text}
"""


def _call_openai_structured(
    *,
    api_key: str,
    base_url: str,
    model_name: str,
    system_prompt: str,
    user_prompt: str,
    response_model: type[TModel],
    json_fallback_hint: str,
    temperature: float | None,
    retries: int = 3,
) -> TModel:
    """Gọi OpenAI (hoặc endpoint tương thích) trả về đối tượng Pydantic chuẩn hóa."""
    from openai import OpenAI

    resolved_base_url = base_url.strip() or "https://api.openai.com/v1"
    client = OpenAI(
        api_key=api_key.strip(),
        base_url=resolved_base_url,
        timeout=120.0,
    )

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt},
    ]

    model_lower = model_name.lower()
    use_temperature = temperature is not None and not model_lower.startswith(
        ("o1", "o3", "o4", "gpt-5")
    )

    last_exc: Exception | None = None
    use_json_object_fallback = False

    for attempt in range(1, retries + 1):
        try:
            extra_kwargs: dict[str, Any] = {}
            if use_temperature:
                extra_kwargs["temperature"] = temperature

            if not use_json_object_fallback:
                completion = client.chat.completions.parse(
                    model=model_name,
                    messages=messages,
                    response_format=response_model,
                    **extra_kwargs,
                )
                msg = completion.choices[0].message
                if isinstance(msg.parsed, response_model):
                    return msg.parsed
                if msg.content:
                    return response_model.model_validate_json(msg.content)
                raise ValueError("OpenAI trả về phản hồi rỗng.")
            else:
                json_messages = [
                    {"role": "system", "content": json_fallback_hint},
                    {"role": "user", "content": user_prompt},
                ]
                completion = client.chat.completions.create(
                    model=model_name,
                    messages=json_messages,
                    response_format={"type": "json_object"},
                    **extra_kwargs,
                )
                content = completion.choices[0].message.content or ""
                if not content.strip():
                    raise ValueError("OpenAI trả về nội dung JSON rỗng.")
                return response_model.model_validate_json(content)
        except Exception as exc:  # noqa: BLE001
            last_exc = exc
            err_text = str(exc).lower()
            if "temperature" in err_text and use_temperature:
                logger.warning(
                    "Model %s không hỗ trợ temperature tùy chỉnh; thử lại không truyền temperature.",
                    model_name,
                )
                use_temperature = False
                continue
            if not use_json_object_fallback and (
                "json_schema" in err_text or "response_format" in err_text
            ):
                logger.warning(
                    "Endpoint không hỗ trợ strict json_schema; chuyển sang chế độ json_object fallback."
                )
                use_json_object_fallback = True
                continue
            if attempt < retries:
                wait = 3.0 * attempt
                cause_note = f" (nguyên nhân: {exc.__cause__})" if exc.__cause__ else ""
                logger.warning(
                    "Lỗi gọi OpenAI (lần %d/%d): %s%s. Thử lại sau %.1fs...",
                    attempt,
                    retries,
                    exc,
                    cause_note,
                    wait,
                )
                time.sleep(wait)

    cause_note = (
        f" ({last_exc.__cause__})"
        if last_exc is not None and last_exc.__cause__
        else ""
    )
    raise RuntimeError(f"Gọi OpenAI API thất bại sau {retries} lần thử: {last_exc}{cause_note}")


def _call_gemini_structured(
    *,
    api_key: str,
    model_name: str,
    prompt: str,
    response_model: type[TModel],
    temperature: float,
    retries: int = 3,
) -> TModel:
    """Gọi Gemini SDK (google-genai) trả về đối tượng Pydantic chuẩn hóa."""
    from google import genai
    from google.genai import types

    client = genai.Client(api_key=api_key.strip())
    last_exc: Exception | None = None

    for attempt in range(1, retries + 1):
        try:
            response = client.models.generate_content(
                model=model_name,
                contents=prompt,
                config=types.GenerateContentConfig(
                    temperature=temperature,
                    response_mime_type="application/json",
                    response_schema=response_model,
                ),
            )
            if isinstance(response.parsed, response_model):
                return response.parsed
            if response.text:
                return response_model.model_validate_json(response.text)
            raise ValueError("Gemini trả về phản hồi rỗng.")
        except Exception as exc:  # noqa: BLE001
            last_exc = exc
            if attempt < retries:
                wait = 3.0 * attempt
                logger.warning(
                    "Lỗi gọi Gemini (lần %d/%d): %s. Thử lại sau %.1fs...",
                    attempt,
                    retries,
                    exc,
                    wait,
                )
                time.sleep(wait)

    raise RuntimeError(f"Gọi Gemini thất bại sau {retries} lần thử: {last_exc}")


def select_and_summarize_papers(
    candidates: list[Paper],
    *,
    provider: str,
    api_key: str,
    model_name: str,
    max_papers: int,
    summary_batch_size: int,
    temperature: float,
    include_keywords: list[str],
    categories: list[str],
    base_url: str = "",
    retries: int = 3,
) -> list[tuple[Paper, SelectedPaperSummary]]:
    """
    Lớp 2 gồm 2 bước tách biệt để chống nhầm ID và tóm tắt đủ số lượng lớn (VD 20 bài):
      - Bước 2A: Chọn danh sách số thứ tự (candidate_index) tối đa max_papers bài tốt nhất.
      - Bước 2B: Chia các bài đã chọn thành từng lô nhỏ (mặc định 10 bài/lô) để tóm tắt tiếng Việt.
    """
    if not candidates or max_papers <= 0:
        return []

    def invoke_structured(
        prompt: str,
        response_model: type[TModel],
        system_prompt: str,
        json_fallback_hint: str,
    ) -> TModel:
        if provider == "openai":
            return _call_openai_structured(
                api_key=api_key,
                base_url=base_url,
                model_name=model_name,
                system_prompt=system_prompt,
                user_prompt=prompt,
                response_model=response_model,
                json_fallback_hint=json_fallback_hint,
                temperature=temperature,
                retries=retries,
            )
        if provider == "gemini":
            return _call_gemini_structured(
                api_key=api_key,
                model_name=model_name,
                prompt=prompt,
                response_model=response_model,
                temperature=temperature,
                retries=retries,
            )
        raise ValueError(f"Provider không được hỗ trợ: {provider!r}")

    endpoint_note = f" via {base_url.strip()}" if (provider == "openai" and base_url.strip()) else ""

    # Bước 2A: Chọn lọc danh sách bài cần tóm tắt
    if len(candidates) <= max_papers:
        chosen_papers = list(candidates)
        logger.info(
            "Số ứng viên (%d) <= max_papers (%d), chuyển thẳng toàn bộ sang bước tóm tắt.",
            len(candidates),
            max_papers,
        )
    else:
        logger.info(
            "Bước 2A — Gửi %d ứng viên sang %s (%s%s) để chọn top %d bài...",
            len(candidates),
            provider.upper(),
            model_name,
            endpoint_note,
            max_papers,
        )
        selection_prompt = build_selection_prompt(
            candidates, max_papers, include_keywords, categories
        )
        selection_resp = invoke_structured(
            prompt=selection_prompt,
            response_model=PaperSelectionResponse,
            system_prompt=(
                "Bạn là biên tập viên nghiên cứu AI. "
                "Trả về JSON chứa danh sách selected_indices hợp lệ của các bài báo đáng đọc nhất."
            ),
            json_fallback_hint=(
                'Trả về JSON hợp lệ dạng {"selected_indices": [1, 2, 3]}. Không kèm văn bản ngoài JSON.'
            ),
        )

        chosen_papers = []
        seen_indices: set[int] = set()
        for raw_idx in selection_resp.selected_indices:
            if not isinstance(raw_idx, int) or raw_idx < 1 or raw_idx > len(candidates):
                logger.warning("Bỏ qua candidate_index ngoài phạm vi từ LLM: %r", raw_idx)
                continue
            if raw_idx in seen_indices:
                continue
            seen_indices.add(raw_idx)
            chosen_papers.append(candidates[raw_idx - 1])
            if len(chosen_papers) >= max_papers:
                break

        logger.info("Bước 2A hoàn tất: đã chọn %d bài báo.", len(chosen_papers))

    if not chosen_papers:
        return []

    # Bước 2B: Tóm tắt theo từng lô nhỏ (batch) để đảm bảo chính xác 100% từng bài
    batch_size = max(1, summary_batch_size)
    total_batches = (len(chosen_papers) + batch_size - 1) // batch_size
    results: list[tuple[Paper, SelectedPaperSummary]] = []

    for batch_num, offset in enumerate(range(0, len(chosen_papers), batch_size), start=1):
        batch = chosen_papers[offset : offset + batch_size]
        logger.info(
            "Bước 2B — Tóm tắt lô %d/%d (%d bài) với %s (%s)...",
            batch_num,
            total_batches,
            len(batch),
            provider.upper(),
            model_name,
        )
        summary_prompt = build_summarization_prompt(batch)
        summary_resp = invoke_structured(
            prompt=summary_prompt,
            response_model=DailyDigestResponse,
            system_prompt=(
                "Bạn là biên tập viên nghiên cứu AI chuyên nghiệp. "
                "Tóm tắt đầy đủ từng bài theo đúng candidate_index bằng tiếng Việt tự nhiên, không bịa thông tin."
            ),
            json_fallback_hint=(
                'Trả về JSON hợp lệ dạng {"selected_papers": [{"candidate_index": 1, '
                '"problem": "...", "core_idea": "...", "highlights": "..."}]}. Không kèm văn bản ngoài JSON.'
            ),
        )

        by_idx: dict[int, SelectedPaperSummary] = {}
        for item in summary_resp.selected_papers:
            if 1 <= item.candidate_index <= len(batch) and item.candidate_index not in by_idx:
                by_idx[item.candidate_index] = item
            else:
                logger.warning(
                    "Bỏ qua candidate_index không hợp lệ/trùng trong lô %d: %r",
                    batch_num,
                    item.candidate_index,
                )

        for idx, paper in enumerate(batch, start=1):
            summary = by_idx.get(idx)
            if summary is None:
                logger.warning(
                    "LLM không trả về tóm tắt cho bài [%s] (vị trí %d trong lô %d).",
                    paper.paper_id,
                    idx,
                    batch_num,
                )
                continue
            results.append((paper, summary))

    logger.info(
        "Hoàn tất Lớp 2 (%s): đã tóm tắt thành công %d/%d bài báo.",
        provider.upper(),
        len(results),
        len(chosen_papers),
    )
    return results


# ---------------------------------------------------------------------------
# Bước 4: Render Markdown, Lưu Archive & Cập nhật README
# ---------------------------------------------------------------------------


def format_paper_meta_line(paper: Paper) -> str:
    """Tạo dòng metadata gọn nhẹ dưới tiêu đề mỗi bài được chọn."""
    parts: list[str] = []
    if paper.categories:
        cats_md = " ".join(f"`{c}`" for c in paper.categories[:4])
        parts.append(cats_md)
    elif "huggingface" in paper.sources:
        parts.append("`HF Daily`")

    if paper.published_utc is not None:
        parts.append(f"📅 {paper.published_date_str}")

    if "huggingface" in paper.sources:
        upvote_label = f"🔥 HF: {paper.hf_upvotes} upvotes" if paper.hf_upvotes > 0 else "🔥 HF Daily"
        parts.append(upvote_label)

    if paper.github_url:
        parts.append(f"💻 [Code]({paper.github_url})")

    if paper.project_url:
        parts.append(f"🌐 [Project]({paper.project_url})")

    parts.append(f"📄 [PDF]({paper.pdf_url})")
    return " · ".join(parts)


def format_candidate_bullet(paper: Paper) -> str:
    """Tạo 1 dòng liệt kê gọn cho các bài ứng viên còn lại trong <details>."""
    tags: list[str] = []
    if paper.categories:
        tags.append(", ".join(f"`{c}`" for c in paper.categories[:3]))
    elif "huggingface" in paper.sources:
        tags.append("`HF Daily`")

    extras: list[str] = []
    if "huggingface" in paper.sources:
        extras.append(f"🔥 HF: {paper.hf_upvotes}" if paper.hf_upvotes > 0 else "🔥 HF Daily")
    if paper.github_url:
        extras.append(f"💻 [Code]({paper.github_url})")
    if paper.matched_keywords:
        kw_str = ", ".join(paper.matched_keywords[:3])
        extras.append(f"🏷️ {kw_str}")

    tag_part = f" ({tags[0]})" if tags else ""
    extra_part = f" · {' · '.join(extras)}" if extras else ""
    return f"- [{paper.title}]({paper.url}){tag_part}{extra_part}"


def render_digest_markdown(
    *,
    vn_now: datetime,
    tz_offset_hours: int,
    sources_label: str,
    total_fetched: int,
    total_unseen: int,
    all_candidates: list[Paper],
    selected: list[tuple[Paper, SelectedPaperSummary]],
    include_header: bool = True,
    archive_rel_link: str | None = None,
) -> str:
    """Render nội dung Markdown cho bản tin ngày (dùng cho cả file archive và README)."""
    date_str = vn_now.strftime("%Y-%m-%d")
    time_str = vn_now.strftime("%Y-%m-%d %H:%M")
    tz_sign = "+" if tz_offset_hours >= 0 else ""

    lines: list[str] = []
    if include_header:
        lines.append(f"# Bản tin NCKH — {date_str}")
        lines.append("")

    stats = (
        f"> **Cập nhật:** {time_str} (UTC{tz_sign}{tz_offset_hours}) | "
        f"**Nguồn:** {sources_label} | "
        f"**Đã quét:** {total_fetched} bài ({total_unseen} bài mới) | "
        f"**Qua Lớp 1:** {len(all_candidates)} ứng viên | "
        f"**Chọn lọc:** {len(selected)} bài"
    )
    if archive_rel_link:
        stats += f" | 📂 [Xem file lưu trữ]({archive_rel_link})"
    lines.append(stats)
    lines.append("")
    lines.append("---")
    lines.append("")

    selected_ids: set[str] = set()
    for idx, (paper, summary) in enumerate(selected, start=1):
        selected_ids.add(paper.paper_id)
        lines.append(f"### {idx}. [{paper.title}]({paper.url})")
        lines.append(format_paper_meta_line(paper))
        lines.append("")
        lines.append(f"- **Bài toán:** {clean_whitespace(summary.problem)}")
        lines.append(f"- **Ý tưởng cốt lõi:** {clean_whitespace(summary.core_idea)}")
        lines.append(f"- **Điểm nổi bật:** {clean_whitespace(summary.highlights)}")
        lines.append("")
        lines.append("---")
        lines.append("")

    remaining = [p for p in all_candidates if p.paper_id not in selected_ids]
    if remaining:
        lines.append("<details>")
        lines.append(
            f"<summary>Danh sách toàn bộ các bài ứng viên khác qua Lớp 1 ({len(remaining)} bài)</summary>"
        )
        lines.append("")
        for paper in remaining:
            lines.append(format_candidate_bullet(paper))
        lines.append("")
        lines.append("</details>")
        lines.append("")

    return "\n".join(lines).rstrip() + "\n"


def write_daily_archive(
    archive_file: Path, content: str, vn_now: datetime, tz_offset_hours: int
) -> None:
    """Ghi file archive/YYYY-MM/YYYY-MM-DD.md (hỗ trợ bổ sung nếu chạy nhiều lần trong cùng ngày)."""
    archive_file.parent.mkdir(parents=True, exist_ok=True)
    if archive_file.exists():
        existing = archive_file.read_text(encoding="utf-8").rstrip()
        tz_sign = "+" if tz_offset_hours >= 0 else ""
        update_header = (
            f"\n\n## Cập nhật bổ sung ({vn_now.strftime('%H:%M')} UTC{tz_sign}{tz_offset_hours})\n\n"
        )
        # Bỏ tiêu đề # H1 lặp lại khi nối thêm vào cùng ngày
        body_lines = content.splitlines()
        if body_lines and body_lines[0].startswith("# "):
            body_lines = body_lines[1:]
            while body_lines and not body_lines[0].strip():
                body_lines.pop(0)
        combined = existing + update_header + "\n".join(body_lines).rstrip() + "\n"
        archive_file.write_text(combined, encoding="utf-8")
        logger.info("Đã bổ sung bài mới vào file archive có sẵn: %s", archive_file)
    else:
        archive_file.write_text(content, encoding="utf-8")
        logger.info("Đã tạo file archive mới: %s", archive_file)


def replace_between_markers(text: str, start_marker: str, end_marker: str, new_body: str) -> str:
    """Thay thế nội dung giữa cặp HTML comment marker trong README.md."""
    start_idx = text.find(start_marker)
    end_idx = text.find(end_marker)
    if start_idx == -1 or end_idx == -1 or end_idx < start_idx:
        raise ValueError(f"Không tìm thấy cặp marker {start_marker} ... {end_marker} trong README.md")
    before = text[: start_idx + len(start_marker)]
    after = text[end_idx:]
    return f"{before}\n{new_body.strip()}\n{after}"


def build_archive_index(archive_dir: Path, base_dir: Path, max_links: int) -> str:
    """Quét thư mục archive/ và tạo danh sách liên kết các ngày gần nhất."""
    if not archive_dir.exists():
        return "*Chưa có file lưu trữ nào trong thư mục `archive/`.*"

    md_files = sorted(archive_dir.glob("*/*.md"), key=lambda p: p.stem, reverse=True)
    if not md_files:
        return "*Chưa có file lưu trữ nào trong thư mục `archive/`.*"

    lines: list[str] = []
    for path in md_files[:max_links]:
        try:
            rel_posix = path.relative_to(base_dir).as_posix()
        except ValueError:
            rel_posix = path.as_posix()
        lines.append(f"- [{path.stem}]({rel_posix})")

    if len(md_files) > max_links:
        try:
            archive_rel = archive_dir.relative_to(base_dir).as_posix()
        except ValueError:
            archive_rel = archive_dir.as_posix()
        lines.append(
            f"- *...và {len(md_files) - max_links} bản tin cũ hơn trong [`{archive_rel}/`]({archive_rel}/)*"
        )

    return "\n".join(lines)


def update_readme(
    readme_path: Path,
    latest_block: str,
    archive_dir: Path,
    recent_archive_links: int,
) -> None:
    """Cập nhật bản tin mới nhất và mục lục archive trên README.md."""
    if readme_path.exists():
        readme_text = readme_path.read_text(encoding="utf-8")
    else:
        readme_text = (
            "# Daily Research Digest\n\n"
            f"{LATEST_START_MARKER}\n{LATEST_END_MARKER}\n\n"
            "## Lưu trữ gần đây\n\n"
            f"{ARCHIVE_START_MARKER}\n{ARCHIVE_END_MARKER}\n"
        )

    readme_text = replace_between_markers(
        readme_text, LATEST_START_MARKER, LATEST_END_MARKER, latest_block
    )
    archive_index_md = build_archive_index(
        archive_dir, readme_path.parent, recent_archive_links
    )
    readme_text = replace_between_markers(
        readme_text, ARCHIVE_START_MARKER, ARCHIVE_END_MARKER, archive_index_md
    )
    readme_path.write_text(readme_text, encoding="utf-8")
    logger.info("Đã cập nhật %s thành công.", readme_path)


# ---------------------------------------------------------------------------
# Entrypoint chính
# ---------------------------------------------------------------------------


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Thu thập, lọc 2 lớp và tóm tắt bài báo NCKH hằng ngày."
    )
    parser.add_argument(
        "--config",
        type=Path,
        default=Path("config.yaml"),
        help="Đường dẫn tới file config.yaml (mặc định: config.yaml).",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Chỉ kéo bài và lọc Lớp 1, in kết quả ra console (không gọi LLM, không ghi file).",
    )
    parser.add_argument(
        "--no-write",
        action="store_true",
        help="Chạy đầy đủ cả LLM nhưng chỉ in Markdown ra console, không ghi đè file.",
    )
    parser.add_argument(
        "--lookback-hours",
        type=int,
        default=None,
        help="Ghi đè số giờ quét arXiv (UTC) thay vì dùng giá trị trong config.yaml.",
    )
    return parser.parse_args()


def resolve_path(raw_path: str | Path, base_dir: Path) -> Path:
    path = Path(raw_path)
    return path if path.is_absolute() else (base_dir / path)


def main() -> int:
    # Đảm bảo console Windows xuất được tiếng Việt & emoji không lỗi encoding
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")

    # Hỗ trợ chạy local với file .env
    load_dotenv()
    args = parse_args()
    config_path = args.config.resolve()
    repo_root = config_path.parent

    try:
        config = load_config(config_path)
    except Exception as exc:  # noqa: BLE001
        logger.error("Lỗi đọc cấu hình: %s", exc)
        return 1

    sources_cfg = config.get("sources", {})
    arxiv_cfg = sources_cfg.get("arxiv", {})
    hf_cfg = sources_cfg.get("huggingface_daily", {})
    filter_cfg = config.get("filtering", {})
    llm_cfg = config.get("llm", {})
    output_cfg = config.get("output", {})

    tz_offset = int(output_cfg.get("timezone_offset_hours", 7))
    vn_tz = timezone(timedelta(hours=tz_offset))
    now_utc = datetime.now(timezone.utc)
    vn_now = now_utc.astimezone(vn_tz)
    vn_date_str = vn_now.strftime("%Y-%m-%d")

    seen_path = resolve_path(output_cfg.get("seen_papers_path", "seen_papers.json"), repo_root)
    archive_dir = resolve_path(output_cfg.get("archive_dir", "archive"), repo_root)
    readme_path = resolve_path(output_cfg.get("readme_path", "README.md"), repo_root)
    recent_links = int(output_cfg.get("recent_archive_links", 10))

    logger.info(
        "=== Bắt đầu Daily Research Digest | Ngày VN: %s | Chế độ: %s ===",
        vn_date_str,
        "DRY-RUN" if args.dry_run else ("NO-WRITE" if args.no_write else "PRODUCTION"),
    )

    # 1. Thu thập dữ liệu
    enabled_sources: list[str] = []
    arxiv_papers: list[Paper] = []
    hf_papers: list[Paper] = []

    categories = list(arxiv_cfg.get("categories", []))
    lookback_hours = (
        args.lookback_hours
        if args.lookback_hours is not None
        else int(arxiv_cfg.get("lookback_hours", 96))
    )

    if arxiv_cfg.get("enabled", True):
        enabled_sources.append("arXiv")
        arxiv_papers = fetch_arxiv_papers(
            categories=categories,
            lookback_hours=lookback_hours,
            page_size=int(arxiv_cfg.get("page_size", 200)),
            max_total_results=int(arxiv_cfg.get("max_total_results", 600)),
            timeout=int(arxiv_cfg.get("request_timeout_seconds", 30)),
            now_utc=now_utc,
        )

    if hf_cfg.get("enabled", True):
        enabled_sources.append("HF Daily")
        hf_papers = fetch_hf_daily_papers(
            api_url=str(hf_cfg.get("api_url", "https://huggingface.co/api/daily_papers")),
            timeout=int(hf_cfg.get("request_timeout_seconds", 20)),
        )

    merged_papers = merge_papers(arxiv_papers, hf_papers)
    sources_label = " + ".join(enabled_sources) if enabled_sources else "N/A"
    logger.info("Tổng số bài sau khi hợp nhất (%s): %d", sources_label, len(merged_papers))

    if not merged_papers:
        logger.info("Không kéo được bài báo nào trong khung %dh. Dừng sạch.", lookback_hours)
        return 0

    # 2. Chống trùng & Lọc Lớp 1
    seen_map = load_seen_papers(seen_path, vn_date_str)
    include_keywords = list(filter_cfg.get("include_keywords", []))
    exclude_keywords = list(filter_cfg.get("exclude_keywords", []))
    max_candidates_for_llm = int(filter_cfg.get("max_candidates_for_llm", 35))
    seen_retention_days = int(filter_cfg.get("seen_retention_days", 90))

    candidates, total_unseen = filter_and_rank_papers(
        merged_papers,
        seen_ids=set(seen_map.keys()),
        include_keywords=include_keywords,
        exclude_keywords=exclude_keywords,
        include_hf_without_keyword_match=bool(hf_cfg.get("include_without_keyword_match", False)),
    )

    logger.info(
        "Kết quả Lớp 1: %d bài chưa từng thấy -> %d ứng viên phù hợp.",
        total_unseen,
        len(candidates),
    )

    if not candidates:
        logger.info("Không có bài mới phù hợp sau lọc Lớp 1. Dừng sạch, không tạo commit.")
        return 0

    llm_candidates = candidates[:max_candidates_for_llm]

    # Chế độ dry-run: dừng tại đây và in báo cáo chi tiết
    if args.dry_run:
        logger.info(
            "--- DRY-RUN: Hiển thị top %d/%d ứng viên (sẽ gửi sang LLM) ---",
            min(10, len(llm_candidates)),
            len(llm_candidates),
        )
        for idx, p in enumerate(llm_candidates[:10], start=1):
            src = "+".join(sorted(p.sources))
            kws = ", ".join(p.matched_keywords) if p.matched_keywords else "-"
            logger.info(
                "  #%02d [%s] (score=%.1f, src=%s, hf=%d, kw=%s) %s",
                idx,
                p.paper_id,
                p.rank_score,
                src,
                p.hf_upvotes,
                kws,
                p.title,
            )
        logger.info(
            "DRY-RUN hoàn tất thành công (tổng %d bài qua Lớp 1, chưa gọi LLM, chưa ghi file).",
            len(candidates),
        )
        return 0

    # 3. Lọc Lớp 2 & Tóm tắt bằng LLM (OpenAI mặc định hoặc Gemini)
    provider = str(llm_cfg.get("provider", "openai")).strip().lower()
    max_papers = int(llm_cfg.get("max_papers_per_day", 20))
    summary_batch_size = int(llm_cfg.get("summary_batch_size", 10))
    temperature = float(llm_cfg.get("temperature", 0.2))
    retries = int(llm_cfg.get("request_retries", 3))

    if provider == "openai":
        api_key = os.getenv("OPENAI_API_KEY", "").strip()
        if not api_key:
            logger.error(
                "Thiếu biến môi trường OPENAI_API_KEY. "
                "Hãy thiết lập trong file .env (local) hoặc GitHub Secrets."
            )
            return 1
        model_name = str(llm_cfg.get("model", "gpt-4o-mini"))
        base_url = str(llm_cfg.get("base_url") or os.getenv("OPENAI_BASE_URL", "")).strip()
    elif provider == "gemini":
        api_key = os.getenv("GEMINI_API_KEY", "").strip()
        if not api_key:
            logger.error(
                "Thiếu biến môi trường GEMINI_API_KEY. "
                "Hãy thiết lập trong file .env (local) hoặc GitHub Secrets."
            )
            return 1
        model_name = str(llm_cfg.get("model", "gemini-2.5-flash"))
        base_url = ""
    else:
        logger.error(
            "Giá trị llm.provider=%r không được hỗ trợ. Hãy chọn 'openai' hoặc 'gemini'.",
            provider,
        )
        return 1

    try:
        selected = select_and_summarize_papers(
            llm_candidates,
            provider=provider,
            api_key=api_key,
            model_name=model_name,
            max_papers=max_papers,
            summary_batch_size=summary_batch_size,
            temperature=temperature,
            include_keywords=include_keywords,
            categories=categories,
            base_url=base_url,
            retries=retries,
        )
    except Exception as exc:  # noqa: BLE001
        logger.error("Lỗi khi gọi LLM API (%s): %s", provider, exc)
        return 1

    if not selected:
        logger.info(
            "LLM không chọn được bài nào đạt tiêu chí hôm nay. Dừng sạch, không tạo commit."
        )
        return 0

    # 4. Render & Lưu kết quả
    month_folder = vn_now.strftime("%Y-%m")
    archive_file = archive_dir / month_folder / f"{vn_date_str}.md"
    try:
        archive_rel_posix = archive_file.relative_to(readme_path.parent).as_posix()
    except ValueError:
        archive_rel_posix = archive_file.as_posix()

    archive_markdown = render_digest_markdown(
        vn_now=vn_now,
        tz_offset_hours=tz_offset,
        sources_label=sources_label,
        total_fetched=len(merged_papers),
        total_unseen=total_unseen,
        all_candidates=candidates,
        selected=selected,
        include_header=True,
    )

    readme_block = render_digest_markdown(
        vn_now=vn_now,
        tz_offset_hours=tz_offset,
        sources_label=sources_label,
        total_fetched=len(merged_papers),
        total_unseen=total_unseen,
        all_candidates=candidates,
        selected=selected,
        include_header=False,
        archive_rel_link=archive_rel_posix,
    )

    if args.no_write:
        logger.info("--- NO-WRITE: Nội dung bản tin dự kiến ---")
        print(archive_markdown)
        return 0

    write_daily_archive(archive_file, archive_markdown, vn_now, tz_offset)
    update_readme(readme_path, readme_block, archive_dir, recent_links)

    # Ghi nhận toàn bộ bài đã xuất hiện (cả bài được chọn lẫn bài đã liệt kê trong <details>)
    processed_ids = [p.paper_id for p in candidates]
    save_seen_papers(
        seen_path,
        seen=seen_map,
        new_ids=processed_ids,
        today_str=vn_date_str,
        retention_days=seen_retention_days,
    )
    logger.info(
        "Đã cập nhật %s (+%d ID mới, giữ lại trong %d ngày).",
        seen_path,
        len(processed_ids),
        seen_retention_days,
    )
    logger.info("=== Hoàn tất Daily Research Digest! ===")
    return 0


if __name__ == "__main__":
    sys.exit(main())
