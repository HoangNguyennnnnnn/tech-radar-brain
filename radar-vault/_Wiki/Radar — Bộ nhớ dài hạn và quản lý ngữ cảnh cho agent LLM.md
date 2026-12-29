---
type: note
aliases:
- bộ nhớ agent
- context management
- MGMem
- ARISE
- test-time learning
- Schema-Mem
- RACE
- context engineering
source_count: 15
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
updated: '2026-12-29'
---

# Bộ nhớ dài hạn và quản lý ngữ cảnh cho agent LLM

> 🔬 Nghiên cứu · 15 nguồn · 🗓 🔄 Cập nhật 2026-12-04

## Điểm chính

- Bộ nhớ có thể tự gây hại: kết luận cũ còn hiệu lực sau khi nguồn đã được sửa [[2026-12-01_radar_When_Does_a_Memory_Descendant_|nguồn]]; cập nhật lặp lại làm tụt hiệu năng mà 14 thống kê của kho nhớ không cảnh báo trước [[2026-11-27_radar_Semantic_Density_Does_Not_Pred|nguồn]].
- Hai hướng thiết kế: giữ nguyên không mất mát rồi tìm bằng grep [[2026-11-21_radar_Forget_Freely_Grep_Later_Lossl|nguồn]], tất định giữ nguồn gốc (MGMem) [[2026-11-27_radar_MGMem_An_Efficient_Determinist|nguồn]] — đối lại với tự tiến hoá, nội hoá kinh nghiệm (ARISE [[2026-11-21_radar_ARISE_Practical_Self-Evolving_|nguồn]], TIMA [[2026-12-01_radar_TIMA_Test-Time_Internalization|nguồn]]).
- Ngữ cảnh như một trục scaling: nhiều thất bại do ngữ cảnh lệch trạng thái nhiệm vụ [[2026-11-28_radar_Context_Scaling_A_New_Frontier|nguồn]]; cho mô hình tự quyết nén gì qua context API [[2026-11-28_radar_Letting_Models_Manage_Their_Ow|nguồn]].
- Học từ kinh nghiệm: bộ nhớ thủ tục meta-learning [[2026-11-28_radar_MetaDecomp_Adaptive_Task_Decom|nguồn]], bộ nhớ hai cực thành công/thất bại [[2026-11-27_radar_Failure_Broadens_Success_Sharp|nguồn]], đo test-time learning thực sự đổi gì [[2026-12-01_radar_FINDER_Studying_and_Repairing_|nguồn]].
- Đánh giá: nhiễu giữa nhiều mục tiêu (MINTEval) [[2026-11-21_radar_MINTEval_Evaluating_Memory_und|nguồn]]; ký ức lưu trong tham số bền và phai ra sao [[2026-11-21_radar_Some_Memories_Must_Fade_Persis|nguồn]].
- Bộ nhớ có cấu trúc, [[Radar — Agent tự cải thiện — tiến hoá harness và thiết kế agent tự động|tự tiến hoá]] cho agent hội thoại dài hạn (Schema-Mem) [[2026-12-03_radar_Schema-Mem_Structured_and_Evol|nguồn]]; agent [[Radar — Agent tự cải thiện — tiến hoá harness và thiết kế agent tự động|tự tiến hoá]] bộ luật trong ngữ cảnh từ các lần chạy trước (RACE) [[2026-12-03_radar_RACE_Rule-evolving_Agentic_Con|nguồn]].

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Bộ nhớ dài hạn và quản lý ngữ cảnh cho agent LLM (chi tiết)|Bộ nhớ dài hạn và quản lý ngữ cảnh cho agent LLM — chi tiết]]

## Nguồn (15)
- [[2026-12-03_radar_Schema-Mem_Structured_and_Evol|Schema-Mem: Structured and Evolving Memory for Long-term Conversational Knowledge]] · [link](https://arxiv.org/abs/2612.03541) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_RACE_Rule-evolving_Agentic_Con|RACE: Rule-evolving Agentic Context Engineering]] · [link](https://arxiv.org/abs/2612.03366) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-01_radar_When_Does_a_Memory_Descendant_|When Does a Memory Descendant Need Repair? Structural Lineage vs. Stale State in Persistent Agent Memory]] · [link](https://arxiv.org/abs/2611.35443) · 📅 Tue, 01 Dec 2026 00:00:00 -0500
- [[2026-12-01_radar_TIMA_Test-Time_Internalization|TIMA: Test-Time Internalization for Agentic Memory]] · [link](https://arxiv.org/abs/2611.35707) · 📅 Tue, 01 Dec 2026 00:00:00 -0500
- [[2026-12-01_radar_FINDER_Studying_and_Repairing_|FINDER: Studying and Repairing What Test-Time Learning Changes in Deep-Research Agents]] · [link](https://arxiv.org/abs/2611.35455) · 📅 Tue, 01 Dec 2026 00:00:00 -0500
- [[2026-11-28_radar_MetaDecomp_Adaptive_Task_Decom|MetaDecomp: Adaptive Task Decomposition via Meta-Learned Procedural Memory]] · [link](https://arxiv.org/abs/2611.33822) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-11-28_radar_Letting_Models_Manage_Their_Ow|Letting Models Manage Their Own Context: Where We Stand]] · [link](https://arxiv.org/abs/2611.34147) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-11-28_radar_Context_Scaling_A_New_Frontier|Context Scaling: A New Frontier of AI Scaling]] · [link](https://arxiv.org/abs/2611.33160) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Semantic_Density_Does_Not_Pred|Semantic Density Does Not Predict Agent-Memory Collapse]] · [link](https://arxiv.org/abs/2611.33184) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_MGMem_An_Efficient_Determinist|MGMem: An Efficient, Deterministic, and Provenance-Preserving Framework for Long-Horizon Agent Memory]] · [link](https://arxiv.org/abs/2611.33174) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Failure_Broadens_Success_Sharp|Failure Broadens, Success Sharpens: Continual Adaptation of Tool-Use Agents Across Diverse Tasks with Dual-Polarity Memory]] · [link](https://arxiv.org/abs/2611.33612) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Some_Memories_Must_Fade_Persis|Some Memories Must Fade: Persistence and Decay of User Memories in Model Parameters]] · [link](https://arxiv.org/abs/2611.25235) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_MINTEval_Evaluating_Memory_und|MINTEval: Evaluating Memory under Multi-Target Interference in Long-Horizon Agent Systems]] · [link](https://arxiv.org/abs/2605.18565) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Forget_Freely_Grep_Later_Lossl|Forget Freely, Grep Later: Lossless, Index-Free Memory for Long-Horizon LLM Agents]] · [link](https://arxiv.org/abs/2611.25123) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_ARISE_Practical_Self-Evolving_|ARISE: Practical Self-Evolving Memory for Accurate and Cost-Efficient Enterprise Agents]] · [link](https://arxiv.org/abs/2611.23588) · 📅 Fri, 20 Nov 2026 00:00:00 -0500

## Liên quan
- [[Radar — Ảnh hưởng của thay đổi ngữ cảnh huấn luyện đến khả năng ghi nhớ sự kiện cá nhân]]
- [[Radar — Bộ nhớ Agent và quản lý ngữ cảnh Prompt]]