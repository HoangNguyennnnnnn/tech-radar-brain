---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-12-27
status: draft
source_count: 1
---

# Tối ưu hóa Post-Training tham số đầy đủ chọn lọc và sửa lỗi ZeRO-2 — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Tối ưu hóa Post-Training tham số đầy đủ chọn lọc và sửa lỗi ZeRO-2]] · 1 nguồn · 🗓 2026-12-27

## Tổng hợp đầy đủ

Nghiên cứu mổ xẻ cơ chế đóng băng các khối Transformer trong quá trình post-training tham số đầy đủ (selective full-parameter post-training). Thông qua khung kiểm thử FREELUNCH kết hợp DeepSpeed ZeRO-2 và vLLM, tác giả đã vạch ra các quy luật chi phí tiền tố (prefix cost laws), đồng thời sửa lỗi nghiêm trọng trong trình tối ưu AdamW giúp việc đóng băng trọng số vừa tiết kiệm bộ nhớ vừa đảm bảo tính toàn vẹn của mô hình.

---

## Nguồn (1)
- [[2026-12-27_radar_Deconstructing_Selective_Full-|Deconstructing Selective Full-Parameter LLM Post-Training:ZeRO-2 State Integrity, Prefix Cost Laws, and When Static Masks Suffice]] · [link](https://arxiv.org/abs/2612.40610) · 📅 Sat, 26 Dec 2026 00:00:00 -0500
