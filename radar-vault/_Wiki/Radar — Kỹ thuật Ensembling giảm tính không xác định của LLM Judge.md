---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-summary
aliases:
- LLM-based Judge
- Ensembling
- Non-Determinism
- Strict Agreement
- ScienceQA
- Software Artifacts
updated: '2026-12-27'
status: draft
source_count: 1
---

# Kỹ thuật Ensembling giảm tính không xác định của LLM Judge

> 📄 Thông tin · 1 nguồn · 🗓 🆕 Mới 2026-12-27

## Điểm chính

- Thử nghiệm 17 LLM từ OpenAI, Meta, DeepSeek, MistralAI trên 2,071 câu hỏi ScienceQA để giảm tính bất định khi dùng LLM làm giám khảo đánh giá.
- Phương pháp gộp kết quả bằng đồng thuận tuyệt đối (strict agreement) mang lại hiệu quả cao nhất so với lấy trung bình và bỏ phiếu đa số.
- Đơn giám khảo áp dụng strict agreement tăng điểm F1 trung bình thêm +0.12; ensemble 3 giám khảo cùng họ mô hình tăng trung vị F1 từ 0.57 lên 0.80.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Kỹ thuật Ensembling giảm tính không xác định của LLM Judge (chi tiết)|Kỹ thuật Ensembling giảm tính không xác định của LLM Judge — chi tiết]]

## Nguồn (1)
- [[2026-12-23_radar_Mitigating_Non-Determinism_in_|Mitigating Non-Determinism in LLM-Based Judges through Ensembling]] · [link](https://arxiv.org/abs/2612.31630) · 📅 Tue, 22 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Dự đoán kết quả xét xử phúc thẩm từ lời nói và giọng điệu thẩm phán]]
- [[Radar — Phương pháp đánh giá AI — LLM-as-judge, mô phỏng người dùng, đánh giá thưa]]