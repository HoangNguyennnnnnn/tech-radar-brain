---
type: note
aliases:
- SeRC
- Value Entanglement
- SLMJury
- ShellOrScreen
- Patent Lottery
source_count: 13
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-summary
updated: '2026-12-19'
---

# 3. Đánh giá, Kiểm định & Rủi ro AI

> ⚠️ Vấn đề · 13 nguồn · 🗓 🆕 Mới 2026-12-04

## Vấn đề

- **[[Radar — Quản trị và an toàn AI|Rủi ro]] "Overthinking" & "Looping":** Mô hình suy luận quá mức gây lãng phí tài nguyên và sai lệch kết quả. · 🗓 2026-12-04
- **Sự không nhất quán:** Các mô hình thường đưa ra câu trả lời khác nhau dựa trên cách đặt câu hỏi (framing) hoặc vai trò (role) được gán. · 🗓 2026-12-04
- **Đánh giá sai lệch:** Các benchmark hiện tại dễ bị "đánh lừa" bởi các mô hình đưa ra kết quả đúng nhờ may mắn hoặc do lỗi của trình đánh giá (evaluator). · 🗓 2026-12-04
- **Khó khăn trong việc "[[Radar — Chưng cất tri thức, học liên tục và dữ liệu pretraining|quên]]" ([[Radar — Riêng tư trong AI — unlearning, rò rỉ của agent, suy luận trên dữ liệu mã hoá|unlearning]]):** Việc xóa bỏ thông tin nhạy cảm khỏi mô hình vẫn chưa triệt để. · 🗓 2026-12-04

## Điểm chính

- Các mô hình nhỏ (SLM) có khả năng làm giám khảo (judge) hiệu quả tương đương mô hình lớn với chi phí thấp hơn nhiều.
- Cần các benchmark mới (như ShellOrScreen) để đánh giá khả năng xử lý tình huống thực tế của AI thay vì chỉ dựa vào prompt đơn lẻ.

## Nguồn (13)
- [[2026-12-04_radar_Whose_Risk_Is_It_Session-Level|Whose Risk Is It? Session-Level Risk Control for Selective Answering When Users Rephrase After a Refusal]] · [link](https://arxiv.org/abs/2612.03821) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_Whos_Asking_A_Role-Conditioned|Who's Asking? A Role-Conditioned Benchmark for Operational Reasoning in Enterprise Agents]] · [link](https://arxiv.org/abs/2612.03696) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_Where_Knowledge_Collides_A_Mec|Where Knowledge Collides: A Mechanistic Study of Intra-Memory Knowledge Conflict in Language Models]] · [link](https://arxiv.org/abs/2601.09445) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_When_Diagnostics_Mislead_in_Ve|When Diagnostics Mislead in Verified Code Repair]] · [link](https://arxiv.org/abs/2612.02545) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_What_Survives_Preregistered_Te|What Survives Preregistered Testing in Multi-Agent Handoffs?]] · [link](https://arxiv.org/abs/2612.04274) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_What_Single-Prompt_Accuracy_Mi|What Single-Prompt Accuracy Misses: A Multi-Variant Reliability Audit of Language Models]] · [link](https://arxiv.org/abs/2605.02038) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_Value_Entanglement_Conflation_|Value Entanglement: Conflation Between Different Kinds of Good In (Some) Large Language Models]] · [link](https://arxiv.org/abs/2602.19101) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_The_Placebo_Improvement_Stress|The Placebo Improvement: Stress-Testing False Claims by Autonomous Research Agents]] · [link](https://arxiv.org/abs/2612.02507) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_The_Patent_Lottery_Generating_|The Patent Lottery: Generating a Structured Judgment Space from Single-Sample Examination]] · [link](https://arxiv.org/abs/2611.40504) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_Suppressed_or_Absent_A_Statist|Suppressed or Absent? A Statistical Test for Language Model Unlearning]] · [link](https://arxiv.org/abs/2611.40372) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_Shell_or_Screen_Benchmarking_P|Shell or Screen? Benchmarking Personal Assistant Agents on a Computer in Use]] · [link](https://arxiv.org/abs/2612.04217) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_Same_Intent_Different_Actions_|Same Intent, Different Actions: Request Framing as a Safety Variable in LLM Agents]] · [link](https://arxiv.org/abs/2611.40686) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_SLMJury_Can_Small_Language_Mod|SLMJury: Can Small Language Models Judge as Well as Large Ones?]] · [link](https://arxiv.org/abs/2606.07810) · 📅 Thu, 03 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Quản trị và Đánh giá AI (AI Governance & Evaluation)]]
- [[Radar — Anthropic hoãn huấn luyện mô hình mới và nâng mức rủi ro tự động hóa R&D AI]]
- [[Radar — Rủi ro bảo mật và Đạo đức trong AI]]
- [[Radar — Thảo luận, Triết lý & Góc nhìn về Trí tuệ Nhân tạo]]
- [[Radar — Hạn chế và sai số tồn tại trong đánh giá và thực thi của LLM]]
- [[Radar — An toàn AI, Khả năng Giám sát & Độ Tin cậy Lý giải]]