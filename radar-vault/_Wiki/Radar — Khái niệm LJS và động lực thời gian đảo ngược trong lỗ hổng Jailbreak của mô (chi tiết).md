---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-12-29
status: draft
source_count: 1
---

# Khái niệm LJS và động lực thời gian đảo ngược trong lỗ hổng Jailbreak của mô — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Khái niệm LJS và động lực thời gian đảo ngược trong lỗ hổng Jailbreak của mô]] · 1 nguồn · 🗓 2026-12-29

## Tổng hợp đầy đủ

Các mô hình sinh ảnh từ văn bản (Text-to-Image - T2I) liên tục bị qua mặt bởi các cuộc tấn công jailbreak dù đã được cài đặt các bộ lọc an toàn phức tạp. Bài báo (arXiv:2612.18001v1) tiếp cận vấn đề này từ bản chất toán học: khám phá cách các nhiếu loạn trong điều kiện văn bản (text-conditioning perturbations) lan truyền qua quá trình động lực học thời gian đảo ngược trong không gian ẩn.

Tác giả giới thiệu chỉ số LJS (Local Jailbreak Sensitivity) giúp định lượng độ nhạy rủi ro an toàn của mô hình đối với các thay đổi nhỏ trong gợi ý đầu vào. Bằng cách thiết lập các ranh giới toán học cho LJS, nghiên cứu chỉ ra rằng độ nhạy jailbreak là một đặc tính nội tại liên quan đến cơ chế khuếch tán và sự dịch chuyển không gian ẩn. Kết quả thực nghiệm xác nhận những biến đổi nhỏ ở câu lệnh đầu vào có thể bị khuyết đại qua các bước khuếch tán ngược, khiến mô hình sinh ra hình ảnh độc hại bất chấp lớp bảo vệ bên ngoài.

---

## Nguồn (1)
- [[2026-12-15_radar_Back_to_Reverse-Time_Dynamics_|Back to Reverse-Time Dynamics: Quantifying Intrinsic Text-Conditioned Jailbreak Sensitivity in Text-to-Image Generative Models]] · [link](https://arxiv.org/abs/2612.18001) · 📅 Mon, 14 Dec 2026 00:00:00 -0500
