---
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-22
---

# Phương pháp KKT-DPO tự động điều chỉnh hệ số Beta trong căn chỉnh LLM — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Phương pháp KKT-DPO tự động điều chỉnh hệ số Beta trong căn chỉnh LLM]] · 1 nguồn · 🗓 2026-12-22

## Tổng hợp đầy đủ

Tối ưu hóa sở thích trực tiếp (DPO) là kỹ thuật quan trọng để căn chỉnh AI theo mong muốn của con người, nhưng việc dùng một hệ số phạt $\beta$ cố định cho tất cả câu hỏi là chưa tối ưu. [[Radar — Phương pháp KKT-DPO tự động điều chỉnh hệ số Beta trong căn chỉnh LLM|KKT-DPO]] đưa ra lời giải toán học chính xác dựa trên điều kiện KKT: những câu hỏi mà mô hình có nhiều câu trả lời với mức độ thưởng/phạt chênh lệch lớn (độ lệch chuẩn cao) thì cần một hệ số $\beta$ khác với những câu hỏi đơn giản. Bằng cách tự động điều chỉnh $\beta$ riêng cho từng prompt, KKT-DPO giúp mô hình tiếp thu sở thích con người hiệu quả hơn mà không làm biến dạng năng lực ban đầu.

---

## Nguồn (1)
- [[2026-12-22_radar_KKT-DPO_Direct_Preference_Opti|KKT-DPO: Direct Preference Optimization with Optimality-Derived Per-Prompt $\beta$]] · [link](https://arxiv.org/abs/2612.30260) · 📅 Mon, 21 Dec 2026 00:00:00 -0500