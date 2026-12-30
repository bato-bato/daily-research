# Daily Research Digest (NCKH Tự Động)

Hệ thống tự động thu thập, lọc 2 lớp và tóm tắt các bài báo nghiên cứu khoa học mới mỗi sáng từ **arXiv** và **Hugging Face Daily Papers**, chạy hoàn toàn miễn phí trên **GitHub Actions** với **OpenAI (`gpt-4o-mini`, mặc định)** hoặc **Gemini (`gemini-2.5-flash`)**.

---

## Bản tin mới nhất

<!-- LATEST_DIGEST_START -->
*Chưa có bản tin nào được tạo. Hãy cấu hình `OPENAI_API_KEY` (hoặc `GEMINI_API_KEY` nếu đổi `provider: "gemini"`) trong GitHub Secrets và chạy workflow **Daily Research Digest** (hoặc chạy thử local).*
<!-- LATEST_DIGEST_END -->

---

## Lưu trữ gần đây

<!-- ARCHIVE_INDEX_START -->
*Chưa có file lưu trữ nào trong thư mục `archive/`.*
<!-- ARCHIVE_INDEX_END -->

---

## Cách hoạt động

1. **Lịch chạy tự động:** GitHub Actions chạy mỗi sáng lúc **08:37 giờ Việt Nam (`37 1 * * *` UTC)** và hỗ trợ chạy tay qua `workflow_dispatch`.
2. **Thu thập & Hợp nhất:** Kéo bài mới từ **arXiv API** (mặc định 96h để bao trọn cuối tuần) kết hợp **Hugging Face Daily Papers** (bổ sung lượt upvote và link GitHub), khử trùng bằng `arXiv ID` (bỏ suffix `v1/v2`) và đối chiếu `seen_papers.json`.
3. **Lọc 2 lớp:**
   - **Lớp 1 (Rule-based trong `config.yaml`):** Lọc theo chuyên mục arXiv, `include_keywords` và `exclude_keywords`.
   - **Lớp 2 (LLM — OpenAI `gpt-4o-mini` mặc định, hoặc Gemini / OpenAI-compatible):** Dùng Structured Output chọn tối đa `max_papers_per_day` (mặc định 5 bài) chất lượng và sát chủ đề nhất rồi tóm tắt tiếng Việt. Toàn bộ các bài ứng viên còn lại qua Lớp 1 vẫn được liệt kê trong phần mở rộng `<details>`.
4. **Xuất bản:** Lưu chi tiết vào `archive/YYYY-MM/YYYY-MM-DD.md`, cập nhật `README.md`, cập nhật `seen_papers.json` và tự động commit/push khi có thay đổi.

## Chạy thử local

```bash
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# Linux/macOS:
# source .venv/bin/activate

pip install -r requirements.txt

# 1. Dry-run (chỉ fetch + lọc Lớp 1, không cần API key, không ghi file)
python scripts/fetch_and_summarize.py --dry-run

# 2. Chạy đầy đủ local (tạo file .env từ .env.example và điền OPENAI_API_KEY)
python scripts/fetch_and_summarize.py
```
