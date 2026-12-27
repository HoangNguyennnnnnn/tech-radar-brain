---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- Test-Time Training
- TTT
- Target Interaction
- Fast Parameters
- Parameter Hessian
- Non-linear Readout
updated: '2026-12-27'
status: draft
source_count: 1
---

# Cơ chế tương tác giữa các mục tiêu trong Test-Time Training (TTT)

> 🔬 Nghiên cứu · 1 nguồn · 🗓 🆕 Mới 2026-12-22

## Điểm chính

- Phân tích điều kiện để các cập nhật tham số nhanh (fast parameters) trong Test-Time Training (TTT) mang tính cộng gộp (additive) hoặc bị tương tác làm thay đổi.
- Khi đầu ra của mô hình nhanh mang tính phi tuyến (non-linear) theo tham số, các mục tiêu cập nhật trước đó sẽ làm thay đổi hướng cập nhật của các mục tiêu sau.
- Tác động dẫn dắt được xác định bởi phép co giữa ma trận Hessian tham số của đầu ra sau với dữ liệu ghi trước và độ gián đoạn truy vấn.
- Sự pha trộn mục tiêu diễn ra ngay cả khi từng bước cập nhật được tính toán độc lập với nhau.
- Xây dựng công thức đóng giải mã chính xác cho mô hình nhanh 2 nhân tố (two-factor fast model), cho thấy các tương tác xuất hiện ở mọi cấp độ đơn hàng.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Cơ chế tương tác giữa các mục tiêu trong Test-Time Training (TTT) (chi tiết)|Cơ chế tương tác giữa các mục tiêu trong Test-Time Training (TTT) — chi tiết]]

## Nguồn (1)
- [[2026-12-22_radar_When_Earlier_Updates_Change_La|When Earlier Updates Change Later Ones: Interactions Among Stored Targets in Test-Time Training]] · [link](https://arxiv.org/abs/2612.29462) · 📅 Mon, 21 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Khung ReSource tái chế dữ liệu phản hồi nhiễu để huấn luyện sau]]
- [[Radar — Thích ứng chuỗi thời gian FreTA trên miền tần số]]
- [[Radar — Khung TTS-Route điều hướng tính toán Test-Time Scaling thích ứng theo truy vấn]]