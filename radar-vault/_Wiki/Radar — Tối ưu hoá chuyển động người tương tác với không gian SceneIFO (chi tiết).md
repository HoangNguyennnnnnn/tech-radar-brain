---
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-21
---

# Tối ưu hoá chuyển động người tương tác với không gian SceneIFO — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Tối ưu hoá chuyển động người tương tác với không gian SceneIFO]] · 1 nguồn · 🗓 2026-12-21

## Tổng hợp đầy đủ

Sinh chuyển động người tương tác với cảnh trí (HSI) thường bị lỗi va chạm vật thể, trượt khỏi bề mặt tiếp xúc hoặc tích tụ sai số trong chuỗi thời gian dài. [[Radar — Tối ưu hoá chuyển động người tương tác với không gian SceneIFO|SceneIFO]] giải quyết bằng cách kết hợp mô hình tiền tố chuyển động tự hồi quy với khuếch tán điều kiện (conditional diffusion). Thuật toán IFO thu thập phản hồi từ các thử nghiệm quỹ đạo do chính mô hình sinh ra để điều chỉnh quá trình khử nhiễu trong giai đoạn huấn luyện, đảm bảo chuyển động sinh ra ở bước suy luận vừa giữ được tính chân thực vừa khớp chính xác với hình học không gian xung quanh.

---

## Nguồn (1)
- [[2026-12-17_radar_Beyond_Plausible_Motion_Intera|Beyond Plausible Motion: Interaction-Feedback Optimization for Scene-Aware Human Motion Generation]] · [link](https://arxiv.org/abs/2612.23561) · 📅 Wed, 16 Dec 2026 00:00:00 -0500