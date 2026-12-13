---
source_count: 14
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-07-17
---

# Nghiên cứu tối ưu hóa thuật toán, Đánh giá mô hình và Khoa học máy tính — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Nghiên cứu tối ưu hóa thuật toán, Đánh giá mô hình và Khoa học máy tính]] · 14 nguồn · 🗓 2026-07-17

## Tổng hợp đầy đủ

- **Tối ưu hóa Main Thread trong lập trình Web**: Trái với lời khuyên phổ biến là "không bao giờ chặn main thread", nhà phát triển công cụ Fastary phát hiện ra rằng việc chuyển các tác vụ tính toán (như thao tác trên canvas khi chụp ảnh màn hình) sang background worker (Offscreen Document) trong Chrome extension có thể gây ra độ trễ từ 2 đến 3 giây do chi phí tuần tự hóa (serialization) và sao chép dữ liệu. Xử lý trực tiếp trên main thread trong một số trường hợp mang lại tốc độ phản hồi nhanh hơn.
- **Nén video thế hệ mới với DCVC-Mamba**: DCVC-MB là khung nén video thần kinh dành cho mã hóa B-frame, tích hợp chiến lược khung IBP, mô hình kết hợp không-thời gian dựa trên State Space Models (Mamba) để dự đoán hai chiều và cơ chế bỏ qua latents nhạy cảm với entropy. DCVC-MB giúp giảm BD-rate trung bình tới 8,98% so với các codec thần kinh trước đó và cải thiện tới 30,45% so với chuẩn truyền thống VTM-19.0-LDP.
- **Hệ thống chấm điểm luận WrAFT**: WrAFT sử dụng thiết kế mô-đun chia tác vụ đánh giá viết thành chấm điểm, phản hồi bề mặt và phản hồi sâu. WrAFT thử nghiệm các LLM lớn (LLaMA-3.3, GPT-4o, Claude 3.7) trên tập dữ liệu 480 bài luận TOEFL Independent Writing, đạt hệ số tương quan QWK là 0.84 và sai số RMSE là 0.44 so với điểm số chính thức của giám khảo.
- **Khả năng tư duy chiến lược của [[Radar — Đánh giá, Benchmark và Đo lường Năng lực LLM-MLLM|VLM]]**: [[Radar — Đánh giá hiệu năng và Bảo mật cho AI Agent doanh nghiệp|Benchmark]] SportD sử dụng 478 tình huống quyết định bóng (sút hoặc chuyền) từ FIFA World Cup 2022 để đánh giá các mô hình thị giác-ngôn ngữ lớn. Kết quả cho thấy mô hình tốt nhất chỉ chọn đúng hành động tối ưu trong 31,4% trường hợp (so với 38,9% của cầu thủ chuyên nghiệp) và có xu hướng chọn các phương án an toàn, ít biến động và ít đột phá hơn thực tế.
- **Các nghiên cứu thuật toán nổi bật khác**:
  - *C3R*: Lớp kiểm soát drop-in giúp chứng nhận hạn mức nhiễm bẩn tên miền chéo trong truy xuất đa miền mà không cần nhãn thời gian truy vấn.
  - *LDMR*: Khung giải quyết chu kỳ tự suy thoái và [[Radar — Chưng cất tri thức, học liên tục và dữ liệu pretraining|quên]] kiến thức cũ trong phát hiện vật thể 3D tăng dần (incremental 3D object detection).
  - *Contrastive Policy Optimization (CPO)*: Phương pháp định hình lợi thế nhận biết tính đúng đắn (correctness-aware advantage shaping) trong [[Học tăng cường]] với phần thưởng có thể kiểm chứng (RLVR).
  - *Tăng tốc thử nghiệm A/B*: Đề xuất giao thức tận dụng sự trùng lặp chính sách (policy overlap) để giảm nhiễu và tăng tốc độ thử nghiệm A/B trực tuyến.
  - *DINOv3 và bản đồ khuôn mặt*: Thử nghiệm cho thấy các đặc trưng tự giám sát đóng băng của DINOv3 có khả năng tự định hình hệ tọa độ khuôn mặt cấp vùng mà không cần huấn luyện chuyên biệt.
  - *Dynamic Manipulation Hypergraphs*: Khung siêu đồ thị động giúp nhận diện hành động phức tạp của con người (HAR) bằng cách mô hình hóa các mối quan hệ đa thực thể (tay, vật thể, công cụ, bề mặt).
  - *Closed-Loop Knowledge Dynamics*: Khung vận hành nghiên cứu lý do tại sao các hệ thống tri thức vòng lặp kín bị bão hòa và cách thức can thiệp cấu trúc để thoát khỏi các điểm thu hút (attractors).
  - *Đánh giá độ giải thích được (XAI)*: Đề xuất khung đánh giá toàn diện các phương pháp XAI (như LIME, SHAP) dựa trên ba khía cạnh: độ trung thực (fidelity), độ đơn giản (simplicity) và độ ổn định (stability).
  - *CausalGraphX*: Khung mạng thần kinh đồ thị phản thực tế giúp các cơ quan quản lý đánh giá và giải thích [[Radar — Quản trị và an toàn AI|rủi ro]] hệ thống trong mạng lưới tài chính toàn cầu.
  - *Tranh cãi tại [[Radar — Khóa Học Đánh Giá Hệ Thống AI Do Google và Kaggle Tổ Chức|Kaggle]]*: Cộng đồng xôn xao thảo luận về các bằng chứng không nhất quán trong quy trình đánh giá và lựa chọn người chiến thắng tại cuộc thi "[[Radar — Khóa Học Đánh Giá Hệ Thống AI Do Google và Kaggle Tổ Chức|Kaggle]] Measuring AGI".

