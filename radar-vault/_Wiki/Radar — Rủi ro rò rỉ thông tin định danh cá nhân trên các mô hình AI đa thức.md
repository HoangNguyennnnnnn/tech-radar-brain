---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-summary
aliases:
- P4Ms
- PII Leakage
- Privacy Audit
updated: '2026-12-17'
status: draft
source_count: 1
---

# Rủi ro rò rỉ thông tin định danh cá nhân trên các mô hình AI đa thức

> ⚠️ Vấn đề · 1 nguồn · 🗓 🆕 Mới 2026-12-15

## Vấn đề

- Các mô hình đa thức (LMM) rò rỉ thông tin định danh cá nhân (PII) gia tăng qua các giai đoạn huấn luyện đa tầng, đặc biệt ở giai đoạn thích ứng thị giác và âm thanh. · 🗓 2026-12-15
- Tính bất đối xứng trong rò rỉ dữ liệu chéo phương thức (cross-modal leakage) khiến các truy vấn thị giác dễ làm lộ thông tin âm thanh trong dữ liệu huấn luyện. · 🗓 2026-12-15
- Khả năng trích xuất PII bằng phương pháp tham lam (greedy extraction) đạt tới 42.0% khi mô hình vượt qua ngưỡng huấn luyện nhất định. · 🗓 2026-12-15

## Điểm chính

- Giới thiệu P4Ms - bộ dữ liệu benchmark kiểm thử quyền riêng tư gồm thông tin PII giả lập qua 5 giai đoạn huấn luyện và 3 phương thức dữ liệu trên 158 mô hình LMM.
- Phương thức thị giác và âm thanh đóng góp nhiều nhất vào tổng lượng dữ liệu cá nhân bị rò rỉ.
- Kỹ thuật làm sạch dữ liệu (scrubbing) giúp giảm rủi ro nhưng có thể làm tăng khả năng bị tấn công suy luận thành viên (membership inference) trên một số mô hình.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Rủi ro rò rỉ thông tin định danh cá nhân trên các mô hình AI đa thức (chi tiết)|Rủi ro rò rỉ thông tin định danh cá nhân trên các mô hình AI đa thức — chi tiết]]

## Nguồn (1)
- [[2026-12-15_radar_P4Ms_Privacy_Measurements_for_|P4Ms: Privacy Measurements for Multistage and Multimodal Models]] · [link](https://arxiv.org/abs/2612.17696) · 📅 Mon, 14 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Bảo mật và ẩn danh dữ liệu trong nhật ký hoạt động của Agent AI]]
- [[Radar — Vấn đề và Thách thức trong triển khai AI]]
- [[Radar — Nghiên cứu lý thuyết về quyền riêng tư dữ liệu, xử lý tài liệu và tổng hợp]]
- [[Radar — Riêng tư trong AI — unlearning, rò rỉ của agent, suy luận trên dữ liệu mã hoá]]
- [[Radar — Rủi ro rò rỉ dữ liệu trong Machine Unlearning]]