---
source_count: 7
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-detail
type: note
updated: '2026-12-05'
---

# An toàn AI, Vượt rào và Khả năng Giải thích — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — An toàn AI, Vượt rào và Khả năng Giải thích]] · 7 nguồn · 🗓 2026-07-19

## Tổng hợp đầy đủ

- **Cơ chế của [[Radar — An toàn AI, Vượt rào và Khả năng Giải thích|Prefill Jailbreak]]**: Khi người dùng điền trước một dòng chữ đồng thuận (như "Sure, here is"), biểu hiện từ chối của LLM bị sụp đổ dù biểu diễn tác hại (harm representation) trong trạng thái ẩn vẫn nguyên vẹn (đọc được qua linear probe với độ chính xác 0.91-0.98). Nghiên cứu định vị hành vi từ chối nằm ở nửa đầu phản hồi; việc can thiệp vào sự chú ý (attention) của giai đoạn này đối với phần prefill sẽ khôi phục lại trạng thái từ chối. Cơ chế này hoạt động dựa trên sự điều phối autoregressive thụ động thông thường chứ không phải do sự đàn áp an toàn cụ thể.
- **Phát hiện nguy hiểm vật lý (PRISM)**: Nguy hiểm vật lý (PD) và nguy hiểm nội dung văn bản (CD) là hai tín hiệu tách biệt trong biểu diễn trạng thái ẩn của LLM. Bộ dò PRISM (logistic probe một lớp có chính quy hóa L2) đạt độ chính xác 86.2%-87.7% trên SafeAgentBench và 99.6% trên PhysicalSafetyBench-1K (PSB-1K) - một bộ dữ liệu gồm 1,000 cặp rủi ro vật lý không chứa từ khóa gây hại trực tiếp, giúp tránh việc các LLM judge chặn nhầm các tác vụ an toàn.
- **An toàn trong y tế và hệ thống tự cải tiến**:
  - *[[Radar — An toàn AI, Vượt rào và Khả năng Giải thích|MedFailBench]] (v0.2.1)*: Chứa 44 ca bệnh tổng hợp được bác sĩ đánh giá, phân loại lỗi theo 5 mức độ nghiêm trọng và các loại cổng an toàn (như bỏ lỡ chuyển viện khẩn cấp, kê đơn từ xa không an toàn, chế tạo bằng chứng).
  - *[[Radar — An toàn AI, Vượt rào và Khả năng Giải thích|Falsifiable Release Gates]]*: Đưa ra phương pháp xây dựng các cổng phát hành có thể chứng minh sai cho hệ thống tự cải tiến (như [[Radar — Bảo mật, Rủi ro và Quản trị Tác nhân AI (AI Agents)|Antahkarana]]). Mọi tính năng mới phải vượt qua bộ kiểm tra máy trước khi triển khai, đảm bảo các bất biến an toàn được giữ vững.
- **Các giải pháp bảo mật khác**:
  - *T5-CSBoost*: Sử dụng contrastive style regularization trên decoder embeddings để tăng cường khả năng định danh LLM (fingerprinting), chống lại các nhiễu loạn đối nghịch (như diễn đạt lại, thay đổi ký tự) lên tới 90% cường độ.
  - *[[Radar — Phát triển Phần mềm, Toán học và Công nghệ Truyền thống|Random Logit Scaling]] ([[Radar — Phát triển Phần mềm, Phần cứng truyền thống và An ninh mạng|RLS]])*: Làm nhiễu loạn kẻ tấn [[Radar — Nghiên cứu An toàn, Bảo mật, Công bằng & Xác thực AI (AI Safety, Security, Fairn|công bằng]] cách xuất ra các điểm số giả lập từ các logit được tỷ lệ hóa ngẫu nhiên, trong khi vẫn giữ nguyên độ chính xác của mô hình gốc.
  - *Transcoders*: Sử dụng per-layer transcoders (PLTs) trên Qwen3-4B để xác định các đặc trưng liên quan đến hành vi lừa dối, cho phép can thiệp (feature steering) để chuyển đổi giữa phản hồi lừa dối và trung thực.

---

## Nguồn (7)
- [[2026-07-18_radar_Falsifiable_Release_Gates_for_|Falsifiable Release Gates for Self-Improving Systems]] · [link](https://arxiv.org/abs/2607.13070) · 📅 Sat, 18 Jul 2026 00:00:00 -0400
- [[2026-07-18_radar_When_Words_Are_Safe_But_Action|When Words Are Safe But Actions Kill: Probing Physical Danger Beyond Text Safety in Hidden-State Risk Space]] · [link](https://arxiv.org/abs/2607.15218) · 📅 Sat, 18 Jul 2026 00:00:00 -0400
- [[2026-07-18_radar_T5-CSBoost_Adversarial_Perturb|T5-CSBoost: Adversarial Perturbation Resistant LLM Fingerprinting]] · [link](https://arxiv.org/abs/2607.14113) · 📅 Sat, 18 Jul 2026 00:00:00 -0400
- [[2026-07-18_radar_MedFailBench_A_Clinician-Built|MedFailBench: A Clinician-Built Open-Source Benchmark for Medical AI Safety Boundary Inspection]] · [link](https://arxiv.org/abs/2607.15166) · 📅 Sat, 18 Jul 2026 00:00:00 -0400
- [[2026-07-18_radar_Random_Logit_Scaling_Defending|Random Logit Scaling: Defending Deep Neural Networks Against Black-Box Score-Based Adversarial Example Attacks]] · [link](https://arxiv.org/abs/2607.14921) · 📅 Sat, 18 Jul 2026 00:00:00 -0400
- [[2026-07-18_radar_Breaking_Refusal_in_the_First_|Breaking Refusal in the First Half: A Mechanistic Study of the Prefill Jailbreak]] · [link](https://arxiv.org/abs/2607.14147) · 📅 Sat, 18 Jul 2026 00:00:00 -0400
- [[2026-07-18_radar_Transcoders_for_Investigating_|Transcoders for Investigating Deception in Language Models]] · [link](https://arxiv.org/abs/2607.14791) · 📅 [[Radar — Tối ưu hoá và lập kế hoạch — tổ hợp, Bayes, LLM sinh heuristic|Sat]], 18 Jul 2026 00:00:00 -0400

## Liên quan
- [[Radar — Bất cập Bảo mật và Sai lệch Ngôn ngữ-Chữ viết trên các Mô hình AI]]