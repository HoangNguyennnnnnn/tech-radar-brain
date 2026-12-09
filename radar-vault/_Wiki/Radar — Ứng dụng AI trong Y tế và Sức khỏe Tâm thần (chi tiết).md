---
source_count: 4
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-04
---

# Ứng dụng AI trong Y tế và Sức khỏe Tâm thần — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Ứng dụng AI trong Y tế và Sức khỏe Tâm thần]] · 4 nguồn · 🗓 2026-12-04

## Tổng hợp đầy đủ

Các mô hình AI chuyên biệt đang tiến sâu vào hỗ trợ chẩn đoán và điều trị y tế:

1. **Chẩn đoán Parkinson qua hình vẽ**: Sử dụng [[Radar — Ứng dụng AI trong Y tế và Sức khỏe Tâm thần|CLIP]] để phân tích ảnh vẽ sóng và đường xoắn ốc của bệnh nhân. Trong thiết lập Zero-shot, mô hình đạt độ chính xác 74% (với đường sóng). Khi chuyển sang Few-shot (10-shot), độ chính xác tăng lên 79% cho đường xoắn ốc, mở ra cơ hội chẩn đoán sớm ở các vùng thiếu tài liệu y tế.
2. **[[Radar — Ứng dụng AI trong Y tế và Sức khỏe Tâm thần|Qure-VL]] trong [[Radar — AI đọc ảnh CT, MRI, siêu âm — tổn thương nhỏ, ca cấp cứu, tái tạo ảnh|chẩn đoán hình ảnh]]**: Được xây dựng trên [[Radar — Xây dựng ngữ liệu tiền huấn luyện đa phương thức y sinh từ PubMed Central|Qwen3.5]]-2B, mô hình tích hợp đầu đọc ML-Decoder 132 nhãn. Trên tập dữ liệu 31.000 phim X-quang, mô hình đạt AUROC 0,887 trên 32 phát hiện bệnh lý, vượt qua cả 5 VLM mở và 4 mô hình thương mại đóng nhờ khả năng kiểm soát ngưỡng chẩn đoán chính xác.
3. **Mô phỏng trị liệu tâm thần [[Radar — Ứng dụng AI trong Y tế và Sức khỏe Tâm thần|PsyCogSim]]**: Hệ thống đa agent tạo ra bệnh nhân giả lập dựa trên Mô hình Đánh giá Nhận thức Hành vi (CBT). Thử nghiệm chứng minh việc bổ sung điều kiện nhận thức giúp tăng chất lượng hội thoại bệnh nhân trên 10/11 chiều đánh giá tâm lý so với mô hình không có điều kiện nhận thức.
4. **[[Radar — Ứng dụng AI trong Y tế và Sức khỏe Tâm thần|MARPA]] cho sức khỏe cá nhân**: Khung đa agent [[Radar — Ứng dụng AI trong Y tế và Sức khỏe Tâm thần|MARPA]] xử lý dữ liệu chuỗi thời gian từ thiết bị đeo ([[Radar — Chuỗi thời gian và luồng dữ liệu — mô hình nền, drift, autoscaling|nhịp tim]], bước chân) kết hợp với nhật ký ăn uống. Kết quả đánh giá bởi 20 chuyên gia chỉ ra rằng MARPA cải thiện chất lượng khuyến nghị vận động thể chất lên 34,7% so với các phương pháp chỉ dựa trên chỉ số tổng hợp hàng ngày.

---

## Nguồn (4)
- [[2026-12-04_radar_Zero-Shot_and_Few-Shot_Detecti|Zero-Shot and Few-Shot Detection of Parkinson's Disease from Hand-Drawn Wave and Spiral Patterns Using CLIP]] · [link](https://arxiv.org/abs/2612.05241) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_Qure-VL_Long-Tail_Automated_Ra|Qure-VL: Long-Tail Automated Radiology Report Generation]] · [link](https://arxiv.org/abs/2612.04873) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_PsyCogSim_Creating_and_Evaluat|PsyCogSim: Creating and Evaluating Psychiatry Interview Transcript Generation using Cognitive Model based Synthetic Patient Simulation]] · [link](https://arxiv.org/abs/2612.04775) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_MARPA_A_Multi-Agent_Large_Lang|MARPA: A Multi-Agent Large Language Model Framework Grounding Personalised Physical Activity Recommendations in Temporal Wearable Data]] · [link](https://arxiv.org/abs/2612.04820) · 📅 Fri, 04 Dec 2026 00:00:00 -0500