---
source_count: 2
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-12-09
---

# Tối Ưu Hóa Tốc Độ và Hạ Tầng Suy Luận Mô Hình AI (Inference) — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Tối Ưu Hóa Tốc Độ và Hạ Tầng Suy Luận Mô Hình AI (Inference)]] · 2 nguồn · 🗓 2026-12-09

## Tổng hợp đầy đủ

Nhu cầu cắt giảm chi phí và nâng cao tốc độ phản hồi cho các đại lý AI đang thúc đẩy các giải pháp tối ưu hạ tầng suy luận. Startup Inco AI vừa gọi vốn 45 triệu USD do B Capital, E14 và Tectonic dẫn đầu. Dựa trên nghiên cứu mở DFlash từ Đại học California San Diego, Inco sử dụng các đại lý AI để dự đoán và xác minh song song các token (speculative decoding). Phương pháp này giúp nâng tốc độ xử lý video của một khách hàng robot từ vài trăm giờ mỗi tuần lên hơn 1.000 giờ mỗi ngày, phục vụ các doanh nghiệp xử lý khối lượng dữ liệu khổng lồ.

Ở mảng đồ họa và mô hình thế giới, Odyssey đã làm việc với đội ngũ kỹ sư AWS để tối ưu mô hình Odyssey-2 Max chạy trên thể hiện máy chủ Amazon EC2 P6-[[Radar — Tối ưu hoá hiệu năng phần cứng AI Blackwell|B200]] trang bị GPU NVIDIA Blackwell. Nhờ áp dụng [[Radar — Tối ưu hóa Mô hình AI, Quantization và Kernel GPU|CUDA]] Graphs và FlashAttention-4, tốc độ khung hình suy luận thời gian thực của mô hình được nâng từ 6,3 FPS (trên H100) lên 13,3 FPS (tăng 2,1 lần). Đội ngũ đang tiếp tục thử nghiệm nhân tính toán MXFP8 để đạt mục tiêu tối thiểu 16 FPS cho các ứng dụng tương tác thực tế.

---

## Nguồn (2)
- [[2026-12-09_radar_Inco_AI_raises_45M_to_optimize|Inco AI raises $45M to optimize AI inference with agents]] · [link](https://digestai.news/story/inco-ai-raises-45m-to-optimize-ai-inference-with-agents?utm_source=rss) · 📅 Tue, 08 Dec 2026 11:00:00 GMT
- [[2026-12-09_radar_Odyssey_improves_Odyssey2_Max_|Odyssey improves Odyssey‑2 Max inference on Amazon EC2 P6‑B200]] · [link](https://digestai.news/story/odyssey-improves-odyssey2-max-inference-on-amazon-ec2-p6b200?utm_source=rss) · 📅 Tue, 08 Dec 2026 21:36:23 GMT