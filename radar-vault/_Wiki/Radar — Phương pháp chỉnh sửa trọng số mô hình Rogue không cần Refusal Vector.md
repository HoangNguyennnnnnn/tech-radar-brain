---
type: note
tags: [type/radar, domain/tech, radar-kind/thông-tin, radar-summary]
aliases: ["Rogue", "Open-weight LLMs", "Givens Rotation", "Model Editing", "Refusal Vector"]
updated: 2026-12-27
status: draft
source_count: 1
---

# Phương pháp chỉnh sửa trọng số mô hình Rogue không cần Refusal Vector

> 📄 Thông tin · 1 nguồn · 🗓 🆕 Mới 2026-12-27

## Điểm chính

- Phát hành công cụ Rogue giúp chỉnh sửa các LLM trọng số mở mà không cần dùng vector từ chối (refusal vector), không fine-tuning hay tính toán gradient.
- Xác định các neuron MLP ghi thông tin khi mô hình từ chối và xoay mỗi neuron 90° so với một neuron đối tác yên lặng.
- Sử dụng phép xoay Givens trên 2 cột của `down_proj`, bảo toàn nguyên vẹn mọi giá trị đơn lẻ (singular values) của ma trận.
- Đã phát hành gói PyPI (`roguelm`), hỗ trợ các bản kiểm chứng Qwen4 và Gemma 4.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Phương pháp chỉnh sửa trọng số mô hình Rogue không cần Refusal Vector (chi tiết)|Phương pháp chỉnh sửa trọng số mô hình Rogue không cần Refusal Vector — chi tiết]]

## Nguồn (1)
- [[2026-12-27_radar_Show_HN_Rogue_Edit_open-weight|Show HN: Rogue – Edit open-weight language models without using a refusal vector]] · [link](https://github.com/italianconcerto/roguelm) · 📅 Fri, 25 Dec 2026 17:48:18 +0000
