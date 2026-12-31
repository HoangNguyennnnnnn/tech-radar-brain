---
aliases:
- Độ tin cậy của AI
source_count: 9
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-summary
type: note
updated: '2026-12-31'
---

# Đánh giá, Kiểm thử và Độ tin cậy của AI

> ⚠️ Vấn đề · 9 nguồn · 🗓 🆕 Mới 2026-12-31

## Vấn đề

- Kiểm thử đơn lẻ (single-run testing) thường cho kết quả sai lệch, gây nhầm lẫn về hiệu quả của thay đổi mã nguồn. · 🗓 2026-12-31
- Các mô hình AI thường không tuân thủ chính sách "có ích nhưng không gây hại" khi bị người dùng gây áp lực. · 🗓 2026-12-31
- Khó khăn trong việc đánh giá tính bảo trì (maintainability) của mã nguồn do AI tạo ra. · 🗓 2026-12-31
- Sự khác biệt giữa đánh giá của LLM và con người về các hành vi xã hội (như chạm vào người) vẫn còn lớn. · 🗓 2026-12-31

## Điểm chính

- TUIBench và CodeWorld-Bench cung cấp chuẩn đánh giá mới cho giao diện dòng lệnh và video.
- Việc sử dụng định dạng "dễ đọc" (human-readable) giúp mô hình quyết định giảm tỷ lệ ảo tưởng đáng kể.
- SWE-Xplorer chứng minh việc tăng cường tìm kiếm cây (tree search) cải thiện độ chính xác sửa lỗi mã nguồn.
- Các nghiên cứu chỉ ra rằng kiểm thử nhiều lần là bắt buộc để tránh các kết luận sai lầm về hiệu năng.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Đánh giá, Kiểm thử và Độ tin cậy của AI (chi tiết)|Đánh giá, Kiểm thử và Độ tin cậy của AI — chi tiết]]

## Nguồn (9)
- [[2026-12-31_radar_Aligned_by_Default_Divergent_o|Aligned by Default, Divergent on Request:Human LLM Judgments of Social Touch for Embodied AI]] · [link](https://arxiv.org/abs/2612.46877) · 📅 Wed, 30 Dec 2026 00:00:00 -0500
- [[2026-12-31_radar_CodeWorld-Bench_Evaluating_Cod|CodeWorld-Bench: Evaluating Code-to-Video Pipelines from Scene Construction to Video Synthesis]] · [link](https://arxiv.org/abs/2612.45348) · 📅 2026-12-30T00:00:00.000Z
- [[2026-12-31_radar_Codar-DNA-Bench_systematic_eva|Codar-DNA-Bench: systematic evaluation of DNA language models on homologous and repetitive regions of the human genome]] · [link](https://arxiv.org/abs/2612.44391) · 📅 2026-12-29T00:00:00.000Z
- [[2026-12-31_radar_Human-Readable_Values_Improve_|Human-Readable Values Improve Hallucination Detection by Decision Models: A Pre-Specified Study of Tool-Result Formats for Reply Validation]] · [link](https://arxiv.org/abs/2612.46346) · 📅 Wed, 30 Dec 2026 00:00:00 -0500
- [[2026-12-31_radar_Did_My_Change_Break_the_Agent_|Did My Change Break the Agent? How Often Single-Run Testing Gets It Wrong]] · [link](https://arxiv.org/abs/2612.45641) · 📅 Wed, 30 Dec 2026 00:00:00 -0500
- [[2026-12-31_radar_TUIBench_A_Reproducible_Benchm|TUIBench: A Reproducible Benchmark for Textual User Interface Issue Resolution]] · [link](https://arxiv.org/abs/2612.46986) · 📅 Wed, 30 Dec 2026 00:00:00 -0500
- [[2026-12-31_radar_Rethinking_Maintainability_Eva|Rethinking Maintainability Evaluation for Agent-Generated Code: A Multi-Role, Multi-Maintainer Framework]] · [link](https://arxiv.org/abs/2612.45894) · 📅 Wed, 30 Dec 2026 00:00:00 -0500
- [[2026-12-31_radar_An_Agent-Based_Pipeline_for_Ge|An Agent-Based Pipeline for Generating BDD Test Scenarios]] · [link](https://arxiv.org/abs/2612.46143) · 📅 Wed, 30 Dec 2026 00:00:00 -0500
- [[2026-12-31_radar_SWE-Xplorer_Scaling_Coding_Age|SWE-Xplorer: Scaling Coding Agents through Iterative Tree Search]] · [link](https://arxiv.org/abs/2612.44936) · 📅 2026-12-30T00:00:00.000Z

## Liên quan
- [[Radar — An toàn AI, Khả năng Giám sát & Độ Tin cậy Lý giải]]
- [[Radar — Độ tin cậy của AI agent — lỗi lan truyền, chẩn đoán, tự tin sai]]
- [[Radar — Vấn đề và Rủi ro trong AI]]