---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-12-27
status: draft
source_count: 1
---

# Tối ưu hóa Test-Time Scaling cho LLM trên chip Apple Silicon — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Tối ưu hóa Test-Time Scaling cho LLM trên chip Apple Silicon]] · 1 nguồn · 🗓 2026-12-27

## Tổng hợp đầy đủ

Các luật tỷ lệ (scaling laws) như Kinetics thường được xây dựng cho các trung tâm dữ liệu phục vụ batch lớn, nơi chi phí đọc trọng số được chia sẻ giữa nhiều yêu cầu. Khi chạy cục bộ trên máy tính cá nhân (như laptop Apple Silicon), chi phí đọc trọng số chiếm ưu thế khiến các quy luật này không còn đúng.

Thử nghiệm trên 11 cấu hình Qwen3 và DeepSeek-R1-Distill (0.6B–14B) cho bài toán MATH-500 và GPQA-Diamond chứng minh rằng khi bị khống chế thời gian thực tế, người dùng nên ưu tiên chuyển sang mô hình lớn hơn hoặc kéo dài chuỗi suy luận thay vì lấy nhiều mẫu song song để bỏ phiếu đa số. Công cụ thăm dò phần cứng 2 phút được giới thiệu giúp lập kế hoạch phân bổ tài nguyên chính xác vượt trội so với mô hình mái nhà băng thông (bandwidth roofline) truyền thống.

---

## Nguồn (1)
- [[2026-12-27_radar_Probe_Predict_Plan_Hardware-Aw|Probe, Predict, Plan: Hardware-Aware Test-Time Scaling on Personal Devices]] · [link](https://arxiv.org/abs/2612.40754) · 📅 Sat, 26 Dec 2026 00:00:00 -0500
