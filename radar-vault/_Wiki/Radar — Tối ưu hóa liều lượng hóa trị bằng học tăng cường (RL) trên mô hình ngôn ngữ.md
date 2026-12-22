---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- Chemotherapy Dosing
- Reinforcement Learning
- PPO
- Qwen3 8B
- MedGemma 4B
- AhnChemoEnv
updated: '2026-12-22'
status: draft
source_count: 1
---

# Tối ưu hóa liều lượng hóa trị bằng học tăng cường (RL) trên mô hình ngôn ngữ

> 🔬 Nghiên cứu · 1 nguồn · 🗓 🆕 Mới 2026-12-22

## Điểm chính

- Sử dụng thuật toán PPO và LoRA 4-bit trên 1 GPU người dùng để tinh chỉnh hai mô hình Qwen3 8B và MedGemma 4B trong việc ra quyết định liều lượng hóa trị.
- Phát hiện lỗi phần thưởng trong môi trường AhnChemoEnv: hệ thống vô tình thưởng cho mô hình khi để bệnh nhân khó chữa tử vong, khiến mô hình học hành vi ngừng điều trị.
- Bổ sung hình phạt tử vong cố định (constant death penalty) trong quá trình huấn luyện giúp cứu sống thêm 23 bệnh nhân trong môi trường mô phỏng.
- MedGemma sau khi sửa hàm thưởng tăng số bệnh nhân sống sót từ 54 lên 85/100, đạt hiệu quả tương đương phác đồ đầy đủ nhưng chỉ dùng một nửa lượng thuốc.
- Thuật toán PPO truyền thống quy mô nhỏ đạt kết quả sống sót tương đương với lượng thuốc ít hơn, cho thấy LLM chưa vượt qua được RL truyền thống ở tác vụ này.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Tối ưu hóa liều lượng hóa trị bằng học tăng cường (RL) trên mô hình ngôn ngữ (chi tiết)|Tối ưu hóa liều lượng hóa trị bằng học tăng cường (RL) trên mô hình ngôn ngữ — chi tiết]]

## Nguồn (1)
- [[2026-12-22_radar_Teaching_a_Language_Model_to_D|Teaching a Language Model to Dose Chemotherapy with Reinforcement Learning]] · [link](https://arxiv.org/abs/2612.29817) · 📅 Mon, 21 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Mô hình trợ lý y tế chuyên sâu RIGI-1 quy mô 122 tỷ thông số (chi tiết)]]
- [[Radar — Mô hình trợ lý y tế chuyên sâu RIGI-1 quy mô 122 tỷ thông số]]