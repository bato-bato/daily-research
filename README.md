# Daily Research Digest (NCKH Tự Động)

Bản tin nghiên cứu khoa học tự động cập nhật mỗi sáng — giúp theo dõi nhanh các công trình AI và Thị giác máy tính mới nhất từ **arXiv** và **Hugging Face Daily Papers** mà không bị quá tải thông tin.

---

## Bản tin mới nhất

<!-- LATEST_DIGEST_START -->
> **Cập nhật:** 2027-01-02 08:30 (UTC+7) | **Nguồn:** arXiv + HF Daily | **Đã quét:** 1029 bài (968 bài mới) | **Qua Lớp 1:** 49 ứng viên | **Chọn lọc:** 20 bài | 📂 [Xem file lưu trữ](archive/2027-01/2027-01-02.md)

---

### 1. [MetaEnv: Learning to Build an Agent-Native World](https://arxiv.org/abs/2612.39189)
`HF Daily` · 📅 2026-12-22 · 🔥 HF: 27 upvotes · 💻 [Code](https://github.com/Violet24K/MetaEnv) · 📄 [PDF](https://arxiv.org/pdf/2612.39189)

- **Bài toán:** Thế giới không nhất thiết phải phù hợp với các tác nhân AI, do đó cần có cách tiếp cận mới để tối ưu hóa môi trường cho các tác nhân này.
- **Ý tưởng cốt lõi:** Bài báo giới thiệu MetaEnv, một khung làm việc hướng dẫn trải nghiệm để tối ưu hóa môi trường cho các tác nhân AI, dựa trên các nguyên tắc chung và kinh nghiệm cụ thể của môi trường.
- **Điểm nổi bật:** MetaEnv đạt được hiệu suất vượt trội so với nhiều phương pháp cơ bản trên các benchmark đa dạng, cho thấy khả năng thích ứng tốt với các môi trường thực tế.

---

### 2. [LFO-BTG: A Symbolic Connection Approach for Decoupling Probabilistic VLM Planning and Execution via First-Principles Skills and Typed Behavior Trees](https://arxiv.org/abs/2612.50728)
`cs.RO` `cs.AI` · 📅 2026-12-31 · 💻 [Code](https://github.com/katsushi-ikeuchi/LFO-BTG) · 📄 [PDF](https://arxiv.org/pdf/2612.50728)

- **Bài toán:** Các mô hình Vision-Language-Action (VLA) hiện tại gặp khó khăn trong việc triển khai thực tế do chi phí dữ liệu cao và yêu cầu tinh chỉnh phức tạp.
- **Ý tưởng cốt lõi:** Bài báo đề xuất LFO-BTG, một phương pháp mới tách rời lập kế hoạch và thực thi bằng cách sử dụng cây hành vi có kiểu, cho phép các mô hình VLM hiện đại kết hợp các kỹ năng nguyên tắc mà không cần sự can thiệp của con người.
- **Điểm nổi bật:** LFO-BTG cho thấy khả năng hoàn thành các tác vụ như chuyển chai và giao hàng mà không cần sự hướng dẫn của con người, giảm đáng kể số lần gọi API so với các phương pháp trước.

---

### 3. [It Takes Two: Learning from Replayed Robot Failures via Proactive and Reactive Takeovers](https://arxiv.org/abs/2612.51119)
`HF Daily` · 📅 2026-12-30 · 🔥 HF: 20 upvotes · 🌐 [Project](https://wozengyi.github.io/RoboITT/) · 📄 [PDF](https://arxiv.org/pdf/2612.51119)

- **Bài toán:** Các chính sách VLA thường không có ví dụ tốt hơn để học hỏi từ các thử nghiệm thất bại, dẫn đến khó khăn trong việc cải thiện hiệu suất.
- **Ý tưởng cốt lõi:** RoboITT là một phương pháp sau đào tạo cho phép phát lại các thử nghiệm thất bại với hai điểm tiếp cận: chủ động và phản ứng, nhằm cải thiện chính sách hành động.
- **Điểm nổi bật:** Phương pháp này đã nâng cao tỷ lệ thành công từ 70.68% lên 83.28% trong các tác vụ RoboTwin 2.0, cho thấy hiệu quả rõ rệt trong việc học từ thất bại.

---

### 4. [Benchmarking vision-language models for coding iRAP road attributes from street imagery](https://arxiv.org/abs/2612.50339)
`cs.CV` `cs.AI` · 📅 2026-12-31 · 📄 [PDF](https://arxiv.org/pdf/2612.50339)

- **Bài toán:** Việc mã hóa các thuộc tính đường bộ từ hình ảnh đường phố theo chương trình iRAP hiện tại rất chậm và khó mở rộng.
- **Ý tưởng cốt lõi:** Bài báo kiểm tra khả năng tự động hóa mã hóa iRAP bằng cách sử dụng các mô hình VLM đã được tinh chỉnh, so với các mô hình học có giám sát để cải thiện độ chính xác và khả năng chuyển giao.
- **Điểm nổi bật:** Các mô hình VLM đã tinh chỉnh đạt được độ chính xác cao hơn so với các mô hình học có giám sát, cho thấy tiềm năng trong việc tự động hóa đánh giá an toàn đường bộ.

---

### 5. [Driving Through Wildfire Smoke: Closed-Loop Benchmarking and Failure Diagnosis of Vision-Language-Action Models for Autonomous Driving](https://arxiv.org/abs/2612.49912)
`cs.CV` `cs.RO` · 📅 2026-12-31 · 💻 [Code](https://github.com/Mi3-Lab/driving-through-weather) · 📄 [PDF](https://arxiv.org/pdf/2612.49912)

- **Bài toán:** Dữ liệu lái xe thực tế trong điều kiện khói cháy rừng rất hiếm, gây khó khăn cho việc kiểm tra các mô hình lái xe tự động.
- **Ý tưởng cốt lõi:** Bài báo giới thiệu một benchmark vòng kín trong NVIDIA Isaac Sim để đánh giá các mô hình lái xe trong điều kiện khói, sử dụng thông tin từ các kịch bản lái xe khác nhau.
- **Điểm nổi bật:** Mô hình Alpamayo 1.5 đã giảm độ trôi ngang trung bình tới 85.7% trong không khí trong lành và 83.5% dưới khói, cho thấy khả năng cải thiện đáng kể trong điều kiện khó khăn.

---

### 6. [ConsCa: Context-Aware Scale Estimation for Long-Horizon Monocular 3D Reconstruction](https://arxiv.org/abs/2612.49943)
`cs.CV` · 📅 2026-12-31 · 📄 [PDF](https://arxiv.org/pdf/2612.49943)

- **Bài toán:** Sự trôi quy mô là một thách thức lớn trong việc tái tạo 3D đơn mắt dài hạn, dẫn đến biến dạng quỹ đạo camera và hình học cảnh.
- **Ý tưởng cốt lõi:** ConsCa được giới thiệu như một phương pháp ước lượng quy mô dựa trên ngữ cảnh, giúp duy trì tham chiếu quy mô liên tục cho tối ưu hóa chuyển động cục bộ.
- **Điểm nổi bật:** ConsCa đạt được độ chính xác ATE RMSE thấp nhất trên các bộ dữ liệu KITTI, VBR và Kimera-Multi, giảm 30.9% so với phương pháp tốt thứ hai.

---

### 7. [DualRepNet: Exploiting Complementary Evidence for Event-Based Tiny Object Detection](https://arxiv.org/abs/2612.50796)
`cs.CV` · 📅 2026-12-31 · 📄 [PDF](https://arxiv.org/pdf/2612.50796)

- **Bài toán:** Việc phát hiện các đối tượng nhỏ trong môi trường phức tạp với camera sự kiện gặp nhiều khó khăn do thiếu thông tin hình ảnh rõ ràng.
- **Ý tưởng cốt lõi:** DualRepNet được đề xuất để khai thác bằng chứng bổ sung từ các sự kiện thô mà không cần học hoặc ước lượng chuyển động, giúp cải thiện khả năng phát hiện đối tượng nhỏ.
- **Điểm nổi bật:** Phương pháp này cải thiện chỉ số giao nhau trên toàn bộ (IoU) lên 11.3 điểm phần trăm và giảm tỷ lệ báo động giả tới 65.8% so với phương pháp PACT.

---

### 8. [Beyond Attacker Identification: Robust Collaborative Perception via Benign Adversarial Perturbation](https://arxiv.org/abs/2612.50442)
`cs.CV` · 📅 2026-12-31 · 📄 [PDF](https://arxiv.org/pdf/2612.50442)

- **Bài toán:** Trong cảm nhận hợp tác, các nhiễu đối kháng có thể làm giảm khả năng phát hiện đối tượng của các phương tiện kết nối.
- **Ý tưởng cốt lõi:** BAP được đề xuất như một phương pháp phòng thủ sau khi hợp nhất, không yêu cầu xác định kẻ tấn công hay tính năng đáng tin cậy của ego.
- **Điểm nổi bật:** BAP cải thiện mAP@50 từ 37.93 đến 50.15 điểm dưới các cuộc tấn công tiêu chuẩn, cho thấy khả năng bảo vệ mạnh mẽ trong các tình huống thực tế.

---

### 9. [An Agent-Native Compliance Database: Verifiable Records, Erasure and Oversight for AI Agents under the EU AI Act, DORA and GDPR](https://arxiv.org/abs/2612.49247)
`cs.AI` · 📅 2026-12-30 · 💻 [Code](https://github.com/ZIZKA-AI-SL/zizkadb-research) · 📄 [PDF](https://arxiv.org/pdf/2612.49247)

- **Bài toán:** Các tổ chức sử dụng tác nhân AI cần duy trì hồ sơ tự động về hoạt động của các tác nhân này để tuân thủ các quy định pháp lý.
- **Ý tưởng cốt lõi:** ZizkaDB được phát triển như một cơ sở dữ liệu tuân thủ cho các tác nhân AI, cho phép ghi lại, xóa và giám sát các hoạt động của tác nhân theo các quy định như EU AI Act và GDPR.
- **Điểm nổi bật:** Các thử nghiệm cho thấy ZizkaDB có thể xác minh hồ sơ với độ chính xác cao và phát hiện các lỗi trong quá trình ghi nhận, tất cả đều được khắc phục trước khi công bố.

---

### 10. [FlemingBench: How Many Scientific Discoveries Are Our AI Agents Missing?](https://arxiv.org/abs/2612.50532)
`cs.AI` · 📅 2026-12-31 · 📄 [PDF](https://arxiv.org/pdf/2612.50532)

- **Bài toán:** Các tác nhân AI có thể bỏ lỡ nhiều khám phá khoa học quan trọng khi chỉ tập trung vào nhiệm vụ ban đầu.
- **Ý tưởng cốt lõi:** FlemingBench được giới thiệu như một benchmark để đánh giá khả năng khám phá vượt ra ngoài nhiệm vụ ban đầu của các tác nhân AI.
- **Điểm nổi bật:** Điểm số ExDiscovery trung bình của tám tác nhân AI chỉ đạt 14.0%, cho thấy tỷ lệ bỏ lỡ khám phá lên tới 86.0%, nhấn mạnh tầm quan trọng của việc đánh giá khả năng khám phá của các tác nhân.

---

### 11. [SnakeVLA: A Vision-Language-Action Model for Snake Robots](https://arxiv.org/abs/2612.50583)
`cs.RO` `cs.CV` · 📅 2026-12-31 · 📄 [PDF](https://arxiv.org/pdf/2612.50583)

- **Bài toán:** Mô hình VLA cho robot rắn cần giải quyết vấn đề xác định mục tiêu trong không gian hẹp mà không có nền tảng cố định.
- **Ý tưởng cốt lõi:** SnakeVLA là mô hình VLA đầu tiên cho robot rắn, sử dụng một mô hình ngôn ngữ-ảnh để xác định mục tiêu từ góc nhìn thấp của camera gắn trên robot.
- **Điểm nổi bật:** SnakeVLA đạt tỷ lệ thành công 64.8% trong việc tìm kiếm người trong các thử nghiệm thực tế, vượt trội so với các mô hình VLA hiện có.

---

### 12. [MM-ImpBench: Measuring Multimodal Implicitness for Graded Evaluation of Vision--Language Models](https://arxiv.org/abs/2612.49855)
`cs.CV` `cs.CL` · 📅 2026-12-31 · 📄 [PDF](https://arxiv.org/pdf/2612.49855)

- **Bài toán:** Khả năng nhận diện ý nghĩa ngụ ý của các mô hình VLM còn hạn chế, ảnh hưởng đến các nhiệm vụ quan trọng như phát hiện ngôn ngữ thù địch.
- **Ý tưởng cốt lõi:** MM-ImpBench giới thiệu MM-ImpScore, một chỉ số đo lường tính ngụ ý đa phương thức, cho phép đánh giá mức độ ngụ ý của các cặp hình ảnh-văn bản một cách liên tục.
- **Điểm nổi bật:** MM-ImpBench phân loại các mẫu từ sáu tập dữ liệu hiện có và cho thấy độ chính xác của các mô hình VLM giảm khi mức độ ngụ ý tăng lên.

---

### 13. [Towards Unbiased Test-Time Adaptation for Vision-Language Models](https://arxiv.org/abs/2612.49853)
`cs.CV` · 📅 2026-12-31 · 📄 [PDF](https://arxiv.org/pdf/2612.49853)

- **Bài toán:** Sự thích ứng thời gian kiểm tra cho các mô hình VLM hiện tại gặp khó khăn trong việc duy trì độ chính xác do thiên lệch trong phân bổ lớp.
- **Ý tưởng cốt lõi:** U-TTA là phương pháp mới giúp điều chỉnh phân bổ lớp và xây dựng bộ phân loại, sử dụng cơ chế điều chỉnh dựa trên lịch sử để giảm thiểu sai sót trong phân bổ.
- **Điểm nổi bật:** U-TTA cho thấy hiệu suất thích ứng mạnh mẽ trong nhiều cài đặt, đồng thời duy trì 95% thông lượng zero-shot của CLIP trên ImageNet-1K.

---

### 14. [SLIDE: Semantic Layout Information Decodability and Evolution in Vision-Language Models for Document Understanding](https://arxiv.org/abs/2612.51009)
`cs.CV` · 📅 2026-12-31 · 📄 [PDF](https://arxiv.org/pdf/2612.51009)

- **Bài toán:** Cách mà các mô hình VLM đại diện cho thông tin bố cục tài liệu vẫn chưa được hiểu rõ.
- **Ý tưởng cốt lõi:** Nghiên cứu độ khả thi của thông tin bố cục hình học và logic trong các mô hình VLM thông qua việc kiểm tra từng lớp và sử dụng probing tuyến tính.
- **Điểm nổi bật:** Kết quả cho thấy các thành phần hình học có thể được giải mã từ các lớp encoder sớm, trong khi các thành phần logic đạt đỉnh ở các lớp mô hình ngôn ngữ trung gian.

---

### 15. [Splice: Vision-Language Models Share Perception, Not Reasoning](https://arxiv.org/abs/2612.50862)
`cs.CV` `cs.AI` `cs.LG` `cs.RO` · 📅 2026-12-31 · 📄 [PDF](https://arxiv.org/pdf/2612.50862)

- **Bài toán:** Mặc dù các mô hình VLM có thể tương đồng trong việc đại diện thế giới, nhưng khả năng tiếp tục tính toán của chúng lại không rõ ràng.
- **Ý tưởng cốt lõi:** Splice là phương pháp cho phép một mô hình VLM nguồn truyền trạng thái ẩn cho một mô hình VLM đích, giúp cải thiện hiệu suất mà không cần xem video.
- **Điểm nổi bật:** Splice cho phép các mô hình VLM đích đạt được 79-97% lợi ích từ việc xem video, vượt trội hơn so với các phương pháp chuyển giao trước đó.

---

### 16. [Discovering Sequential Color Encodings for Machine Map Reading through Vision-Language Model Feedback](https://arxiv.org/abs/2612.49971)
`cs.CV` `cs.AI` `cs.HC` · 📅 2026-12-31 · 📄 [PDF](https://arxiv.org/pdf/2612.49971)

- **Bài toán:** Thiết kế màu sắc bản đồ truyền thống dựa vào cảm nhận của con người, nhưng khả năng máy móc tự tối ưu hóa màu sắc vẫn chưa rõ ràng.
- **Ý tưởng cốt lõi:** Chúng tôi phát triển một khung làm việc khép kín sử dụng phản hồi từ mô hình VLM để tối ưu hóa các bảng màu choropleth tuần tự thông qua tối ưu hóa Bayesian.
- **Điểm nổi bật:** Các bảng màu cuối cùng đạt được độ chính xác cao hơn từ 7.74-8.01 điểm phần trăm so với các bảng màu ban đầu, cho thấy tiềm năng của phản hồi từ máy trong thiết kế màu sắc.

---

### 17. [What Breaks When Capabilities Compose? Conditioned Counting in Vision-Language Models](https://arxiv.org/abs/2612.50117)
`cs.CV` · 📅 2026-12-31 · 📄 [PDF](https://arxiv.org/pdf/2612.50117)

- **Bài toán:** Độ tin cậy của các mô hình VLM khi kết hợp các khả năng vẫn chưa được xác định rõ ràng.
- **Ý tưởng cốt lõi:** Chúng tôi giới thiệu một biện pháp can thiệp dựa trên độc lập để đánh giá khả năng đếm có điều kiện, kết hợp đếm đối tượng với nhận diện thuộc tính hoặc quan hệ không gian.
- **Điểm nổi bật:** Nghiên cứu cho thấy sự can thiệp không gian có ảnh hưởng lớn đến độ chính xác của mô hình, với một số mô hình giảm hiệu suất lên đến 48.7 điểm phần trăm.

---

### 18. [Tracing the Evidence: Faithful Token Attribution Through Vision-Language Reasoning](https://arxiv.org/abs/2609.37656)
`HF Daily` · 📅 2026-12-29 · 🔥 HF: 2 upvotes · 🌐 [Project](https://vtrace-attribution.github.io/) · 📄 [PDF](https://arxiv.org/pdf/2609.37656)

- **Bài toán:** Khó khăn trong việc xác định chứng cứ hỗ trợ cho các phản hồi của mô hình VLM lớn.
- **Ý tưởng cốt lõi:** VTrace là một khung phân bổ token đa phương thức, cho phép theo dõi đóng góp đầu vào thông qua các lý luận trung gian và điều chỉnh điểm phân bổ giữa các phương thức.
- **Điểm nổi bật:** VTrace cho thấy độ chính xác cao hơn trong việc phân bổ token so với bảy phương pháp cơ bản khác trên sáu benchmark lý luận hình ảnh.

---

### 19. [OpenLAM: A Latent Action Foundation Model for World Modeling and Robot Control](https://arxiv.org/abs/2612.49308)
`cs.RO` `cs.AI` · 📅 2026-12-30 · 💻 [Code](https://github.com/primotion-ai/OpenLAM) · 📄 [PDF](https://arxiv.org/pdf/2612.49308)

- **Bài toán:** Mô hình hành động tiềm ẩn cần giải quyết vấn đề học hành động từ video không có nhãn để cải thiện khả năng điều khiển robot.
- **Ý tưởng cốt lõi:** OpenLAM là một mô hình nền tảng học không gian hành động tiềm ẩn từ video egocentric, cho phép robot học từ video không có nhãn.
- **Điểm nổi bật:** OpenLAM đạt được tỷ lệ thành công cao hơn trong điều khiển thực tế và cải thiện dự đoán video có điều kiện, cho thấy khả năng giám sát chuyển động chung.

---

### 20. [DrstiBench: Right Look, Wrong Word: Does Readout Break Attribute Binding in Crowded Scenes?](https://arxiv.org/abs/2612.49252)
`cs.CV` · 📅 2026-12-30 · 💻 [Code](https://github.com/NoviceCoderInfinity/DrstiBench) · 📄 [PDF](https://arxiv.org/pdf/2612.49252)

- **Bài toán:** Khi một hình ảnh chứa nhiều đối tượng tương tự, mô hình thường gặp lỗi trong việc gán thuộc tính cho đúng đối tượng.
- **Ý tưởng cốt lõi:** DrstiBench là một benchmark chẩn đoán mới, cho phép đánh giá lỗi gán thuộc tính mà không cần nhãn thuộc tính của con người.
- **Điểm nổi bật:** Kết quả cho thấy tỷ lệ lỗi gán thuộc tính từ 9% đến 55%, với 77% đến 91% lỗi sao chép thuộc tính từ đối tượng khác trong cùng một hình ảnh.

---

<details>
<summary>Danh sách toàn bộ các bài ứng viên khác qua Lớp 1 (29 bài)</summary>

- [SecondLook: Post-Hoc Self-Verification of Radiology Reports Generated by Vision-Language Models](https://arxiv.org/abs/2612.50182) (`cs.AI`, `cs.CL`) · 🏷️ vision-language
- [DirectDraw: Evaluating Proposal-Free 3D Car Annotation with Vision-Language Models for Detector Training](https://arxiv.org/abs/2612.50067) (`cs.CV`) · 🏷️ vision-language
- [Curbing Reward Hacking in AI Agent Swarms Performing Knowledge Work: Evidence From Swarms of up to 100,000 Agents](https://arxiv.org/abs/2612.49975) (`cs.HC`, `cs.AI`, `cs.MA`) · 🏷️ AI agent
- [Monotone Camera Response Calibration for HDR 3D Reconstruction](https://arxiv.org/abs/2612.49401) (`cs.CV`) · 🏷️ 3D reconstruction
- [Newtonometry: Benchmarking AI Agents on Applied Science](https://arxiv.org/abs/2612.49532) (`cs.AI`, `cs.CL`) · 🏷️ AI agent
- [Revisiting spherical SIFT](https://arxiv.org/abs/2612.50864) (`cs.CV`) · 💻 [Code](https://github.com/kstoneriv3/spherical-sift) · 🏷️ 3D reconstruction
- [COVE: Concept Vocabulary Evolution for Streaming Continual Visual Instruction Tuning](https://arxiv.org/abs/2612.50699) (`cs.CV`, `cs.LG`, `eess.IV`) · 💻 [Code](https://github.com/tongzixin716716/COVE) · 🏷️ vision-language
- [Video PageIndex: Deciding Where to Look in Video Understandin](https://arxiv.org/abs/2612.49580) (`cs.CV`) · 🏷️ vision-language, VLM
- [When to Resize, When to Prune? Training-Free Visual Token Compression via Rate-Distortion Routing and On-Manifold Selection](https://arxiv.org/abs/2612.49553) (`cs.CV`) · 🏷️ vision-language, VLM
- [Manina-4B-HD-2.0: Pure Native GUI Grounding with Coordinate GRPO and Foveated Refinement](https://arxiv.org/abs/2612.49343) (`cs.CV`, `cs.CL`, `cs.HC`) · 🏷️ vision-language, VLM
- [PersonalOSWorld: Benchmarking Persistent Personal Agents in Real Computer Environments](https://arxiv.org/abs/2612.51073) (`cs.CL`, `cs.CV`) · 🏷️ AI agent
- [Evolving Physics Simulators via Next-Frame Prediction with Agent Swarms](https://arxiv.org/abs/2612.51061) (`cs.AI`) · 🏷️ vision-language
- [Peacodec: Automatic Compressor Discovery with AI](https://arxiv.org/abs/2612.51042) (`cs.AI`) · 🏷️ AI agent
- [CFG-DAgger: Learning from Corrections, Steering Away from Mistakes](https://arxiv.org/abs/2612.51021) (`cs.RO`, `cs.CV`) · 🏷️ vision-language
- [Serving π0.5 on One Intel Arc Pro B70: Accuracy, Latency and Moving Scenes](https://arxiv.org/abs/2612.50598) (`cs.RO`, `cs.LG`) · 🏷️ vision-language
- [Where to Focus Matters: Cubic Unfolding Interaction for Efficient Semi-Dense Feature Matching](https://arxiv.org/abs/2612.50547) (`cs.CV`, `cs.LG`) · 🏷️ 3D reconstruction
- [What Aggregate Accuracy Hides in Multimodal Agent Memory](https://arxiv.org/abs/2612.50504) (`cs.CL`, `cs.CV`, `cs.IR`) · 🏷️ vision-language
- [Robometrics: Benchmarking Human Capabilities for Generalist Humanoid Robots](https://arxiv.org/abs/2612.50307) (`cs.RO`, `cs.LG`) · 🏷️ vision-language
- [TwinRecon: Unposed Generative Reconstruction via Coupled Shape-Pointmap Diffusion](https://arxiv.org/abs/2612.50274) (`cs.CV`) · 🏷️ 3D reconstruction
- [Safety $\times$ Security: AgentS$^2$Range for Evaluating Long-Horizon Cyber Attacks on Agent-based Systems](https://arxiv.org/abs/2612.50228) (`cs.CR`, `cs.AI`) · 🏷️ AI agent
- [Agentic Data Quality Control for Geospatial In-Situ Time Series](https://arxiv.org/abs/2612.50152) (`cs.CV`, `physics.data-an`) · 🏷️ vision-language
- [ConCap: Constraint- and Capability-Aware Brain-Cerebellum Collaboration for Robotic Manipulation](https://arxiv.org/abs/2612.50045) (`cs.RO`, `cs.AI`) · 🏷️ vision-language
- [ChainIT Agentic Complete Commerce: Runtime Provable Identity, Authority, Compliance, and Governed Execution for AI-Initiated Commerce](https://arxiv.org/abs/2612.50030) (`cs.CR`, `cs.AI`, `q-fin.GN`) · 🏷️ AI agent
- [STGSD: Street Gaussians with DIFIX for High-Quality Novel View Synthesis](https://arxiv.org/abs/2612.50024) (`cs.CV`) · 🏷️ 3D reconstruction
- [MemoWrist: Spatial Memory for Real-Time Robot Manipulation with a Single Wrist Camera](https://arxiv.org/abs/2612.49995) (`cs.RO`, `cs.CV`) · 🏷️ vision-language
- [InterReason: Sharing and Shaping Situated Reasoning with AR Agents](https://arxiv.org/abs/2612.49956) (`cs.HC`, `cs.AI`) · 🏷️ AI agent
- [RoGE: Benchmarking Robot Adaptation in a Changing World](https://arxiv.org/abs/2612.49708) (`cs.RO`, `cs.LG`) · 🏷️ vision-language
- [Generalization Across Reference Sequences in Transformer-Based Quadrotor Motor Control](https://arxiv.org/abs/2612.49425) (`cs.RO`, `cs.LG`, `eess.SY`) · 🏷️ vision-language
- [Can an Embodied Agent Act Now? AuthActBench: A Diagnostic Benchmark for Authorization-Aware Action under Visual Uncertainty](https://arxiv.org/abs/2612.49213) (`cs.CR`, `cs.AI`, `cs.CV`) · 🏷️ vision-language

</details>
<!-- LATEST_DIGEST_END -->

---

## Lưu trữ gần đây

<!-- ARCHIVE_INDEX_START -->
- [2027-01-02](archive/2027-01/2027-01-02.md)
- [2027-01-01](archive/2027-01/2027-01-01.md)
- [2026-12-31](archive/2026-12/2026-12-31.md)
- [2026-12-30](archive/2026-12/2026-12-30.md)
<!-- ARCHIVE_INDEX_END -->

---

## Cách hoạt động

- **Cập nhật tự động mỗi sáng:** Bản tin mới được tổng hợp tự động lúc 08:30 sáng (giờ Việt Nam) hằng ngày, giúp bạn nắm bắt nhanh các nghiên cứu mới mà không phải tự tìm kiếm thủ công.
- **Tổng hợp đa nguồn & chống trùng lặp:** Kết hợp bài mới công bố từ **arXiv** với các bài đang được cộng đồng quan tâm trên **Hugging Face Daily Papers** (kèm lượt bình chọn và liên kết mã nguồn nếu có), đồng thời loại bỏ bài đã xuất hiện trước đó để bản tin luôn mới.
- **Sàng lọc sát chuyên môn:** Lọc đúng lĩnh vực và chủ đề quan tâm, loại bỏ nội dung ngoài phạm vi để giảm nhiễu giữa hàng trăm bài báo công bố mỗi ngày.
- **Tóm tắt cô đọng bằng tiếng Việt:** Chọn lọc các bài nổi bật nhất để tóm tắt theo 3 ý chính (*Bài toán*, *Ý tưởng cốt lõi*, *Điểm nổi bật*), giúp đánh giá nhanh giá trị của từng bài trước khi đọc toàn văn — đồng thời vẫn liệt kê đầy đủ các bài liên quan khác ở cuối bản tin để không bỏ sót.
- **Lưu trữ theo lịch sử:** Mỗi bản tin ngày đều được lưu lại gọn gàng theo tháng và ngày để tiện tra cứu lại bất cứ lúc nào.
