---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-07-04
status: draft
source_count: 6
---

# Ứng dụng AI trong Y tế, Dự báo và Phân tích An toàn — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Ứng dụng AI trong Y tế, Dự báo và Phân tích An toàn]] · 6 nguồn · 🗓 2026-07-04

## Tổng hợp đầy đủ

- **Y tế và Chẩn đoán hình ảnh**:
  - **NeuroBridge** giải quyết sự tinh vi và không đồng nhất của các thay đổi cấu trúc não do bệnh thoái hóa thần kinh gây ra. Bằng cách kết hợp phân đoạn hồi hải mã, phân loại teo hồi hải mã và các mục tiêu tái cấu trúc, NeuroBridge đạt độ chính xác vượt trội (88.17% cho AD vs bình thường trong ADNI, và 82.78% trong OASIS), mở ra khả năng sàng lọc cơ hội dựa trên xác suất thực tế.
  - Trong phân loại ảnh siêu âm, việc thiếu tri thức lâm sàng thường làm giảm khả năng ứng dụng thực tế của AI. Khung hai nhánh mới đề xuất tích hợp các thuộc tính y khoa không phụ thuộc vào miền (domain-agnostic) làm tiền đề, kết hợp nhánh phân loại truyền thống thông qua mô-đun quyết định thích ứng để đưa ra các bằng chứng chẩn đoán mà con người có thể hiểu được.
  - Đối với nhận diện ECG, mô hình mạng tích chập đồ thị (GCN) hai luồng có hướng tận dụng các điểm mốc PRQST quan trọng để mô phỏng cả chu kỳ nội bộ và liên chu kỳ ECG, giúp cải thiện đáng kể hiệu suất phát hiện các danh mục bệnh hiếm gặp (F1 đạt 76.3%).
- **Dự báo năng lượng và An toàn công cộng**:
  - **UniWind** giải quyết thách thức trong dự báo điện gió khi dữ liệu thực tế thường bị nhiễu bởi các trạng thái vận hành như dừng hoạt động hoặc cắt giảm công suất. Bằng cách kết hợp bộ ước lượng vật lý (đường cong công suất chia sẻ) và bộ mã hóa trạng thái ẩn, UniWind định tuyến thông tin qua một bộ hiệu chỉnh chuyên gia để đưa ra dự báo chính xác trước một ngày trên hơn 20 tập dữ liệu thực tế.
  - Hệ thống phân tích an toàn đường sắt đa phương thức đề xuất một đường ống bằng chứng (proof-of-concept pipeline) sử dụng mô hình VLM nhỏ gọn được tinh chỉnh. Hệ thống này nạp cả dữ liệu hình ảnh giao lộ và dữ liệu cấu trúc (báo cáo tai nạn lịch sử của FRA) để chấm điểm rủi ro an toàn, đạt độ tương quan 0.492 với đánh giá của chuyên gia thực tế.

---

## Nguồn (6)
- [[2026-07-04_radar_Boosting_Ultrasound_Image_Clas|Boosting Ultrasound Image Classification via Attribute-Guided Dual-Branch Framework]] · [link](https://arxiv.org/abs/2607.01648) · 📅 Fri, 03 Jul 2026 00:00:00 -0400
- [[2026-07-04_radar_Domain_Knowledge_Based_Tempora|Domain Knowledge Based Temporal-Spatial Graph Convolution Network for ECG Recognition]] · [link](https://arxiv.org/abs/2607.01282) · 📅 Fri, 03 Jul 2026 00:00:00 -0400
- [[2026-07-04_radar_NeuroBridge_Bridging_Multi-Tas|NeuroBridge: Bridging Multi-Task MRI Knowledge for Neurodegenerative Disease Diagnosis]] · [link](https://arxiv.org/abs/2607.01401) · 📅 Fri, 03 Jul 2026 00:00:00 -0400
- [[2026-07-04_radar_Multi-modal_Rail_Crossing_Safe|Multi-modal Rail Crossing Safety Analysis]] · [link](https://arxiv.org/abs/2607.01365) · 📅 Fri, 03 Jul 2026 00:00:00 -0400
- [[2026-07-04_radar_UniWind_Toward_Unified_Day-Ahe|UniWind: Toward Unified Day-Ahead Wind Power Forecasting via Physics-Informed State Routing]] · [link](https://arxiv.org/abs/2607.01670) · 📅 Fri, 03 Jul 2026 00:00:00 -0400
- [[2026-07-04_radar_Itextsuperscript2RiMA_Spectral|I\textsuperscript{2}RiMA: Spectral Riemannian Representation with Temporal Attention for Mental Stress Detection based on EEG Signals]] · [link](https://arxiv.org/abs/2607.01279) · 📅 Fri, 03 Jul 2026 00:00:00 -0400
