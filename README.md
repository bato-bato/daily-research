# Daily Research Digest (NCKH Tự Động)

Bản tin nghiên cứu khoa học tự động cập nhật mỗi sáng — giúp theo dõi nhanh các công trình AI và Thị giác máy tính mới nhất từ **arXiv** và **Hugging Face Daily Papers** mà không bị quá tải thông tin.

---

## Bản tin mới nhất

<!-- LATEST_DIGEST_START -->
> **Cập nhật:** 2026-12-31 14:26 (UTC+7) | **Nguồn:** arXiv + HF Daily | **Đã quét:** 1024 bài (968 bài mới) | **Qua Lớp 1:** 57 ứng viên | **Chọn lọc:** 20 bài | 📂 [Xem file lưu trữ](archive/2026-12/2026-12-31.md)

---

### 1. [MapNavBench: Diagnosing Navigation with Vision-Language Models under Map-to-World Gaps](https://arxiv.org/abs/2612.45578)
`HF Daily` · 📅 2026-12-27 · 🔥 HF: 2 upvotes · 💻 [Code](https://github.com/muxin-zhou/MapNavBench) · 🌐 [Project](https://muxin-zhou.github.io/MapNavBench/) · 📄 [PDF](https://arxiv.org/pdf/2612.45578)

- **Bài toán:** Làm thế nào để một robot có thể điều hướng trong Disneyland chỉ với bản đồ của khách tham quan?
- **Ý tưởng cốt lõi:** Bài báo giới thiệu MapNavBench, một benchmark đo lường khoảng cách giữa bản đồ và thế giới thực thông qua hai thang đo: Map Ladder và World Ladder.
- **Điểm nổi bật:** Kết quả cho thấy tỷ lệ thành công giảm từ 90% xuống 52% khi sử dụng bản đồ không chính xác, nhưng có thể trở lại 98% khi biết vị trí trên bản đồ.

---

### 2. [InMem: Your VLM Already Knows What to Remember in Streaming Video](https://arxiv.org/abs/2612.28931)
`HF Daily` · 📅 2026-12-18 · 🔥 HF: 6 upvotes · 🌐 [Project](https://inmem.pages.dev) · 📄 [PDF](https://arxiv.org/pdf/2612.28931)

- **Bài toán:** Làm thế nào để duy trì lịch sử hình ảnh trong video streaming trước khi có các truy vấn tương lai?
- **Ý tưởng cốt lõi:** InMem là một framework sử dụng mô hình trả lời đã được đóng băng để tổ chức lịch sử và hướng dẫn lựa chọn bằng cách phát hiện các chuyển tiếp sự kiện trong trạng thái ẩn của bộ giải mã.
- **Điểm nổi bật:** InMem đạt độ chính xác cao nhất trong các benchmark video streaming, vượt qua các mô hình bộ nhớ không cần đào tạo khác.

---

### 3. [VTETree: Mitigating Tool Unawareness of VLM-Based Agents via Visual-Centric Tool-Evidence Tree](https://arxiv.org/abs/2612.47801)
`cs.AI` · 📅 2026-12-30 · 💻 [Code](https://github.com/ran1812/VTETree) · 📄 [PDF](https://arxiv.org/pdf/2612.47801)

- **Bài toán:** Làm thế nào để cải thiện độ tin cậy của các tác nhân VLM khi sử dụng công cụ hình ảnh?
- **Ý tưởng cốt lõi:** VTETree là một framework không cần đào tạo, sử dụng cấu trúc cây để tổ chức chứng cứ hình ảnh từ công cụ, giúp cải thiện độ tin cậy trong việc gọi công cụ.
- **Điểm nổi bật:** VTETree vượt trội hơn các tác nhân hình ảnh tuần tự và hiệu quả ngay cả với các mô hình VLM quy mô 7B.

---

### 4. [SkyCUA: Towards Real-Time Computer-Use Agents](https://arxiv.org/abs/2612.48821)
`HF Daily` · 📅 2026-12-29 · 🔥 HF: 4 upvotes · 💻 [Code](https://github.com/Accio-org/SkyCUA) · 🌐 [Project](https://accio-org.github.io/SkyCUA) · 📄 [PDF](https://arxiv.org/pdf/2612.48821)

- **Bài toán:** Làm thế nào để giảm độ trễ trong việc thực hiện hành động của các tác nhân sử dụng máy tính?
- **Ý tưởng cốt lõi:** SkyCUA là một framework hai tốc độ, học dự đoán hành động trực tiếp trong khi vẫn duy trì lý luận rõ ràng trên một backbone đã đóng băng.
- **Điểm nổi bật:** SkyCUA giảm thời gian phản hồi trong các tác vụ phản ứng và trong các trò chơi thời gian thực, vượt qua lý luận gốc trong hầu hết các benchmark nhiều bước.

---

### 5. [Game as Environment: Advancing Spatial Reasoning in VLMs with a 3D Open-World Game](https://arxiv.org/abs/2612.47971)
`cs.CV` · 📅 2026-12-30 · 📄 [PDF](https://arxiv.org/pdf/2612.47971)

- **Bài toán:** Làm thế nào để cải thiện khả năng suy luận không gian trong các mô hình VLM với dữ liệu 3D?
- **Ý tưởng cốt lõi:** Game as Environment sử dụng trò chơi thế giới mở 3D để kiểm tra khả năng suy luận không gian của các mô hình VLM, cung cấp dữ liệu hình học chính xác và có thể mở rộng.
- **Điểm nổi bật:** Dữ liệu từ trò chơi nâng cao độ chính xác của các mô hình VLM lên đến 15.5 điểm phần trăm mà không có sự suy giảm.

---

### 6. [PreMo: Decoding Motion Trajectory from Frozen Vision Language Models for Robot Manipulation](https://arxiv.org/abs/2612.47921)
`cs.RO` `cs.AI` `cs.LG` · 📅 2026-12-30 · 📄 [PDF](https://arxiv.org/pdf/2612.47921)

- **Bài toán:** Làm thế nào để cải thiện điều khiển robot bằng các mô hình VLM mà không cần tạo lệnh văn bản chậm?
- **Ý tưởng cốt lõi:** PreMo cho thấy rằng các trạng thái ẩn của VLM đã mã hóa quỹ đạo cánh tay mong muốn, cho phép đọc quỹ đạo này một cách hiệu quả.
- **Điểm nổi bật:** PreMo cải thiện tỷ lệ thành công lên 8.8 điểm phần trăm so với tác nhân tạo văn bản và giảm thời gian thành công xuống 54%.

---

### 7. [SLALOM: Streaming Localization And Long-term Object Mapping from Video](https://arxiv.org/abs/2612.42257)
`HF Daily` · 📅 2026-12-24 · 🔥 HF: 2 upvotes · 🌐 [Project](https://fischer-tom.github.io/projects/slalom/) · 📄 [PDF](https://arxiv.org/pdf/2612.42257)

- **Bài toán:** Làm thế nào để xây dựng bản đồ đối tượng bền vững từ video mà không cần thông tin camera chính xác?
- **Ý tưởng cốt lõi:** SLALOM là một hệ thống RGB-only cho việc định vị camera và lập bản đồ đối tượng bền vững, sử dụng transformer đa quan điểm để dự đoán các tư thế camera và hình khối 3D.
- **Điểm nổi bật:** SLALOM đạt được độ chính xác cao hơn so với các phương pháp khác trong việc lập bản đồ đối tượng và định vị camera.

---

### 8. [Roadside-Aided Drift Correction for Streaming Visual Reconstruction](https://arxiv.org/abs/2612.48154)
`cs.CV` · 📅 2026-12-30 · 💻 [Code](https://github.com/DarrenWong/rsi_recon) · 📄 [PDF](https://arxiv.org/pdf/2612.48154)

- **Bài toán:** Làm thế nào để sửa lỗi trôi bản đồ trong tái cấu trúc 3D streaming từ video gắn trên xe?
- **Ý tưởng cốt lõi:** Bài báo nghiên cứu việc sử dụng cảm biến LiDAR bên đường để sửa lỗi trôi bản đồ bằng cách kết hợp các điểm neo vị trí từ LiDAR với các bản sửa đổi GNSS.
- **Điểm nổi bật:** Phương pháp này giảm RMSE 3D của tái cấu trúc streaming từ 119.15 m xuống 8.18 m trong các khu vực đô thị dày đặc.

---

### 9. [VGGSaT: Learning Pose and Geometry in Orbit](https://arxiv.org/abs/2612.48477)
`cs.CV` · 📅 2026-12-30 · 📄 [PDF](https://arxiv.org/pdf/2612.48477)

- **Bài toán:** Làm thế nào để cải thiện việc tái cấu trúc hình dạng và tư thế của tàu vũ trụ trong quỹ đạo?
- **Ý tưởng cốt lõi:** VGGSaT sử dụng các token cảnh có nhận thức về tiền cảnh để hướng dẫn việc ước lượng tư thế và tái cấu trúc hình học trong các mô hình 3D quy mô lớn.
- **Điểm nổi bật:** VGGSaT đạt được hiệu suất tốt nhất trong việc ước lượng tư thế và tái cấu trúc 3D, với khả năng tổng quát mạnh mẽ cho các mục tiêu chưa thấy.

---

### 10. [PHOIR: Point-Based Hand-Object Interaction Reconstruction in World Space from Egocentric Videos](https://arxiv.org/abs/2612.48124)
`cs.CV` · 📅 2026-12-30 · 📄 [PDF](https://arxiv.org/pdf/2612.48124)

- **Bài toán:** Làm thế nào để tái cấu trúc tương tác giữa tay và đối tượng từ video egocentric?
- **Ý tưởng cốt lõi:** PHOIR sử dụng một mô hình transformer để dự đoán các điểm mốc tay và hoàn thiện các điểm đối tượng thành các đám mây điểm nhất quán về mặt hình thái.
- **Điểm nổi bật:** PHOIR nhanh hơn nhiều so với các phương pháp tối ưu hóa nặng và đạt độ chính xác zero-shot vượt trội trên các benchmark ARCTIC và HO-Cap.

---

### 11. [ReconViaGen-Agent: Enhancing Open-Weight VLMs for Editable Scene Reconstruction](https://arxiv.org/abs/2612.48539)
`cs.CV` · 📅 2026-12-30 · 📄 [PDF](https://arxiv.org/pdf/2612.48539)

- **Bài toán:** Mô hình VLM mở vẫn chưa đạt được độ chính xác hình học như các mô hình đóng, gây khó khăn trong việc tái tạo cảnh nội thất.
- **Ý tưởng cốt lõi:** ReconViaGen-Agent là một khung cải thiện khả năng tái tạo cảnh của VLM mở mà không thay đổi trọng số của chúng, sử dụng ReconSceneNet để học cách đặt đối tượng chính xác trong các cảnh thực.
- **Điểm nổi bật:** ReconViaGen-Agent cải thiện chất lượng hình ảnh và độ chính xác chiều sâu trên các phòng ScanNet++, đạt được độ chính xác bề mặt tốt nhất trên SCANnotate++ và ADT Static.

---

### 12. [PAMPA: Photos And Multilingual Polygon Annotations](https://arxiv.org/abs/2612.48898)
`cs.CV` `cs.CL` · 📅 2026-12-30 · 🔥 HF Daily · 💻 [Code](https://github.com/NoeFlandre/PAMPA) · 🌐 [Project](https://noeflandre.github.io/PAMPA/) · 📄 [PDF](https://arxiv.org/pdf/2612.48898)

- **Bài toán:** Các tập dữ liệu văn bản địa lý hiện có cho mô hình VLM trong lĩnh vực cảm biến từ xa còn hạn chế về từ vựng và phạm vi địa lý.
- **Ý tưởng cốt lõi:** PAMPA là một bộ dữ liệu mở, đa ngôn ngữ với 118 triệu văn bản địa lý mô tả bề mặt Trái Đất, bao gồm các câu văn và hình ảnh được gán nhãn đa dạng.
- **Điểm nổi bật:** PAMPA cho thấy văn bản có liên quan đến sử dụng đất mang lại tín hiệu mạnh mẽ hơn và cải thiện khả năng dự đoán các lớp sinh cảnh EUNIS và ESA WorldCover so với các phương pháp cơ bản.

---

### 13. [SpatialStream: Internal Structure-Guided Adaptive Spatial Injection for Vision-Language Models](https://arxiv.org/abs/2612.47836)
`cs.CV` `cs.AI` · 📅 2026-12-30 · 📄 [PDF](https://arxiv.org/pdf/2612.47836)

- **Bài toán:** Mô hình VLM hiện tại gặp khó khăn trong việc xử lý lý thuyết không gian do thiếu các con đường nội bộ ổn định cho việc xử lý không gian.
- **Ý tưởng cốt lõi:** SpatialStream là một khung tiêm không gian thích ứng có hướng dẫn cấu trúc nội bộ, giúp cải thiện khả năng lý thuyết không gian của VLM bằng cách tiêm các đại diện hình học vào các khu vực thiếu hụt không gian.
- **Điểm nổi bật:** SpatialStream cải thiện đáng kể khả năng lý thuyết không gian của VLM trong khi vẫn duy trì hiệu suất đa phương thức tổng thể.

---

### 14. [ChemScientistBench: can AI agents work as computational chemists?](https://arxiv.org/abs/2612.48285)
`cs.AI` · 📅 2026-12-30 · 💻 [Code](https://github.com/lfy-123/ChemScientistBench) · 📄 [PDF](https://arxiv.org/pdf/2612.48285)

- **Bài toán:** Các tác nhân AI cần khả năng nghiên cứu độc lập và đưa ra kết luận đáng tin cậy mà không có kế hoạch nghiên cứu cụ thể.
- **Ý tưởng cốt lõi:** ChemScientistBench là một bộ tiêu chuẩn đánh giá khả năng nghiên cứu độc lập của các tác nhân AI trong hóa học tính toán, với 40 câu hỏi mở từ tài liệu.
- **Điểm nổi bật:** Các tác nhân hóa học đạt điểm trung bình từ 13.54 đến 64.67 trên 100, cho thấy sự khác biệt giữa việc thực hiện tính toán khoa học và nghiên cứu độc lập.

---

### 15. [Automating Planning Research with AI Agents](https://arxiv.org/abs/2612.48240)
`cs.AI` · 📅 2026-12-30 · 📄 [PDF](https://arxiv.org/pdf/2612.48240)

- **Bài toán:** Việc lập kế hoạch tự động hiện tại chủ yếu dựa vào các mô hình ngôn ngữ lớn mà không tận dụng được khả năng của các tác nhân AI trong nghiên cứu và kỹ thuật.
- **Ý tưởng cốt lõi:** Bài viết trình bày ba nghiên cứu trường hợp cho thấy các tác nhân AI có thể tự động hóa chu trình nghiên cứu và kỹ thuật, xây dựng và xác minh các kế hoạch hoàn chỉnh từ đầu.
- **Điểm nổi bật:** Tất cả ba dự án đều thành công, vượt qua các kế hoạch đã công bố mạnh nhất trong lĩnh vực của chúng và đạt được kết quả tốt trên gần 9000 nhiệm vụ benchmark.

---

### 16. [Asking or Confirming? How People and Simulated Users Answer AI Agents' Clarifying Questions](https://arxiv.org/abs/2612.49042)
`cs.CL` `cs.AI` `cs.HC` `cs.SE` · 📅 2026-12-30 · 💻 [Code](https://github.com/ZihanChen1995/asking-or-confirming) · 📄 [PDF](https://arxiv.org/pdf/2612.49042)

- **Bài toán:** Các tác nhân AI thường gặp khó khăn trong việc đặt câu hỏi làm rõ khi yêu cầu không rõ ràng, dẫn đến sự không nhất quán trong phản hồi.
- **Ý tưởng cốt lõi:** Nghiên cứu phân tích cách mà người dùng và các mô phỏng người dùng trả lời các câu hỏi làm rõ từ các tác nhân AI, cho thấy sự thiên lệch trong việc chọn lựa câu trả lời.
- **Điểm nổi bật:** Kết quả cho thấy người dùng thường không chọn lựa câu trả lời đầu tiên mà tác nhân đưa ra, và các mô phỏng người dùng có xu hướng không rời khỏi menu lựa chọn.

---

### 17. [RestoreJev: Learning Agentic Image Restoration with System One Decisions](https://arxiv.org/abs/2612.49100)
`cs.CV` · 📅 2026-12-30 · 💻 [Code](https://github.com/W2GenAI-Lab/RestoreJev) · 📄 [PDF](https://arxiv.org/pdf/2612.49100)

- **Bài toán:** Chất lượng phục hồi hình ảnh trong thực tế bị ảnh hưởng bởi thứ tự thực hiện các thao tác phục hồi.
- **Ý tưởng cốt lõi:** RestoreJev tái cấu trúc phục hồi hình ảnh như một quyết định tuần tự dưới mô hình Hệ thống Một của Jev, dự đoán phân phối xác suất cho các công cụ phục hồi.
- **Điểm nổi bật:** RestoreJev đạt được điểm LPIPS thấp nhất trong chế độ cân bằng và tốc độ xử lý nhanh hơn khoảng 60 lần so với 4KAgent.

---

### 18. [PAGE: Progress-Aware Reinforcement Learning with Hierarchical Advantage for Long-Horizon GUI Agents](https://arxiv.org/abs/2612.48089)
`cs.LG` · 📅 2026-12-30 · 📄 [PDF](https://arxiv.org/pdf/2612.48089)

- **Bài toán:** Các mô hình VLM lớn gặp khó khăn trong việc thực hiện các tác vụ GUI dài hạn do chi phí suy diễn cao.
- **Ý tưởng cốt lõi:** PAGE là một phương pháp huấn luyện RL mới, xây dựng trên việc tạo ra phần thưởng tiến trình tự động và tính toán lợi thế phân cấp để cải thiện hiệu suất của các mô hình VLM nhỏ.
- **Điểm nổi bật:** PAGE đạt được tỷ lệ thành công trung bình 79.3% với SVLM 8B, vượt qua các phương pháp cơ bản và đạt hiệu suất cạnh tranh với các mô hình VLM đóng.

---

### 19. [Vibe Trading: Natural-Language Strategy Generation with Deterministic Execution Guardrails](https://arxiv.org/abs/2612.48039)
`cs.AI` · 📅 2026-12-30 · 💻 [Code](https://github.com/openGildata/Vibe-Trading-GAOS) · 📄 [PDF](https://arxiv.org/pdf/2612.48039)

- **Bài toán:** Sự không chắc chắn do các mô hình ngôn ngữ lớn gây ra trong việc phát triển chiến lược giao dịch có thể tạo ra rủi ro cho các nhà đầu tư.
- **Ý tưởng cốt lõi:** Vibe-Trading GAOS là kiến trúc hai động cơ tách biệt lý luận xác suất khỏi tính toán tài chính xác định, đảm bảo tính chính xác trong việc phát triển chiến lược giao dịch.
- **Điểm nổi bật:** Kết quả thử nghiệm cho thấy tất cả chín thử nghiệm đầu cuối đều tạo ra đầu ra nghiên cứu, với bảy thử nghiệm đáp ứng các tiêu chí đã được đánh giá.

---

### 20. [Reflex-RUA: Fast and Cost-Effective Robot Use Agents via Co-Evolved Wrappers and Mixture-of-Policies](https://arxiv.org/abs/2612.47935)
`cs.RO` `cs.CV` · 📅 2026-12-30 · 📄 [PDF](https://arxiv.org/pdf/2612.47935)

- **Bài toán:** Việc sử dụng các tác nhân điều khiển robot gặp khó khăn do chi phí và thời gian gọi mô hình VLM lớn tại mỗi bước điều khiển.
- **Ý tưởng cốt lõi:** Reflex-RUA là một RUA hiệu quả, sử dụng hỗn hợp chính sách nhanh-chậm để điều hướng các thao tác hàng ngày và chuyển sang nhánh VLM chậm hơn khi cần thiết.
- **Điểm nổi bật:** Reflex-RUA-Turbo đạt tỷ lệ thành công 80.1% và giảm chi phí API tới 86.9% so với RoboProbe.

---

<details>
<summary>Danh sách toàn bộ các bài ứng viên khác qua Lớp 1 (37 bài)</summary>

- [MoganOCR-TR and TurkishOCR-Bench: A Vision-Language OCR Model and a Page-Level Benchmark for Turkish Document Parsing](https://arxiv.org/abs/2612.41708) (`HF Daily`) · 🔥 HF: 2 · 💻 [Code](https://github.com/moganai/TurkishOCR-Bench) · 🏷️ vision-language
- [Does Zooming In Move the Camera? Testing the Focal-Length Invariance of Metric Spatial Answers in Vision-Language Models](https://arxiv.org/abs/2612.47983) (`cs.CV`) · 🏷️ vision-language, VLM
- [Elastic Unified-Memory Co-Packing: Bidirectional KV-Sandbox Slab Swapping and Lifecycle-Aware Admission for Local AI Agent Fleets](https://arxiv.org/abs/2612.47674) (`cs.DC`, `cs.AI`, `cs.MA`) · 🏷️ VLM, AI agent
- [ShaderArt: Image-Conditioned Shader Code Generation with Vision-Language Models](https://arxiv.org/abs/2612.47350) (`cs.CV`, `cs.CL`, `cs.GR`) · 🏷️ vision-language, VLM
- [WeaveWAM: Weaving Public Human and Robotic Data into a Causal World Action Model](https://arxiv.org/abs/2612.48085) (`cs.RO`, `cs.AI`, `cs.CV`) · 🔥 HF: 1 · 🏷️ VLM
- [Judge the Image, Not the Words: Label-Free Self-Distillation against Text Bias in VLM Quality Judges](https://arxiv.org/abs/2612.49023) (`cs.CV`) · 🏷️ vision-language, VLM
- [Adversarially Robust Failure Monitoring for Vision--Language--Action Policies](https://arxiv.org/abs/2612.48217) (`stat.ML`, `cs.LG`) · 🏷️ vision-language
- [Uncertainty-Aware Risk Control for AI Agents](https://arxiv.org/abs/2612.48205) (`cs.AI`, `cs.CL`, `cs.LG`) · 🏷️ AI agent
- [Prune in Token Space, Recover in Logit Space: Residual Visual Compression for Efficient Diffusion VLMs](https://arxiv.org/abs/2612.48193) (`cs.CV`, `cs.AI`, `cs.LG`) · 🏷️ vision-language, VLM
- [The Visibility Trap: Visual Decoys Amplify Sycophancy in Vision-Language Models](https://arxiv.org/abs/2612.48087) (`cs.CV`) · 🏷️ vision-language
- [BasisMerge: Continual Merging of Vision-Language-Action Policies with Protected Singular Subspaces](https://arxiv.org/abs/2612.47872) (`cs.RO`, `cs.LG`) · 🏷️ vision-language
- [ChrestoMed: Designing the Dataset to train a 2B Vision-Language Model for the MMBU Challenge](https://arxiv.org/abs/2612.47743) (`cs.CV`) · 🏷️ vision-language
- [Distilling vision-language models into satellite classifiers without expert labels as training targets](https://arxiv.org/abs/2612.47679) (`physics.geo-ph`, `cs.CV`) · 🏷️ vision-language
- [Robustness Margins for Local Visual Perturbations in Vision-Language-Action Policies with Flow Matching](https://arxiv.org/abs/2612.47505) (`cs.RO`, `cs.LG`) · 🏷️ vision-language
- [Do Successful World Model Rollouts Survive Action Replay? A Paired Analysis of Vision-Language-Action Policies in LIBERO](https://arxiv.org/abs/2612.47436) (`cs.RO`, `cs.AI`, `cs.LG`) · 🏷️ vision-language
- [DECOY: Decoy Image Pairs for Robust Vision-Language Judge Rewards](https://arxiv.org/abs/2612.47409) (`cs.CV`, `cs.CL`, `cs.LG`) · 🏷️ vision-language
- [AI Agents Replacing Human Players: Application in Game Balancing](https://arxiv.org/abs/2612.48927) (`cs.AI`) · 🏷️ AI agent
- [Self-evolving AI agents acquire and transfer experimental know-how](https://arxiv.org/abs/2612.48797) (`physics.optics`, `cs.AI`, `quant-ph`) · 🏷️ AI agent
- [Automated Pre-Inspection of Building Energy Efficiency from Street-View Imagery](https://arxiv.org/abs/2612.48949) (`cs.CV`, `cs.LG`) · 🏷️ vision-language, VLM
- [FidOpt: A frictionless research exchange for biomedical imaging](https://arxiv.org/abs/2612.48856) (`cs.CV`, `cs.LG`) · 💻 [Code](https://github.com/fideus-labs/fidopt) · 🏷️ AI agent
- [What Improves a Native Vector Illustration Generator? An Empirical Study of a Set-Flow Model Developed under 43 Blind Pairwise Tests](https://arxiv.org/abs/2612.48847) (`cs.CV`, `cs.GR`) · 💻 [Code](https://github.com/LBK888/DreamDraw) · 🏷️ vision-language
- [Adapt Part of the Way: Class Text as a Prior for Few-Shot Self-Supervised Vision Models](https://arxiv.org/abs/2612.48575) (`cs.CV`) · 💻 [Code](https://github.com/DanielShalam/TAP) · 🏷️ vision-language
- [Task-Bound, Claim-Rich Authentication for Agent-to-Agent Communication](https://arxiv.org/abs/2612.48473) (`cs.CR`, `cs.AI`, `cs.MA`) · 💻 [Code](https://github.com/a2aproject/experimental-ext-cratb-auth) · 🏷️ AI agent
- [Robust Judges for Detecting Hallucinations and Biases in Multi-modal Educational Exams](https://arxiv.org/abs/2612.48457) (`cs.AI`) · 🏷️ object detection, VLM
- [Keep the Detail, Leave the Light: RGB-NIR Fusion for Depth at Night and under Overexposure](https://arxiv.org/abs/2612.48091) (`eess.IV`, `cs.CV`) · 💻 [Code](https://github.com/Darhan7/LaminaFuse) · 🏷️ 3D reconstruction
- [Why does $π_0$ forget to speak? Model stitching locates different captioning failures in $π_0$ and $π_{0.5}$](https://arxiv.org/abs/2612.47722) (`cs.CV`) · 🏷️ vision-language, VLM
- [What Clean Demonstrations Cannot Teach: Identifiability, Variance, and Contact Stability in Source-Only Bimanual Manipulation](https://arxiv.org/abs/2612.47340) (`cs.RO`, `cs.CV`, `cs.LG`) · 🏷️ vision-language, VLM
- [A Unified 3D Generation Model for the Agent Era](https://arxiv.org/abs/2612.49085) (`cs.CV`) · 🏷️ 3D reconstruction
- [Uncertainty-Guided Geo-Evidence Agentic Reranking for Ground-to-Satellite Geo-Localization with Limited Field of View](https://arxiv.org/abs/2612.48975) (`cs.CV`) · 🏷️ VLM
- [Scaling Laws for Evaluation Ambiguity in AI Control](https://arxiv.org/abs/2612.48776) (`cs.AI`, `cs.LG`) · 🏷️ AI agent
- [Replay-Consistent Is Not Correct: A Case Study and a Ground-Truth Test for Decision-Certificate Verifiers](https://arxiv.org/abs/2612.48620) (`cs.LG`) · 🏷️ AI agent
- [When the Robot's Eye is Captured: Diagnosing and Suppressing Object-Anchored Visual Shortcuts in Deployed Robot Foundation Models](https://arxiv.org/abs/2612.48454) (`cs.RO`, `cs.CV`) · 🏷️ vision-language
- [Unified video compression for human and machine vision](https://arxiv.org/abs/2612.48144) (`cs.CV`) · 🏷️ vision-language
- [RoboMurphy: Benchmarking Closed-Loop Recovery of Robot-Use Agents under Chained Physical Traps](https://arxiv.org/abs/2612.47970) (`cs.RO`, `cs.AI`, `cs.CV`) · 🏷️ vision-language
- [MotionFuse: Multi-Stream Motion Fusion for Motion Generation](https://arxiv.org/abs/2612.47675) (`cs.CV`) · 🏷️ VLM
- [Bayesian Optimization for Full Scaling Analysis of Foundation Models](https://arxiv.org/abs/2612.47552) (`cs.LG`, `cs.AI`, `stat.ML`) · 🏷️ vision-language
- [Machine Studying](https://arxiv.org/abs/2612.47254) (`cs.AI`, `cs.CL`, `cs.LG`) · 🏷️ AI agent

</details>
<!-- LATEST_DIGEST_END -->

---

## Lưu trữ gần đây

<!-- ARCHIVE_INDEX_START -->
- [2026-12-31](archive/2026-12/2026-12-31.md)
- [2026-12-30](archive/2026-12/2026-12-30.md)
<!-- ARCHIVE_INDEX_END -->

---

## Cách hoạt động

- **Cập nhật tự động mỗi sáng:** Bản tin mới được tổng hợp tự động trước 08:00 sáng (giờ Việt Nam) hằng ngày, giúp bạn nắm bắt nhanh các nghiên cứu mới mà không phải tự tìm kiếm thủ công.
- **Tổng hợp đa nguồn & chống trùng lặp:** Kết hợp bài mới công bố từ **arXiv** với các bài đang được cộng đồng quan tâm trên **Hugging Face Daily Papers** (kèm lượt bình chọn và liên kết mã nguồn nếu có), đồng thời loại bỏ bài đã xuất hiện trước đó để bản tin luôn mới.
- **Sàng lọc sát chuyên môn:** Lọc đúng lĩnh vực và chủ đề quan tâm, loại bỏ nội dung ngoài phạm vi để giảm nhiễu giữa hàng trăm bài báo công bố mỗi ngày.
- **Tóm tắt cô đọng bằng tiếng Việt:** Chọn lọc các bài nổi bật nhất để tóm tắt theo 3 ý chính (*Bài toán*, *Ý tưởng cốt lõi*, *Điểm nổi bật*), giúp đánh giá nhanh giá trị của từng bài trước khi đọc toàn văn — đồng thời vẫn liệt kê đầy đủ các bài liên quan khác ở cuối bản tin để không bỏ sót.
- **Lưu trữ theo lịch sử:** Mỗi bản tin ngày đều được lưu lại gọn gàng theo tháng và ngày để tiện tra cứu lại bất cứ lúc nào.
