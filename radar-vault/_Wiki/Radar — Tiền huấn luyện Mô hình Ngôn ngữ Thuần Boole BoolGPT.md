---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-summary]
aliases: ["BoolGPT", "Boolean Language Models", "Discrete Logic", "LUT-4", "Floating-point Free", "Hardware Efficiency"]
updated: 2026-12-18
status: draft
source_count: 1
---

# Tiền huấn luyện Mô hình Ngôn ngữ Thuần Boole BoolGPT

> 🔬 Nghiên cứu · 1 nguồn · 🗓 🆕 Mới 2026-12-18

## Điểm chính

- BoolGPT là mô hình ngôn ngữ tự đếm thay thế toàn bộ các tầng tuyến tính mật độ bằng các cổng logic Boole 4 đầu vào (LUT-4).
- Suy luận chạy hoàn toàn bằng các phép toán số nguyên và bitwise không cần phép nhân dấu chấm động (multiplier-free).
- Quy trình huấn luyện tự lan truyền độ dốc xấp xỉ và tích lũy bằng chứng theo đoạn token để nối lại dây cổng (rewiring) trực tiếp tại chỗ.
- Giảm 72.5% bộ nhớ GPU đỉnh khi huấn luyện (xuống 4.18 GiB ở mô hình 155M cổng) và vượt qua các thuật toán SGD/Adam chuẩn ở giai đoạn đầu.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Tiền huấn luyện Mô hình Ngôn ngữ Thuần Boole BoolGPT (chi tiết)|Tiền huấn luyện Mô hình Ngôn ngữ Thuần Boole BoolGPT — chi tiết]]

## Nguồn (1)
- [[2026-12-18_radar_Towards_Pretraining_and_Scalin|Towards Pretraining and Scaling Pure Boolean Language Models]] · [link](https://arxiv.org/abs/2612.25444) · 📅 Thu, 17 Dec 2026 00:00:00 -0500
