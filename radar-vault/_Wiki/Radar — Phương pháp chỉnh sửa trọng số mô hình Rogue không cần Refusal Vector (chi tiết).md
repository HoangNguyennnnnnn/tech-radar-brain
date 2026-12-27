---
type: note
tags: [type/radar, domain/tech, radar-kind/thông-tin, radar-detail]
updated: 2026-12-27
status: draft
source_count: 1
---

# Phương pháp chỉnh sửa trọng số mô hình Rogue không cần Refusal Vector — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Phương pháp chỉnh sửa trọng số mô hình Rogue không cần Refusal Vector]] · 1 nguồn · 🗓 2026-12-27

## Tổng hợp đầy đủ

Rogue đưa ra một tiếp cận hoàn toàn mới trong việc can thiệp hành vi từ chối của LLM trọng số mở. Thay vì can thiệp vào không gian biểu diễn (như thêm bớt refusal vector) hoặc tinh chỉnh lại trọng số gây mất mát tri thức, Rogue thực hiện phép quay Givens trực tiếp trên các ma trận trọng số `down_proj`. Kỹ thuật này triệt tiêu hành vi từ chối một cách chính xác về mặt toán học mà không làm thay đổi phổ giá trị đơn lẻ của ma trận.

---

## Nguồn (1)
- [[2026-12-27_radar_Show_HN_Rogue_Edit_open-weight|Show HN: Rogue – Edit open-weight language models without using a refusal vector]] · [link](https://github.com/italianconcerto/roguelm) · 📅 Fri, 25 Dec 2026 17:48:18 +0000
