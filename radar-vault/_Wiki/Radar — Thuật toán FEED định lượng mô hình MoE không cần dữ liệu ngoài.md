---
type: note
tags: [type/radar, domain/tech, radar-kind/thông-tin, radar-summary]
aliases: ["FEED", "MoE Quantization", "Post-Training Quantization", "Router Weights", "Expert Starvation", "GPTQ"]
updated: 2026-12-22
status: draft
source_count: 1
---

# Thuật toán FEED định lượng mô hình MoE không cần dữ liệu ngoài

> 📄 Thông tin · 1 nguồn · 🗓 🆕 Mới 2026-12-22

## Điểm chính

- FEED giải quyết 2 rào cản khi định lượng (quantization) mô hình MoE: hiện tượng thiếu dữ liệu hiệu chỉnh ở chuyên gia (expert starvation) và thiên lệch tập dữ liệu (corpus-biased calibration).
- Tạo ra các token hiệu chỉnh tổng hợp trực tiếp từ trọng số của bộ điều hướng (Router weights) mà không cần bộ dữ liệu bên ngoài.
- Phép trừ vectơ trọng số $w_i - w_j$ giữa các chuyên gia cung cấp hướng dữ liệu không phụ thuộc phân phối, định hình ranh giới quyết định.
- Áp dụng hiệu chỉnh RMSNorm để đưa các token tổng hợp về cùng quy mô với các trạng thái ẩn thực tế.
- Đạt hiệu suất vượt trội so với GPTQ và MoEQuant dưới mức định lượng W3 trên các dòng mô hình Mixtral, GPT-OSS, Qwen2 và Qwen3.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Thuật toán FEED định lượng mô hình MoE không cần dữ liệu ngoài (chi tiết)|Thuật toán FEED định lượng mô hình MoE không cần dữ liệu ngoài — chi tiết]]

## Nguồn (1)
- [[2026-12-22_radar_No_Expert_Left_Behind_Calibrat|No Expert Left Behind: Calibrating MoE Quantization from the Router Itself]] · [link](https://arxiv.org/abs/2612.29854) · 📅 Mon, 21 Dec 2026 00:00:00 -0500
