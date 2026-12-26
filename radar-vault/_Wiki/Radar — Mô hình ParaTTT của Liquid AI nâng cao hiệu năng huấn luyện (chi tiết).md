---
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-12-20
---

# Mô hình ParaTTT của Liquid AI nâng cao hiệu năng huấn luyện — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Mô hình ParaTTT của Liquid AI nâng cao hiệu năng huấn luyện]] · 1 nguồn · 🗓 2026-12-20

## Tổng hợp đầy đủ

[[Radar — Mô hình ParaTTT của Liquid AI nâng cao hiệu năng huấn luyện|Liquid AI]] công bố [[Radar — Mô hình ParaTTT của Liquid AI nâng cao hiệu năng huấn luyện|ParaTTT]], một kiến trúc cải tiến nhằm tăng tốc độ xử lý cho các mô hình dạng Test-Time Training (TTT). Thử nghiệm trên hệ thống 8 GPU AMD MI325X cho thấy phiên bản [[Radar — Mô hình ParaTTT của Liquid AI nâng cao hiệu năng huấn luyện|ParaTTT]] 340M đạt tốc độ huấn luyện 56,900 token/giây, cao gấp 7.3 lần so với mô hình TTT-MLP trước đó (7,800 token/giây).

Về chất lượng, phiên bản ParaTTT 1.3B (huấn luyện trên 100 tỷ token) đạt 62.8% độ chính xác trên tập benchmark trích xuất dữ liệu web SWDE, vượt qua các mô hình dạng tuyến tính như Gated DeltaNet (59.0%) và Mamba-2 (56.7%), dù vẫn kém mô hình Transformer cùng kích thước (75.3%). Trong bài toán trích xuất tài liệu FDA, ParaTTT đạt 28.1%.

Nghiên cứu cũng ghi nhận hiện tượng gia tăng số vòng tinh chỉnh (refinement rounds) từ 2 lên 10 làm giảm độ chính xác SWDE từ 62.8% xuống 44.4%. Toàn bộ mã nguồn ParaTTT được phát hành theo giấy phép MIT, tích hợp kernel Triton trên nền PyTorch 2.11.0 và AMD ROCm 7.1.

---

## Nguồn (1)
- [[2026-12-20_radar_Liquid_AI_reports_ParaTTT_achi|Liquid AI reports ParaTTT achieves 7.3× training throughput over TTT-MLP]] · [link](https://digestai.news/story/liquid-ai-reports-parattt-achieves-7-3-training-throughput-over-ttt-ml?utm_source=rss) · 📅 Sat, 19 Dec 2026 09:50:05 GMT