---
source_count: 10
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: '2026-08-03'
---

# Nghiên cứu học thuật & Kỹ thuật tối ưu hóa AI — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Nghiên cứu học thuật & Kỹ thuật tối ưu hóa AI]] · 10 nguồn · 🗓 2026-07-17

## Tổng hợp đầy đủ

- **Phát hiện văn bản AI bằng ML cổ điển**: Nghiên cứu (15) chỉ ra văn bản do các LLM tạo ra vào đầu năm 2026 vẫn mang các đặc trưng thống kê mạnh mẽ. Công cụ demo trực tuyến AITextDetector đạt độ chính xác 85% trên tập kiểm tra mà không cần huấn luyện trên dữ liệu tổng quát quy mô lớn.
- **DharmaOCR & OvisOCR2**:
  - **DharmaOCR** (40) sử dụng quy trình huấn luyện hai giai đoạn (SFT và DPO) tập trung vào tiếng Bồ Đào Nha (Brazil), giúp tối ưu hóa dung lượng biểu diễn ngôn ngữ mục tiêu và vượt trội hơn các mô hình lớn như Mistral OCR4.
  - **OvisOCR2** (51) là mô hình phân tích tài liệu 0.8B chuyển đổi hình ảnh trang tài liệu trực tiếp sang định dạng Markdown (văn bản, công thức, bảng biểu). Mô hình kết hợp SFT, [[Học tăng cường]] (RL) trên nhánh 4B và chưng cất tri thức (distillation) để đạt điểm số dẫn đầu trên OmniDocBench v1.6 (96.58) và PureDocBench (75.06).
- **Tối ưu hóa thuật toán huấn luyện**:
  - **Weight Feedback (WF-Act-PC)** (53): Nghiên cứu chứng minh phương pháp mã hóa dự đoán (Predictive Coding) có thể loại bỏ hoàn toàn bước lan truyền ngược tự động (autograd backward pass) bằng cách tính toán cục bộ chuyển vị Jacobian thông qua ba giả định (đối xứng trọng số, kiểm soát chuẩn phổ mềm và xấp xỉ lân cận gần nhất cho MaxPool).
  - **Decoupled Transfer Learning** (56): Đề xuất chiến lược huấn luyện nhẹ bằng cách chỉ điều chỉnh các lớp chuẩn hóa (normalization layers) và tách biệt trích xuất đặc trưng khỏi tối ưu hóa bộ phân loại, giúp giảm đáng kể thời gian huấn luyện và lượng khí thải CO2 trong môi trường y tế/lâm sàng.
- **Quản trị dữ liệu và hành vi Agent**:
  - **OriginBlame (ob)** (54): Hệ thống truy vết nguồn gốc dữ liệu ở cấp độ bản ghi và token, giúp giải quyết các yêu cầu thu hồi dữ liệu của tác giả bằng cách tạo ra các tập dữ liệu cần quên (forget sets) chính xác, giảm thiểu tình trạng xóa thừa dữ liệu từ 101 lần xuống còn 1,3 lần.
  - **CAVA (Canonical Action Verification and Attestation)** (59): Khung quản trị thời gian chạy giúp chuyển đổi các hoạt động hỗn tạp của [[AI Agent]] (như viết mã, chuyển tiền, xuất dữ liệu) thành các đối tượng hành động chuẩn hóa để kiểm chứng và phê duyệt độc lập.
- **Các nghiên cứu khác**:
  - **Human4K** (50): Bộ dữ liệu tái tạo cơ thể người 3D đa góc nhìn độ phân giải 4K quy mô lớn với hơn 6 triệu hình ảnh đồng bộ hóa với hệ thống bắt chuyển động chuyên nghiệp Vicon.
  - **CASA-SDF** (58): Khung tái cấu trúc bề mặt ẩn thần kinh cho không gian trong nhà thông qua việc thích ứng không gian dựa trên độ cong và độ không đảm bảo.
  - **XRL qua ILP** (60): Đề xuất phương pháp giải thích chính sách học tăng cường (RL) bằng cách trích xuất các quy tắc ký hiệu thông qua Lập trình logic quy nạp (ILP).

---

## Nguồn (10)
- [[2026-07-17_radar_Detecting_LLM-Generated_Texts_|Detecting LLM-Generated Texts with “Classical” Machine Learning]] · [link](https://blog.lyc8503.net/en/post/llm-classifier/) · 📅 Thu, 16 Jul 2026 16:41:37 +0000
- [[2026-07-17_radar_Newer_Models_Same_Advantage|Newer Models, Same Advantage]] · [link](https://huggingface.co/blog/Dharma-AI/newer-models-same-advantages) · 📅 Thu, 16 Jul 2026 11:49:48 GMT
- [[2026-07-17_radar_Human4K_A_Large-Scale_4K_Multi|Human4K: A Large-Scale 4K Multi-View Mocap Dataset for Whole-Body 3D Human Reconstruction]] · [link](https://arxiv.org/abs/2607.13646) · 📅 Thu, 16 Jul 2026 00:00:00 -0400
- [[2026-07-17_radar_OvisOCR2_Technical_Report|OvisOCR2 Technical Report]] · [link](https://arxiv.org/abs/2607.13639) · 📅 Thu, 16 Jul 2026 00:00:00 -0400
- [[2026-07-17_radar_Weight_Feedback_Computes_the_J|Weight Feedback Computes the Jacobian Transpose Locally in Modern Deep Networks]] · [link](https://arxiv.org/abs/2607.13380) · 📅 Thu, 16 Jul 2026 00:00:00 -0400
- [[2026-07-17_radar_OriginBlame_Record-_and_Token-|OriginBlame: Record- and Token-Level Data Provenance for AI Training Datasets]] · [link](https://arxiv.org/abs/2607.13037) · 📅 Thu, 16 Jul 2026 00:00:00 -0400
- [[2026-07-17_radar_Beyond_Backbone_Backpropagatio|Beyond Backbone Backpropagation: A Decoupled Strategy for Efficient Transfer Learning]] · [link](https://arxiv.org/abs/2607.13043) · 📅 Thu, 16 Jul 2026 00:00:00 -0400
- [[2026-07-17_radar_CASA-SDF_Curriculum-Aware_Spat|CASA-SDF: Curriculum-Aware Spatial Adaptation with Curvature-Guided Density for Neural Implicit Surface Reconstruction]] · [link](https://arxiv.org/abs/2607.13492) · 📅 Thu, 16 Jul 2026 00:00:00 -0400
- [[2026-07-17_radar_CAVA_Canonical_Action_Verifica|CAVA: Canonical Action Verification and Attestation for Runtime Governance of Agentic AI Systems]] · [link](https://arxiv.org/abs/2607.13716) · 📅 Thu, 16 Jul 2026 00:00:00 -0400
- [[2026-07-17_radar_Explaining_Reinforcement_Learn|Explaining Reinforcement Learning Agents via Inductive Logic Programming]] · [link](https://arxiv.org/abs/2607.13655) · 📅 Thu, 16 Jul 2026 00:00:00 -0400

## Liên quan
- [[Radar — Trích xuất dữ liệu & Lớp ngữ nghĩa cho AI-BI (Data Extraction & Semantic Layer)]]
- [[Radar — Đánh giá, Benchmark và Đo lường Năng lực LLM-MLLM]]