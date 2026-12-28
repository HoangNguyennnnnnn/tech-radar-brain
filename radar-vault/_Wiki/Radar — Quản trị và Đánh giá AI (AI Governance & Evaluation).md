---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-summary
aliases:
- Semantic Content Difficulty
- SKV-01
- audit-xls
- Epoch AI
- Terminal-Bench
- SWE-bench
updated: '2026-12-28'
status: draft
source_count: 8
---

# Quản trị và Đánh giá AI (AI Governance & Evaluation)

> ⚠️ Vấn đề · 8 nguồn · 🗓 🆕 Mới 2026-12-19

## Vấn đề

- Các bộ benchmark công khai thường chứa lỗi (grader errors), nhiệm vụ bất khả thi hoặc quy tắc không rõ ràng, dẫn đến kết quả sai lệch. · 🗓 2026-12-19
- Sự thiếu hụt trong việc kiểm soát các quyết định của AI: con người thường bỏ lỡ gần 50% các quyết định quan trọng do tác nhân AI thực hiện. · 🗓 2026-12-19
- Hiện tượng "bão hòa" benchmark và sự thiếu nhất quán trong đánh giá khiến các doanh nghiệp khó đưa ra quyết định đầu tư chính xác. · 🗓 2026-12-19

## Điểm chính

- Nghiên cứu từ Epoch AI chỉ ra hơn 20 benchmark phổ biến có lỗi nghiêm trọng, gây ra các ưu đãi sai lệch (perverse incentives).
- Anthropic công bố SKV-01, phương pháp đánh giá có kiểm soát, phát hiện các lỗi tiềm ẩn trong kỹ năng kiểm toán bảng tính (audit-xls).
- Các chuyên gia khuyến nghị doanh nghiệp nên xây dựng bộ đánh giá tùy chỉnh (custom evals) thay vì phụ thuộc vào điểm số benchmark công khai.
- Định nghĩa "Enterprise Agent" nhấn mạnh vào sự tách biệt giữa năng lực (capability), thẩm quyền (authority) và sự ủy quyền (delegation).

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Quản trị và Đánh giá AI (AI Governance & Evaluation) (chi tiết)|Quản trị và Đánh giá AI (AI Governance & Evaluation) — chi tiết]]

## Nguồn (8)
- [[2026-12-19_radar_Semantic_Content_Difficulty_En|Semantic Content Difficulty: Ensemble Disagreement in Ontology-Based Text Categorization]] · [link](https://arxiv.org/abs/2612.28075) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_OpenAI_finds_researchers_miss_|OpenAI finds researchers miss 49% of agent-driven research decisions]] · [link](https://digestai.news/story/openai-finds-researchers-miss-49-of-agent-driven-research-decisions?utm_source=rss) · 📅 Fri, 18 Dec 2026 11:30:00 GMT
- [[2026-12-19_radar_Governing_AI-built_audit-xls_S|Governing AI-built audit-xls: SKV-01 reveals skill defects]] · [link](https://digestai.news/story/governing-ai-built-audit-xls-skv-01-reveals-skill-defects?utm_source=rss) · 📅 Fri, 18 Dec 2026 05:00:00 GMT
- [[2026-12-18_radar_Towards_Data_Science_outlines_|Towards Data Science outlines 5 practices for building AI-native analytics teams]] · [link](https://digestai.news/story/towards-data-science-outlines-5-practices-for-building-ai-native-analy?utm_source=rss) · 📅 Wed, 16 Dec 2026 14:00:00 GMT
- [[2026-12-19_radar_Governing_an_AI-Built_Evaluati|Governing an AI-Built Evaluation: A Controlled Study of the audit-xls Agent Skill]] · [link](https://arxiv.org/abs/2612.27668) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_From_Assistants_to_Coworkers_A|From Assistants to Coworkers: AI Agents in the Enterprise]] · [link](https://arxiv.org/abs/2612.27320) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_Researchers_flag_flaws_in_popu|Researchers flag flaws in popular AI benchmarks, urging scrutiny of scores]] · [link](https://digestai.news/story/researchers-flag-flaws-in-popular-ai-benchmarks-urging-scrutiny-of-sco?utm_source=rss) · 📅 Fri, 18 Dec 2026 08:44:07 GMT
- [[2026-12-19_radar_Lies_Damned_Lies_and_AI_Benchm|Lies, Damned Lies, and AI Benchmarks]] · [link](https://hamel.dev/blog/posts/benchmarks/) · 📅 Fri, 18 Dec 2026 08:44:07 +0000

## Liên quan
- [[Radar — Đánh giá, Kiểm soát và An toàn AI]]
- [[Radar — Kiểm toán tự động và giám sát an toàn hệ thống AI]]
- [[Radar — Thước đo đánh giá, căn chỉnh giá trị và benchmark đa ngôn ngữ]]
- [[Radar — Vấn đề và Thách thức trong triển khai AI]]
- [[Radar — 3. Đánh giá, Kiểm định & Rủi ro AI]]