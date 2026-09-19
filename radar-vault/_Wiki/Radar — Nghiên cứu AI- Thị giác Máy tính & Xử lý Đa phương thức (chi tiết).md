---
source_count: 4
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: '2026-07-18'
---

# Nghiên cứu AI: Thị giác Máy tính & Xử lý Đa phương thức — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Nghiên cứu AI- Thị giác Máy tính & Xử lý Đa phương thức]] · 4 nguồn · 🗓 2026-07-12

## Tổng hợp đầy đủ

- **Kết hợp chuyên gia dựa trên SHAP**: Nghiên cứu chỉ ra rằng việc giảm thiểu thuộc tính SHAP bằng phương pháp sum-abs giúp bảo toàn khối lượng thuộc tính của các chuyên gia đa phương thức có số chiều không bằng nhau, giúp mô hình XGAF đạt hiệu năng tương đương với phương pháp kết hợp sớm (early fusion) trên tập dữ liệu nhận diện cảm xúc MELD và CMU-MOSEI.
- **Tổng hợp dữ liệu TMI**: Để giải quyết sự mất cân bằng phân phối lớp trong phân đoạn thực thể từ vựng lớn, TMI kết hợp nhánh tạo ảnh T2I để đa dạng hóa ngữ cảnh và công cụ chỉnh sửa ảnh I2I mang tên VRAIN để chèn các thực thể hiếm gặp vào các vị trí hợp lý về mặt ngữ nghĩa, giúp cải thiện đáng kể chỉ số AP trên benchmark LVIS.
- **Bộ mã hóa dữ liệu bảng**: Nghiên cứu lần đầu tiên đánh giá các mô hình bảng SOTA làm bộ mã hóa trong thiết lập đa phương thức ảnh-bảng, chỉ ra các rào cản của mô hình học trong ngữ cảnh (In-Context Learning) khi xử lý nhãn thực thể và nhấn mạnh tầm quan trọng của việc lựa chọn bộ mã hóa phù hợp.
- **Chuyển đổi phong cách ảnh với StatLUT**: StatLUT giải quyết hiện tượng méo cấu trúc và dải màu (color banding) của các phương pháp cũ bằng cách sử dụng bộ trích xuất Lab-Extractor để lấy các đặc trưng thống kê màu sắc không phụ thuộc không gian. StatLUT sử dụng Transformer để dự đoán các bảng 3D LUT mượt mà và tích hợp mô hình khuếch tán nhẹ H-Diffuser để cho phép điều khiển phối màu trực tiếp bằng văn bản tự nhiên.

## Nguồn (4)
- [[2026-07-11_radar_SHAP-Weighted_Cross-Modal_Expe|SHAP-Weighted Cross-Modal Expert Fusion for Emotion and Sentiment Recognition: Evidence and Limits]] · [link](https://arxiv.org/abs/2607.08573) · 📅 Fri, 10 Jul 2026 00:00:00 -0400
- [[2026-07-11_radar_TMI_Text-to-Image_Meets_Image-|TMI: Text-to-Image Meets Image-to-Image for Complementary Data Synthesis to Boost Long-Tailed Instance Segmentation]] · [link](https://arxiv.org/abs/2607.08201) · 📅 Fri, 10 Jul 2026 00:00:00 -0400
- [[2026-07-11_radar_The_Importance_of_Encoder_Choi|The Importance of Encoder Choice:A Tabular-Image Study]] · [link](https://arxiv.org/abs/2607.07756) · 📅 Fri, 10 Jul 2026 00:00:00 -0400
- [[2026-07-11_radar_Multimodal_3D_LUT_Generation_v|Multimodal 3D LUT Generation via StatLUT with Statistical Features for Photorealistic Style Transfer]] · [link](https://arxiv.org/abs/2607.08227) · 📅 Fri, 10 Jul 2026 00:00:00 -0400

## Liên quan
- [[Radar — Ứng dụng AI trong Nông nghiệp và Nhận diện sinh học]]
- [[Radar — Nghiên cứu học thuật & Kỹ thuật tối ưu hóa AI]]