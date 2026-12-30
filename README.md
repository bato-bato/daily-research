# Daily Research Digest (NCKH Tự Động)

Hệ thống tự động thu thập, lọc 2 lớp và tóm tắt các bài báo nghiên cứu khoa học mới mỗi sáng từ **arXiv** và **Hugging Face Daily Papers**, chạy hoàn toàn miễn phí trên **GitHub Actions** với **OpenAI (`gpt-4o-mini`, mặc định)** hoặc **Gemini (`gemini-2.5-flash`)**.

---

## Bản tin mới nhất

<!-- LATEST_DIGEST_START -->
> **Cập nhật:** 2026-12-30 17:26 (UTC+7) | **Nguồn:** arXiv + HF Daily | **Đã quét:** 1024 bài (1024 bài mới) | **Qua Lớp 1:** 109 ứng viên | **Chọn lọc:** 5 bài | 📂 [Xem file lưu trữ](archive/2026-12/2026-12-30.md)

---

### 1. [PodeRUA: Pointing and Coding Turn Small VLMs into Robot-Use Agents](https://arxiv.org/abs/2612.45377)
`HF Daily` · 📅 2026-12-27 · 🔥 HF: 4 upvotes · 🌐 [Project](https://chongyu-fan.netlify.app/posts/poderua/) · 📄 [PDF](https://arxiv.org/pdf/2612.45377)

- **Bài toán:** Cần phát triển các tác nhân robot có khả năng thao tác lâu dài thông qua lý luận ngôn ngữ-visual cao cấp và điều khiển thấp cấp.
- **Ý tưởng cốt lõi:** PodeRUA là một tác nhân robot sử dụng mô hình ngôn ngữ-visual (VLM) nhỏ gọn, không cần các bộ phát hiện bên ngoài, và thực hiện hành động bằng cách viết mã Python để dự đoán vị trí 2D và độ lệch 3D.
- **Điểm nổi bật:** PodeRUA-2B đạt tỷ lệ thành công 90.2% trên LIBERO và 84.4% trên ba nhiệm vụ thực tế với cánh tay Franka, vượt trội hơn so với các chính sách end-to-end khác.

---

### 2. [PointmapVLA: Scaling Robot Learning with Robot-Centric Pointmaps](https://arxiv.org/abs/2612.43639)
`cs.RO` `cs.CV` `cs.LG` · 📅 2026-12-27 · 🔥 HF: 1 upvotes · 💻 [Code](https://github.com/DAVIAN-Robotics/PointmapVLA) · 🌐 [Project](https://godnpeter.github.io/PointmapVLA-projectpage/) · 📄 [PDF](https://arxiv.org/pdf/2612.43639)

- **Bài toán:** Mô hình ngôn ngữ-visual hành động (VLA) gặp khó khăn trong việc thao tác chính xác do thiếu thông tin hình học 3D từ quan sát hình ảnh.
- **Ý tưởng cốt lõi:** PointmapVLA là mô hình VLA đầu tiên được tiền huấn luyện với bản đồ điểm trung tâm robot, cho phép hiểu không gian 3D và điều khiển robot đồng thời.
- **Điểm nổi bật:** PointmapVLA đạt 99.0% trên LIBERO và vượt qua các mô hình VLA và WAM hiện tại trong các tác vụ thực tế.

---

### 3. [Code2Pref: Visual Code as an Interface for Constructing Multimodal Preference](https://arxiv.org/abs/2612.45136)
`cs.CV` · 📅 2026-12-28 · 🔥 HF: 20 upvotes · 🌐 [Project](https://tyxiong23.github.io/code2pref/) · 📄 [PDF](https://arxiv.org/pdf/2612.45136)

- **Bài toán:** Mô hình phần thưởng cho các mô hình sinh hình ảnh cần dữ liệu ưu tiên chính xác để đánh giá và điều chỉnh hiệu suất.
- **Ý tưởng cốt lõi:** Code2Pref sử dụng mã hình ảnh như một giao diện để xây dựng dữ liệu ưu tiên đa phương thức, cải thiện độ chính xác của các mô hình VLM trong việc đánh giá hình ảnh.
- **Điểm nổi bật:** Code2Pref cải thiện độ chính xác tổng thể của hai mô hình VLM trên năm bộ dữ liệu ưu tiên, vượt qua các mô hình phần thưởng sinh ra từ dữ liệu ưu tiên của con người.

---

### 4. [GRAM: Geometric Relational Action Model for Robotic Manipulation](https://arxiv.org/abs/2612.40603)
`HF Daily` · 📅 2026-12-23 · 🔥 HF: 6 upvotes · 💻 [Code](https://github.com/zhongyingji/gram) · 🌐 [Project](https://xpeng-robotics.github.io/gram/) · 📄 [PDF](https://arxiv.org/pdf/2612.40603)

- **Bài toán:** Các mô hình ngôn ngữ-visual hành động hiện tại gặp khó khăn trong việc tổng quát không gian hình học và có thể học các lối tắt không mong muốn.
- **Ý tưởng cốt lõi:** GRAM là mô hình tích hợp nhận thức hình học, mô hình quan hệ và tạo đề xuất hành động, giúp cải thiện khả năng tổng quát không gian của các chính sách điều khiển robot.
- **Điểm nổi bật:** GRAM đạt hiệu suất hàng đầu trên các bộ dữ liệu RoboCasa và RoboCasa-Geom, chứng minh khả năng trong các tác vụ thao tác thực tế.

---

### 5. [Seen but Not Acted Upon: Vision-Language Models Compute Compositional Risk Yet Rarely Act on It](https://arxiv.org/abs/2612.46242)
`cs.LG` · 📅 2026-12-29 · 📄 [PDF](https://arxiv.org/pdf/2612.46242)

- **Bài toán:** Việc lựa chọn các góc nhìn trong việc định vị 3D không chính xác có thể làm giảm độ chính xác của mô hình ngôn ngữ-visual trong các tác vụ định vị.
- **Ý tưởng cốt lõi:** DuoFrame là phương pháp hai nhánh kết hợp điều khiển độc lập với mô hình VLA, giúp cải thiện khả năng định vị không gian dưới các điều kiện hình ảnh thay đổi.
- **Điểm nổi bật:** DuoFrame cải thiện tỷ lệ thành công lên đến 42.24 điểm phần trăm so với các chính sách cơ bản và đạt được thành công cao hơn trong các tác vụ thực tế.

---

<details>
<summary>Danh sách toàn bộ các bài ứng viên khác qua Lớp 1 (104 bài)</summary>

- [Hidden in the Picture: Can Agents Secretly Communicate Through Images?](https://arxiv.org/abs/2612.46990) (`cs.AI`) · 🔥 HF: 2 · 💻 [Code](https://github.com/saxenarohit/hidden-in-the-picture) · 🏷️ vision-language, VLM
- [Decision Assistants](https://arxiv.org/abs/2612.37771) (`HF Daily`) · 🔥 HF: 10 · 💻 [Code](https://github.com/shash42/decision-assistants) · 🏷️ AI agent
- [Lightning Vision: A Roadmap to the Accuracy-Efficiency Frontier of Reasoning Vision-Language Models through On-Policy Distillation](https://arxiv.org/abs/2612.46155) (`cs.CV`, `cs.AI`) · 💻 [Code](https://github.com/jet-ai-projects/Lightning-Vision) · 🏷️ vision-language, VLM
- [Easier to Read, Easier to Draw: Selectively Shaping Generative Latent Space with Vision-Language Supervision](https://arxiv.org/abs/2612.44530) (`cs.CV`) · 💻 [Code](https://github.com/zai-org/LIVA) · 🏷️ vision-language, VLM
- [Robota-PD: Compressing Reasoning and Accelerating Training in Robot-Use Agents via Privileged Distillation](https://arxiv.org/abs/2612.46308) (`HF Daily`) · 🔥 HF: 2 · 🏷️ vision-language, VLM
- [Bounded Visual-Token Memory for Streaming VLMs: Structural Priors, Granularity, and Readout Dilution](https://arxiv.org/abs/2612.47016) (`cs.CV`, `cs.AI`) · 🏷️ vision-language, VLM
- [TopoBound: From Pixel Proximity to Path Topology for Vision-Language Reasoning on Dense Maps](https://arxiv.org/abs/2612.46826) (`cs.AI`) · 🏷️ vision-language, VLM
- [Idle-Frame Removal Can Erase Gripper Events: A Data-Export Pitfall in Vision-Language-Action Fine-Tuning](https://arxiv.org/abs/2612.46019) (`cs.RO`, `cs.LG`) · 💻 [Code](https://github.com/Xinleilijonathan/gripper-cut-audit) · 🏷️ vision-language
- [Safety Doesn't Translate: Cross-Lingual Safety Degradation in VLM-Controlled Robots](https://arxiv.org/abs/2612.44887) (`cs.CL`, `cs.AI`, `cs.RO`) · 🏷️ vision-language, VLM
- [DASH: A Dual-Path Harness for Zero-Shot 3D Grounding with Small VLMs](https://arxiv.org/abs/2612.44838) (`cs.CV`) · 🏷️ vision-language, VLM
- [Help or Hinder? View Preselection in VLM-Based Zero-Shot 3D Grounding](https://arxiv.org/abs/2612.44750) (`cs.CV`) · 🏷️ vision-language, VLM
- [AeroEVA: Unified World Modeling and VLM Policy Learning for Embodied Aerial Search](https://arxiv.org/abs/2612.44292) (`cs.CV`, `cs.LG`, `cs.RO`) · 🏷️ vision-language, VLM
- [When Visual Facts Do Not Compose: Diagnosing and Repairing Evidence Use in Vision-Language Models](https://arxiv.org/abs/2612.43573) (`cs.CV`) · 🏷️ vision-language, VLM
- [Can Frozen Vision-Language Models Improve Their Own Image Quality Rankings?](https://arxiv.org/abs/2612.43536) (`cs.CV`) · 💻 [Code](https://github.com/xiangjieSui/SC2-IQA) · 🏷️ vision-language
- [Human-Centered Reinforcement Learning](https://arxiv.org/abs/2612.43363) (`cs.LG`, `cs.AI`, `cs.HC`) · 🔥 HF: 4 · 🏷️ AI agent
- [When and How to Apply Visual Instructions for Vision-Language-Action Models](https://arxiv.org/abs/2612.46896) (`cs.RO`, `cs.LG`) · 🏷️ vision-language
- [Keep What You Know, Fix As You Go: Evolving Vision-Language-Action Models Beyond Demonstrations](https://arxiv.org/abs/2612.46774) (`cs.RO`, `cs.AI`, `cs.LG`) · 🏷️ vision-language
- [DuoFrame: Steering Vision-Language-Action Models Towards Robust Spatial Grounding](https://arxiv.org/abs/2612.46521) (`cs.RO`, `cs.CV`) · 🏷️ vision-language
- [When the Gate Does Not Gate: Bounded Memory Injection with Normalized Direction for Vision-Language-Action Models](https://arxiv.org/abs/2612.46477) (`cs.AI`) · 🏷️ vision-language
- [AlterVLA: A Vision-Language-Action Model with Latent Temporal Change Prediction for Autonomous Driving](https://arxiv.org/abs/2612.46243) (`cs.AI`) · 🏷️ vision-language
- [Separating Look-Alike Places and Aligning Revisits in Feed-Forward 3D Reconstruction](https://arxiv.org/abs/2612.46116) (`cs.CV`) · 🏷️ 3D reconstruction
- [REVEAL: Vision-Language Models Encode More Graph Information Than Their Answers Suggest](https://arxiv.org/abs/2612.46100) (`cs.CV`, `cs.LG`) · 🏷️ vision-language
- [How the storage format of methylation knowledge affects the accuracy and efficiency of AI agents](https://arxiv.org/abs/2612.46034) (`cs.CL`, `cs.AI`, `cs.DB`) · 🏷️ AI agent
- [Patch2Fly: Aligning Visual Tokens with Action Space for Aerial Vision-Language Navigation](https://arxiv.org/abs/2612.46016) (`cs.CV`, `cs.RO`) · 🏷️ vision-language
- [Zeta: One Log, Many Consumers -- A Database Family Built for AI Agents](https://arxiv.org/abs/2612.45476) (`cs.DB`, `cs.AI`, `cs.DC`) · 🏷️ AI agent
- [The Cost of Autonomy for AI Agents with Hidden Errors](https://arxiv.org/abs/2612.45280) (`cs.AI`) · 🏷️ AI agent
- [Bounded AI Agents for Small Security Teams: An Open-Source Agentic SOC on a Basic SIEM](https://arxiv.org/abs/2612.45199) (`cs.CR`, `cs.AI`) · 💻 [Code](https://github.com/cylab-africa/agentic-soc-fleet) · 🏷️ AI agent
- [Design of a Sound Static Analyzer with an AI Agent](https://arxiv.org/abs/2612.44039) (`cs.AI`, `cs.LO`, `cs.PL`) · 🏷️ AI agent
- [Reconfiguring Scientific Work with AI Agents: A Team Case Study](https://arxiv.org/abs/2612.43932) (`cs.HC`, `cs.AI`) · 🏷️ AI agent
- [Vibe-Attention: A Silicon-Validated 28 nm Attention Chip Designed and Taped Out with AI Agents in Three Days](https://arxiv.org/abs/2612.43926) (`cs.AR`, `cs.AI`) · 💻 [Code](https://github.com/cascode-ai/vibe-attention-rtl) · 🏷️ AI agent
- [Context Before Aggregation: Spatially Aligned Conditioning for Ultra-High-Resolution Object Detection](https://arxiv.org/abs/2612.43347) (`cs.CV`) · 🏷️ object detection
- [AgentOS Governance: Approval, Scope, and Kill-Switch Architecture for Autonomous AI Agents in Regulated Finance](https://arxiv.org/abs/2612.43320) (`cs.AI`, `cs.CR`) · 🏷️ AI agent
- [LAM++: Enhanced LocateAnything via High-Resolution Post-Training and Geometry-Aware Speculative Decoding](https://arxiv.org/abs/2612.46036) (`cs.CV`) · 💻 [Code](https://github.com/PolyU-VCLab/LAMpp) · 🏷️ vision-language, VLM
- [SIQ2-Long: Evaluating Evidence Retrieval for Long-Horizon Social Reasoning](https://arxiv.org/abs/2612.45089) (`cs.AI`) · 💻 [Code](https://github.com/tomcohen13/siq2long) · 🏷️ vision-language, VLM
- [A-GRC: Active Geometric Risk Control for GUI Agent Grounding](https://arxiv.org/abs/2612.44889) (`cs.CV`) · 💻 [Code](https://github.com/phare111/A-GRC) · 🏷️ vision-language, VLM
- [Resilient 3D Object Detection under Beam Sparsity: Structured Scan-Line Supervision and Soft Cross-Modal Gating](https://arxiv.org/abs/2612.46987) (`cs.CV`) · 🏷️ object detection
- [Advection-Consistent Spatiotemporal Modeling for Event-Based Small Object Detection](https://arxiv.org/abs/2612.46183) (`cs.CV`) · 🏷️ object detection
- [Cut-Free Piecewise Resampling: Object Integrity, Not Magnification, Governs Budgeted Small-Object Detection](https://arxiv.org/abs/2612.45407) (`cs.CV`, `eess.IV`) · 🏷️ object detection
- [Real Work Takes Time: Durable Event-Driven Continuation for AI Agents](https://arxiv.org/abs/2612.45175) (`cs.AI`) · 🏷️ AI agent
- [LiveTrainBench: Evaluating AI Agents as Online Training Supervisors](https://arxiv.org/abs/2612.44999) (`cs.LG`, `cs.AI`) · 🏷️ AI agent
- [Directing an AI Agent to Verify Deployed C: A Case Study on GNU Gzip in Isabelle/HOL](https://arxiv.org/abs/2612.44904) (`cs.LO`, `cs.AI`, `cs.SE`) · 🏷️ AI agent
- [Vibe-LCAO-DFT: Fast GPU hybrid DFT for metal-containing devices at thousand-atom scale, written by an AI agent](https://arxiv.org/abs/2612.44744) (`cond-mat.mtrl-sci`, `cs.LG`, `physics.comp-ph`) · 🏷️ AI agent
- [Grant Once, Revoke Everywhere: Cross-Application AI Agent Authorization via On-Chain Credentials](https://arxiv.org/abs/2612.44375) (`cs.CR`, `cs.AI`, `cs.MA`) · 🏷️ AI agent
- [QuantitativeFinance-Bench: Benchmarking AI Agents on Real-World Quantitative Finance Tasks](https://arxiv.org/abs/2612.44333) (`cs.AI`, `q-fin.GN`) · 🏷️ AI agent
- [Science Intelligence Index: Measuring How AI Agents Discover, Test, and Improve Scientific Programs](https://arxiv.org/abs/2612.44011) (`cs.CL`, `cs.AI`) · 🏷️ AI agent
- [AgentEDA-Bench: Evaluating the Professional Knowledge and Reasoning of AI Agents in Chip Design](https://arxiv.org/abs/2612.44003) (`cs.AI`) · 🏷️ AI agent
- [MolDiscoveryBench: Can AI Agents Make Drug Discovery Decisions from Real Experimental Data?](https://arxiv.org/abs/2612.43443) (`cs.AI`) · 🏷️ AI agent
- [Does Visual Feedback Correct the Referent or Refine the Box? Matched Tests of Second-Pass Grounding in Vision-Language Models](https://arxiv.org/abs/2612.43296) (`cs.CV`, `cs.AI`, `cs.CL`) · 🏷️ vision-language
- [WoRV-0: Native Robot Control with Memory and Reasoning from Simulated Demonstrations](https://arxiv.org/abs/2612.47164) (`cs.RO`, `cs.AI`) · 🏷️ vision-language, VLM
- [Grounding Video Understanding in 4D Motion Evidence](https://arxiv.org/abs/2612.47136) (`cs.CV`, `cs.AI`, `cs.CL`) · 🏷️ vision-language, VLM
- [RoboX: Scaffolding End-to-End Training for Robot Manipulation Agents](https://arxiv.org/abs/2612.46910) (`cs.AI`, `cs.RO`) · 🏷️ vision-language, VLM
- [A Self-Learning Logical World Model for Hyperspectral Image Analysis: System Design and Initial Results](https://arxiv.org/abs/2612.46500) (`cs.CV`, `cs.AI`, `cs.LG`) · 🏷️ vision-language, VLM
- [Clarify Before You Edit: Resolving Ambiguity in Intent-Aligned Image Editing](https://arxiv.org/abs/2612.46362) (`cs.CV`, `cs.CL`) · 🏷️ vision-language, VLM
- [Concentration Beyond Low-Price Opportunities: Evidence and Mitigation of LLM Agent-Induced EV Charging Co-Starting](https://arxiv.org/abs/2612.46279) (`cs.AI`) · 💻 [Code](https://github.com/SYLLABLE604/agent-induces-EV-costarting) · 🏷️ AI agent
- [Rare or Absent? Label-Shift Correction for Source-Free Domain Adaptation with Possibly Missing Classes](https://arxiv.org/abs/2612.46109) (`cs.CV`, `cs.LG`) · 🏷️ vision-language, VLM
- [Can Embodied Agents Proactively Take Socially Appropriate Actions?](https://arxiv.org/abs/2612.46056) (`cs.CV`, `cs.RO`) · 🏷️ vision-language, VLM
- [CanaryIPI: Turning Model Susceptibility into a Defense against Visual Indirect Prompt Injection](https://arxiv.org/abs/2612.46006) (`cs.CR`, `cs.CV`) · 🏷️ vision-language, VLM
- [Vernier3D: Beyond Human-Centric 3D Segmentation Toward Agent-Centric 3D Metrology](https://arxiv.org/abs/2612.45964) (`cs.CV`) · 🏷️ vision-language, VLM
- [ReKey: Benchmarking and Learning Agentic Keyframe Reflection for Video Generation](https://arxiv.org/abs/2612.45908) (`cs.CV`, `cs.AI`, `cs.LG`) · 🏷️ vision-language, VLM
- [Universal-to-Specific: Dynamic Knowledge-Guided Multiple Instance Learning for Few-Shot Whole Slide Image Classification](https://arxiv.org/abs/2612.45802) (`cs.CV`) · 💻 [Code](https://github.com/junjianli106/DyKo) · 🏷️ vision-language
- [How Much Context Do 3D Object Detectors Need? An Oracle-Based Sensitivity Analysis](https://arxiv.org/abs/2612.45651) (`cs.CV`, `cs.LG`) · 💻 [Code](https://github.com/UFSCar-LaSID/bg_gt_filter) · 🏷️ object detection
- [OmniRUA: A Unified Model for Real-Time and Full-Duplex Robot-Use Agents](https://arxiv.org/abs/2612.45239) (`cs.RO`, `cs.AI`) · 💻 [Code](https://github.com/boss-server-ops/OmniRUA) · 🏷️ vision-language
- [S$^2$Ctrl: Speculative Steering for Non-Blocking VLA Control](https://arxiv.org/abs/2612.45130) (`cs.RO`, `cs.CV`) · 🏷️ vision-language, VLM
- [Pair-IQA: Reference-based Image Quality Assessment via Guided Inspection](https://arxiv.org/abs/2612.44806) (`cs.CV`, `cs.AI`) · 🏷️ vision-language, VLM
- [Bringing Imagination to Life in Generative Augmented Reality](https://arxiv.org/abs/2612.44688) (`cs.CV`) · 🏷️ vision-language, VLM
- [Blue-Decide-2B: A Single-Pass Decision Model for Multi-Question Warehouse CCTV Monitoring](https://arxiv.org/abs/2612.44581) (`cs.CV`, `eess.IV`) · 🏷️ vision-language, VLM
- [SABER: Hierarchical Macro-to-Micro 2D Sprite Animation via Programmatic Block Editing and Palette-Aligned Pixel Refinement](https://arxiv.org/abs/2612.44427) (`cs.CV`, `cs.CL`, `cs.GR`) · 🏷️ vision-language, VLM
- [Unaligned RGBT UAV-Anti-UAV Tracking: A Benchmark](https://arxiv.org/abs/2612.44408) (`cs.CV`) · 💻 [Code](https://github.com/983632847/Awesome-Multimodal-Object-Tracking) · 🏷️ vision-language
- [DualCon-VG: Test-Time Reinforcement Learning for Visual Grounding via Dual Consistency](https://arxiv.org/abs/2612.44342) (`cs.CV`) · 🏷️ vision-language, VLM
- [DesignX: Coding and Generation for Recommendation-Based Visual Design](https://arxiv.org/abs/2612.43775) (`cs.CV`) · 🏷️ vision-language, VLM
- [Human-Scene Graph: Agentic Body-Aware Spatial Reasoning](https://arxiv.org/abs/2612.43410) (`cs.CV`, `cs.AI`) · 🏷️ vision-language, VLM
- [DuoRUA: Full-Duplex Human-Robot Interaction While Acting](https://arxiv.org/abs/2612.46803) (`cs.RO`, `cs.AI`, `cs.HC`) · 🏷️ vision-language
- [RegICL: In-Context Robot Learning with Region-Level Retrieval](https://arxiv.org/abs/2612.46574) (`cs.RO`, `cs.AI`, `cs.CV`) · 🏷️ vision-language
- [Agentic IoT Benchmarking Through End-to-End Evaluation of Small-Large Model Collaboration](https://arxiv.org/abs/2612.46468) (`cs.AI`) · 🏷️ AI agent
- [Deixis: Following Counterfactual Robot Instructions through Two Points](https://arxiv.org/abs/2612.46275) (`cs.RO`, `cs.CL`, `cs.CV`) · 🏷️ vision-language
- [PASAR-3D: Skeleton-Guided Part-Level Reconstruction of Road Furniture from a Single Image](https://arxiv.org/abs/2612.46247) (`cs.CV`) · 🏷️ 3D reconstruction
- [BAAI REAL: A Unified Evaluation Framework for Physical AI in Real-World Applications](https://arxiv.org/abs/2612.46224) (`cs.RO`, `cs.AI`) · 🏷️ vision-language
- [Structure-Aware Retrieval of UML Sequence Diagrams via Family-Based Contrastive Fine-Tuning](https://arxiv.org/abs/2612.46216) (`cs.AI`) · 🏷️ vision-language
- [EduGrade-All: Diagnosing Multimodal LLMs at Knowledge-Point Granularity on Authentic K-12 Student Work](https://arxiv.org/abs/2612.46072) (`cs.CL`, `cs.CV`) · 🏷️ vision-language
- [Autoregressive Models Represent Multi-Token Numbers as Place-Scaled Helices](https://arxiv.org/abs/2612.45987) (`cs.LG`, `cs.AI`, `cs.CL`) · 🏷️ VLM
- [Guideline-Grounded Neuro-Symbolic Inference for Explainable Endometrial Cancer Staging](https://arxiv.org/abs/2612.45919) (`cs.AI`) · 🏷️ VLM
- [Hough Regions for Joining Instance Localization and Segmentation](https://arxiv.org/abs/2612.45615) (`cs.CV`) · 🏷️ object detection
- [Priority-Aware Cooperative Semantic Communication for Resource-Constrained Edge Networks](https://arxiv.org/abs/2612.45566) (`cs.NI`, `cs.LG`) · 🏷️ object detection
- [SurgFlow: Discrete-Continuous Flow Matching for Plausible Surgical Scene Graphs](https://arxiv.org/abs/2612.45441) (`cs.CV`) · 🏷️ vision-language
- [Probabilistic Reasoning Over Visual Evidence for Compositional VQA](https://arxiv.org/abs/2612.45335) (`cs.CV`, `cs.AI`, `cs.LG`) · 🏷️ VLM
- [Comparative Performance Analysis of Classical and AI-Based Launch Adapter Ring Detection for Robotic On-Orbit Servicing](https://arxiv.org/abs/2612.45295) (`cs.RO`, `cs.CV`) · 🏷️ object detection
- [Benchmarking Zero-Shot RGB-Thermal Visual Grounding with Multimodal Large Language Models](https://arxiv.org/abs/2612.45206) (`cs.CV`) · 🏷️ vision-language
- [Internet of Artifacts: An Artifact-Centric Paradigm for Networked Autonomous AI Systems](https://arxiv.org/abs/2612.44684) (`cs.NI`, `cs.AI`, `cs.MA`) · 🏷️ AI agent
- [GoodRUA: A Practical Recipe for Efficient Post-Training of Robot-Use Agents](https://arxiv.org/abs/2612.44628) (`cs.RO`, `cs.AI`, `cs.LG`) · 🏷️ vision-language
- [GameLoop: Recurrent Decision Model for Real-Time Visual Game Control](https://arxiv.org/abs/2612.44595) (`cs.AI`) · 🏷️ vision-language
- [Where Cross-Modal Reasoning Distillation Hurts, and How to Undo It](https://arxiv.org/abs/2612.44510) (`cs.LG`, `cs.CL`, `cs.CV`) · 🏷️ vision-language
- [Structure over Appearance: Label-Efficient Pretraining for Neural Radiance Fields](https://arxiv.org/abs/2612.44466) (`cs.CV`, `cs.LG`) · 🏷️ object detection
- [Fixed-Group Temporal Compression Breaks Cross-Shot Binding](https://arxiv.org/abs/2612.44438) (`cs.CL`, `cs.CV`) · 🏷️ VLM
- [Failure-Driven Flywheel](https://arxiv.org/abs/2612.46009) (`cs.RO`, `cs.LG`) · 🏷️ vision-language
- [XMan-VLA: Training and Execution Recipesfor Everyday Humanoid Manipulation](https://arxiv.org/abs/2612.44350) (`cs.RO`, `cs.AI`) · 🏷️ vision-language
- [When Every Layer Says Success: Independent Measurement of Silent Policy Misses in Cross-System AI Workflows](https://arxiv.org/abs/2612.44307) (`cs.AI`) · 🏷️ AI agent
- [mdx-MaaS: A Scalable AI Inference Service on the Academic Cloud mdx](https://arxiv.org/abs/2612.44181) (`cs.DC`, `cs.LG`) · 🏷️ vision-language
- [STaR-VL: Capability-Aligned Reinforcement Learning for Visual-Temporal Memory](https://arxiv.org/abs/2612.44164) (`cs.CV`) · 🏷️ vision-language
- [PATROL-VL: Dual-Rate Surveillance Video Inspection and Stateless Explicit-Window Question Answering via Drift-Free Anchored Motion Potentials](https://arxiv.org/abs/2612.44094) (`cs.CV`, `cs.LG`) · 🏷️ VLM
- [How Long Is Long-Horizon? What the Label Tells Us About Task Length for LLM Agents](https://arxiv.org/abs/2612.43913) (`cs.CL`, `cs.AI`, `cs.DL`) · 🏷️ AI agent
- [Rule-Faithful Schema Filling for Subject-Aware Distractor Localization](https://arxiv.org/abs/2612.43666) (`cs.CV`) · 🏷️ vision-language
- [Does Synthesized Audio Help Action Recognition Beyond Its Predicted Label?](https://arxiv.org/abs/2612.43522) (`cs.CV`) · 🏷️ vision-language
- [PolarityVQA: A Diagnostic Benchmark and Reliability-Aware Protocol for Multi-Object Attribute Binding in Text-to-Image Evaluation](https://arxiv.org/abs/2612.43493) (`cs.CV`) · 🏷️ VLM
- [From VLA to WAM: Rethinking Hardware Architecture Design for Embodied AI](https://arxiv.org/abs/2612.43411) (`cs.AR`, `cs.LG`) · 🏷️ vision-language

</details>
<!-- LATEST_DIGEST_END -->

---

## Lưu trữ gần đây

<!-- ARCHIVE_INDEX_START -->
- [2026-12-30](archive/2026-12/2026-12-30.md)
<!-- ARCHIVE_INDEX_END -->

---

## Cách hoạt động

1. **Lịch chạy tự động:** GitHub Actions chạy mỗi sáng lúc **07:47 giờ Việt Nam (`47 0 * * *` UTC)** để sẵn sàng trước 08:00 sáng, và hỗ trợ chạy tay qua `workflow_dispatch`.
2. **Thu thập & Hợp nhất:** Kéo bài mới từ **arXiv API** (mặc định 96h để bao trọn cuối tuần) kết hợp **Hugging Face Daily Papers** (bổ sung lượt upvote và link GitHub), khử trùng bằng `arXiv ID` (bỏ suffix `v1/v2`) và đối chiếu `seen_papers.json`.
3. **Lọc 2 lớp:**
   - **Lớp 1 (Rule-based trong `config.yaml`):** Lọc theo chuyên mục arXiv, `include_keywords` và `exclude_keywords`.
   - **Lớp 2 (LLM — OpenAI `gpt-4o-mini` mặc định, hoặc Gemini / OpenAI-compatible):** Dùng Structured Output theo quy trình 2 bước (chọn lọc → tóm tắt theo lô) để lấy tối đa `max_papers_per_day` (mặc định 20 bài) chất lượng và sát chủ đề nhất rồi tóm tắt tiếng Việt. Toàn bộ các bài ứng viên còn lại qua Lớp 1 vẫn được liệt kê trong phần mở rộng `<details>`.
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
