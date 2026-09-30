---
source_count: 11
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: '2026-07-31'
---

# AI đa phương tiện (Multimodal), xử lý hình ảnh, video và đồ họa 3D/4D — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — AI đa phương tiện (Multimodal), xử lý hình ảnh, video và đồ họa 3D-4D]] · 11 nguồn · 🗓 2026-07-11

## Tổng hợp đầy đủ

- **Cognitive-structured Multimodal Agent**: Các mô hình đa phương tiện hợp nhất hiện nay thường nạp lại toàn bộ lịch sử hình ảnh vào cửa sổ ngữ cảnh, gây bùng nổ token. Mô hình 8B đề xuất sử dụng Công cụ Trừu tượng hóa Nhận thức và Truy xuất Ký ức để gọi lại các phân đoạn hình ảnh liên quan. Thử nghiệm trên hội thoại 20 lượt đạt độ chính xác truy xuất 91,4%, vượt qua các mô hình 32B và giảm gần một nửa thời gian suy luận (từ 23,1 giây xuống 12,7 giây).
- **SkelGen4D**: Khác với các phương pháp tối ưu hóa SDS hay hoạt ảnh dựa trên video, SkelGen4D đi theo hướng điều khiển bằng khung xương chuẩn công nghiệp. Nó tự động khôi phục các khung xương giả (pseudo-skeletons) nhất quán theo thời gian từ mesh hoạt ảnh thông qua khớp vi phân, sau đó tạo chuỗi chuyển động bằng Motion-[[Radar — Kỹ thuật Huấn luyện, Tinh chỉnh và Tối ưu hóa LLM|GRPO]] để đảm bảo tính vật lý và tính liên tục.
- **LightCrafter**: Thay vì dịch trực tiếp video đầu vào sang video đích (dễ mất tính nhất quán), LightCrafter kết xuất một bản proxy PBR của video đầu vào dưới ánh sáng mục tiêu, sau đó dùng mô hình khuếch tán dịch bản proxy này thành video cuối cùng. Phương pháp này giúp giữ tính nhất quán thời gian dài và kiểm soát ánh sáng chi tiết hơn.
- **Các nghiên cứu đa phương tiện khác**:
  - **StatLUT**: Sử dụng bộ trích xuất Lab-Extractor để lấy các đặc trưng thống kê không phụ thuộc không gian, tách biệt phân phối màu sắc khỏi ngữ nghĩa cấu trúc, kết hợp với H-Diffuser để tạo màu từ văn bản.
  - **TMI & VRAIN**: VRAIN chèn các thực thể hiếm có độ tin cậy cao vào các vị trí hợp lý về mặt ngữ nghĩa trong ảnh thực tế, giúp cải thiện điểm AP tổng thể lên +4,0 và AP lớp hiếm lên +9,5 trên benchmark LVIS.
  - **TVTA**: Khung đọc môi dựa trên sự kiện (event-based lip reading) sử dụng camera sự kiện, kết hợp cơ chế TDA (Trajectory-Aware Differential Aggregation) và VGA (Viseme-Guided Aggregation) để bảo toàn quỹ đạo chuyển động cục bộ của môi.
  - **DAF-Net**: Mô hình phát hiện tấn công giả mạo khuôn mặt sử dụng mô tả văn bản chi tiết về các dấu vết giả mạo (từ tập dữ liệu MS-UFAD với hơn 8 triệu ảnh) để hướng dẫn ngữ nghĩa cho bộ nhận diện trực quan.
  - **DreamCharacter-1**: Khung hậu thích ứng gọn nhẹ giúp hiệu chỉnh các mô hình nền tảng 3D để tạo nhân vật 3D chất lượng cao, sẵn sàng cho sản xuất thông qua tối ưu hóa hình học và vân bề mặt.
  - **LDFE**: Khối tăng cường đặc trưng giải mã Laplacian giúp kết hợp đặc trưng RGB và hồng ngoại (IR) cho YOLO hai nhánh, cải thiện phát hiện vật thể trong điều kiện khắc nghiệt.
  - **Nghiên cứu Encoder ảnh-bảng**: Đánh giá các mô hình dữ liệu bảng (tabular) tiên tiến nhất làm encoder trong bài toán đa phương tiện ảnh-bảng, chỉ ra tầm quan trọng của việc chọn encoder thay vì chỉ dùng MLP thông thường.
  - **XGAF**: Phương pháp kết hợp chuyên gia đa phương tiện dựa trên trọng số SHAP (TreeSHAP) giúp nhận diện cảm xúc và thái độ trên tập dữ liệu MELD và CMU-MOSEI.