## Nguồn (14)
- [[2026-07-17_radar_Evidence_of_inconsistencies_in|Evidence of inconsistencies in evaluation process and selection of winners]] · [link](https://www.kaggle.com/competitions/kaggle-measuring-agi/discussion/724918#3498423) · 📅 Fri, 17 Jul 2026 11:30:00 +0000
- [[2026-07-17_radar_When_It_Makes_Sense_To_Block_T|When It Makes Sense To “Block” The Main Thread]] · [link](https://smashingmagazine.com/2026/07/when-makes-sense-block-main-thread/) · 📅 Fri, 17 Jul 2026 08:00:00 GMT
- [[2026-07-17_radar_Certified_Domain_Consistency_f|Certified Domain Consistency for Multi-Domain Retrieval: Label-Free Per-Domain Contamination Control with Conformal Risk Guarantees]] · [link](https://arxiv.org/abs/2607.14157) · 📅 Fri, 17 Jul 2026 00:00:00 -0400
- [[2026-07-17_radar_Breaking_the_Model_Forgetting_|Breaking the Model Forgetting Cycle in Long-Incremental 3D Object Detection]] · [link](https://arxiv.org/abs/2607.14560) · 📅 Fri, 17 Jul 2026 00:00:00 -0400
- [[2026-07-17_radar_Beyond_Entropy_Correctness-Awa|Beyond Entropy: Correctness-Aware Advantage Shaping via Contrastive Policy Optimization]] · [link](https://arxiv.org/abs/2607.14614) · 📅 Fri, 17 Jul 2026 00:00:00 -0400
- [[2026-07-17_radar_Accelerating_AB-Tests_with_Cou|Accelerating A/B-Tests with Counterfactual Estimation: Reducing Variance through Policy Overlap]] · [link](https://arxiv.org/abs/2607.14604) · 📅 Fri, 17 Jul 2026 00:00:00 -0400
- [[2026-07-17_radar_Emergent_Region-Level_Facial_C|Emergent Region-Level Facial Correspondence in Frozen Vision Foundation Models]] · [link](https://arxiv.org/abs/2607.14423) · 📅 Fri, 17 Jul 2026 00:00:00 -0400
- [[2026-07-17_radar_Dynamic_Manipulation_Hypergrap|Dynamic Manipulation Hypergraphs for HAR: Beyond Pairwise Relations: Dynamic Manipulation Hypergraphs for Vision-Based Human Activity Recognition]] · [link](https://arxiv.org/abs/2607.14350) · 📅 Fri, 17 Jul 2026 00:00:00 -0400
- [[2026-07-17_radar_WrAFT_a_Modularized_Automated_|WrAFT: a Modularized Automated Writing Evaluation System for Argumentative Essays]] · [link](https://arxiv.org/abs/2607.14524) · 📅 Fri, 17 Jul 2026 00:00:00 -0400
- [[2026-07-17_radar_DCVC-MB_Neural_B-Frame_Video_C|DCVC-MB: Neural B-Frame Video Compression using State Space Models]] · [link](https://arxiv.org/abs/2607.14305) · 📅 Fri, 17 Jul 2026 00:00:00 -0400
- [[2026-07-17_radar_Closed-Loop_Knowledge_Dynamics|Closed-Loop Knowledge Dynamics: An Operational Framework for Saturation and Escape]] · [link](https://arxiv.org/abs/2607.14185) · 📅 Fri, 17 Jul 2026 00:00:00 -0400
- [[2026-07-17_radar_Towards_a_Unified_Multidimensi|Towards a Unified Multidimensional Explainability Metric: Evaluating Trustworthiness in AI Models]] · [link](https://arxiv.org/abs/2607.14315) · 📅 Fri, 17 Jul 2026 00:00:00 -0400
- [[2026-07-17_radar_SportD_Can_VLMs_Physically_Str|SportD: Can VLMs Physically Strategize?]] · [link](https://arxiv.org/abs/2607.14616) · 📅 Fri, 17 Jul 2026 00:00:00 -0400
- [[2026-07-17_radar_CausalGraphX_A_Counterfactual_|CausalGraphX: A Counterfactual Graph Neural Network Framework for Explainable Systemic Risk Assessment]] · [link](https://arxiv.org/abs/2607.14416) · 📅 Fri, 17 Jul 2026 00:00:00 -0400