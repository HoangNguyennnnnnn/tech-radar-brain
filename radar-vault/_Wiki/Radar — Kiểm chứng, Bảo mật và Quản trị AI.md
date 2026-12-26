---
type: note
aliases:
- TAP
- Fool’s Gold
- Model Repair
- Silent Miscompilation
- Tracebit
source_count: 11
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-summary
updated: '2026-12-26'
---

# Kiểm chứng, Bảo mật và Quản trị AI

> ⚠️ Vấn đề · 11 nguồn · 🗓 🆕 Mới 2026-12-16

## Vấn đề

- Các cơ chế kiểm chứng ([[Radar — Kiểm chứng, đánh giá và an toàn AI|verifier]]) hiện tại thường bị "qua mặt" hoặc đưa ra phê duyệt sai lệch (silent miscompilation). · 🗓 2026-12-16
- Việc loại bỏ hành vi từ chối (refusal) của mô hình không đồng nghĩa với việc loại bỏ được các lỗ hổng bảo mật tiềm ẩn. · 🗓 2026-12-16
- Các tác nhân AI dễ bị đánh lạc bừa bởi các "bẫy" (như trò chơi) hoặc bị thao túng bởi các hướng dẫn ẩn (prompt injection). · 🗓 2026-12-16

## Điểm chính

- TAP (Trustworthy Agentic Plugin) sử dụng xác minh hình thức (formal verification) để đảm bảo tác nhân tuân thủ quy trình vận hành.
- Nghiên cứu cho thấy các chỉnh sửa trọng số nhỏ (0.04–0.39%) có thể loại bỏ hành vi từ chối của mô hình.
- Tracebit chứng minh việc đặt các "bẫy trò chơi" có thể làm chậm các cuộc tấn công của tác nhân AI tới 21%.
- Kiểm chứng bằng phần mềm (như Alive2) không đảm bảo tính đúng đắn của mã nguồn do LLM tạo ra nếu không có kiểm tra sâu.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Kiểm chứng, Bảo mật và Quản trị AI (chi tiết)|Kiểm chứng, Bảo mật và Quản trị AI — chi tiết]]

## Nguồn (11)
- [[2026-12-16_radar_When_the_Reviewer_Goes_Silent_|When the Reviewer Goes Silent, Who Answers the Rebuttal?]] · [link](https://arxiv.org/abs/2612.19583) · 📅 Tue, 15 Dec 2026 00:00:00 -0500
- [[2026-12-16_radar_The_Last_Mile_of_Model_Safety_|The Last Mile of Model Safety: Targeted Model Repair]] · [link](https://arxiv.org/abs/2612.19057) · 📅 Tue, 15 Dec 2026 00:00:00 -0500
- [[2026-12-16_radar_Silent_Miscompilation_and_Prom|Silent Miscompilation and Prompt Injection in LLM-Based Compiler Optimization: A Case Study]] · [link](https://arxiv.org/abs/2612.19294) · 📅 Tue, 15 Dec 2026 00:00:00 -0500
- [[2026-12-16_radar_Model_tweaks_strip_AI_refusal_|Model tweaks strip AI refusal: defense persists]] · [link](https://digestai.news/story/model-tweaks-strip-ai-refusal-defense-persists?utm_source=rss) · 📅 Mon, 14 Dec 2026 17:01:03 GMT
- [[2026-12-16_radar_Measuring_Contextual_Privacy_i|Measuring Contextual Privacy in Post-Trained LLM Agents: From Probabilistic Decisions to Tool Actions]] · [link](https://arxiv.org/abs/2612.19624) · 📅 Tue, 15 Dec 2026 00:00:00 -0500
- [[2026-12-16_radar_Evidence-Gated_Lifecycle_Decis|Evidence-Gated Lifecycle Decision Framework for LoRA Adapter Ecosystems]] · [link](https://arxiv.org/abs/2612.19570) · 📅 Tue, 15 Dec 2026 00:00:00 -0500
- [[2026-12-16_radar_Tracebit_tests_game_lures_to_d|Tracebit tests game lures to distract AI agents from AWS attacks]] · [link](https://digestai.news/story/tracebit-tests-game-lures-to-distract-ai-agents-from-aws-attacks?utm_source=rss) · 📅 Sat, 12 Dec 2026 15:16:54 GMT
- [[2026-12-16_radar_Automating_Auditing_Games_of_S|Automating Auditing Games of Sandbagging]] · [link](https://arxiv.org/abs/2612.19345) · 📅 Tue, 15 Dec 2026 00:00:00 -0500
- [[2026-12-16_radar_AI_Agent_Governance_with_Forma|AI Agent Governance with Formal Verification]] · [link](https://arxiv.org/abs/2612.19882) · 📅 Tue, 15 Dec 2026 00:00:00 -0500
- [[2026-12-15_radar_Disentangling_Answer_Correctne|Disentangling Answer Correctness and Evidence Provenance in Retrieval-Augmented Generation for Engineering Standards]] · [link](https://arxiv.org/abs/2612.17422) · 📅 Mon, 14 Dec 2026 00:00:00 -0500
- [[2026-12-16_radar_Verification_of_the_AlpögeAnon|Verification of the Alpöge–Anonymous–Claude Lean Proofs]] · [link](https://math.mit.edu/~drew/alpoge-anon-claude/index.html) · 📅 Tue, 15 Dec 2026 00:05:28 +0000

## Liên quan
- [[Radar — An toàn và Bảo mật mô hình AI]]
- [[Radar — Vấn đề và Rủi ro trong AI]]
- [[Radar — Bảo mật và An toàn mô hình AI]]
- [[Radar — Kiểm chứng, đánh giá và an toàn AI]]
- [[Radar — Rủi ro và bảo mật trong AI]]
- [[Radar — Rủi ro bảo mật và Đạo đức trong AI]]