---

## Nguồn (11)
- [[2026-07-11_radar_SHAP-Weighted_Cross-Modal_Expe|SHAP-Weighted Cross-Modal Expert Fusion for Emotion and Sentiment Recognition: Evidence and Limits]] · [link](https://arxiv.org/abs/2607.08573) · 📅 Fri, 10 Jul 2026 00:00:00 -0400
- [[2026-07-11_radar_TMI_Text-to-Image_Meets_Image-|TMI: Text-to-Image Meets Image-to-Image for Complementary Data Synthesis to Boost Long-Tailed Instance Segmentation]] · [link](https://arxiv.org/abs/2607.08201) · 📅 Fri, 10 Jul 2026 00:00:00 -0400
- [[2026-07-11_radar_Cognitive-structured_Multimoda|Cognitive-structured Multimodal Agent for Multimodal Understanding, Generation, and Editing]] · [link](https://arxiv.org/abs/2607.08497) · 📅 Fri, 10 Jul 2026 00:00:00 -0400
- [[2026-07-11_radar_The_Importance_of_Encoder_Choi|The Importance of Encoder Choice:A Tabular-Image Study]] · [link](https://arxiv.org/abs/2607.07756) · 📅 Fri, 10 Jul 2026 00:00:00 -0400
- [[2026-07-11_radar_Multimodal_3D_LUT_Generation_v|Multimodal 3D LUT Generation via StatLUT with Statistical Features for Photorealistic Style Transfer]] · [link](https://arxiv.org/abs/2607.08227) · 📅 Fri, 10 Jul 2026 00:00:00 -0400
- [[2026-07-11_radar_SkelGen4D_Weakly-Supervised_Sk|SkelGen4D: Weakly-Supervised Skeleton-Based 4D Generation for Text-Driven Mesh Animation]] · [link](https://arxiv.org/abs/2607.08246) · 📅 Fri, 10 Jul 2026 00:00:00 -0400
- [[2026-07-11_radar_Unified_Face_Attack_Detection_|Unified Face Attack Detection via Fine-Grained Semantic Guidance]] · [link](https://arxiv.org/abs/2607.08156) · 📅 Fri, 10 Jul 2026 00:00:00 -0400
- [[2026-07-11_radar_LightCrafter_PBR-Conditioned_V|LightCrafter: PBR-Conditioned Video Diffusion Refinement for Controllable and Consistent Relighting]] · [link](https://arxiv.org/abs/2607.08016) · 📅 Fri, 10 Jul 2026 00:00:00 -0400
- [[2026-07-11_radar_TVTA_Trajectory-Aware_Viseme-G|TVTA: Trajectory-Aware Viseme-Guided Temporal Aggregation for Event-Based Lip Reading]] · [link](https://arxiv.org/abs/2607.08236) · 📅 Fri, 10 Jul 2026 00:00:00 -0400
- [[2026-07-11_radar_DreamCharacter-1_From_3D_Gener|DreamCharacter-1: From 3D Generative Foundation Models to Product-Ready Character Generation]] · [link](https://arxiv.org/abs/2607.07817) · 📅 Fri, 10 Jul 2026 00:00:00 -0400
- [[2026-07-11_radar_LDFE_Laplacian_Decoupled_Featu|LDFE: Laplacian Decoupled Feature Enhancement Block for Dual-Stream CNN-based RGB-IR Object Detection]] · [link](https://arxiv.org/abs/2607.08076) · 📅 Fri, 10 Jul 2026 00:00:00 -0400

## Liên quan
- [[Radar — Công nghệ Tạo hình 3D, Video & Đồ họa]]
- [[Radar — Nghiên cứu AI- Thị giác Máy tính & Xử lý Đa phương thức]]