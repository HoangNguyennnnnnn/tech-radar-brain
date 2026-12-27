---
source_count: 15
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-04
---

# Bộ nhớ dài hạn và quản lý ngữ cảnh cho agent LLM — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Bộ nhớ dài hạn và quản lý ngữ cảnh cho agent LLM]] · 15 nguồn · 🗓 2026-12-04

## Tổng hợp đầy đủ

13 bài arXiv về bộ nhớ dài hạn, quản lý ngữ cảnh và học từ kinh nghiệm của agent LLM.

- [[Radar — Bộ nhớ dài hạn và quản lý ngữ cảnh cho agent LLM|Bộ nhớ agent]] bền: khi sự kiện nguồn được sửa, các kết luận trung gian đã lưu vẫn có thể còn hiệu lực và làm sai câu trả lời sau; bài phân biệt phụ thuộc lịch sử, độ nhạy cập nhật và lỗi trạng thái lưu, xét có cần ghi đủ lineage để sửa hay không. [[2026-12-01_radar_When_Does_a_Memory_Descendant_|nguồn]]
- TIMA: nội hoá [[Radar — Bộ nhớ dài hạn và quản lý ngữ cảnh cho agent LLM|bộ nhớ agent]] ngay lúc chạy (latent [[Radar — Hệ sinh thái AI Agent & Công cụ hỗ trợ|memory]]) để tích luỹ, tái dùng kinh nghiệm qua chuỗi tương tác dài mà không tốn thêm ngữ cảnh. [[2026-12-01_radar_TIMA_Test-Time_Internalization|nguồn]]
- FINDER: nghiên cứu và sửa những gì [[Radar — Bộ nhớ dài hạn và quản lý ngữ cảnh cho agent LLM|test-time learning]] (bài học bằng ngôn ngữ tự nhiên) thực sự thay đổi trong agent deep-[[Radar — Công cụ và Nền tảng Nghiên cứu & Phân tích|research]]. [[2026-12-01_radar_FINDER_Studying_and_Repairing_|nguồn]]
- MetaDecomp: phân rã nhiệm vụ thích ứng nhờ bộ nhớ thủ tục học bằng [[Radar — Phương pháp OMEN phát hiện quan hệ nguyên nhân-kết quả theo Bayes|meta-learning]] — agent phải biết thủ tục nào áp dụng được và còn việc gì khi đang thực thi. [[2026-11-28_radar_MetaDecomp_Adaptive_Task_Decom|nguồn]]
- Để mô hình tự quản lý ngữ cảnh (tự quyết khi nào và nén gì qua context API) thay vì harness tự tóm tắt khi cửa sổ đầy — khảo sát hiện trạng. [[2026-11-28_radar_Letting_Models_Manage_Their_Ow|nguồn]]
- 'Context Scaling': nhiều thất bại của AI khi triển khai không do suy luận yếu mà do ngữ cảnh lúc hành động lệch với trạng thái nhiệm vụ cần (trạng thái người dùng, phiên bản repo, vết tool, cảm biến) — đề xuất coi ngữ cảnh là một trục scaling mới. [[2026-11-28_radar_Context_Scaling_A_New_Frontier|nguồn]]
- Mật độ ngữ nghĩa không dự báo được sụp đổ [[Radar — Bộ nhớ dài hạn và quản lý ngữ cảnh cho agent LLM|bộ nhớ agent]]: cập nhật bộ nhớ văn bản lặp lại có thể làm tụt hiệu năng, nhưng 14 thống kê hình học/truy xuất/đồ thị không cảnh báo trước. [[2026-11-27_radar_Semantic_Density_Does_Not_Pred|nguồn]]
- [[Radar — Bộ nhớ dài hạn và quản lý ngữ cảnh cho agent LLM|MGMem]]: bộ nhớ dài hạn cho agent hiệu quả, tất định và giữ nguồn gốc — nhiều hệ hiện dùng LLM viết lại lịch sử thành tóm tắt/fact/đồ thị, vừa tốn vừa có thể sai lệch. [[2026-11-27_radar_MGMem_An_Efficient_Determinist|nguồn]]
- 'Thất bại mở rộng, thành công mài sắc': thích ứng liên tục cho agent dùng tool với bộ nhớ hai cực rút từ cả thành công và thất bại. [[2026-11-27_radar_Failure_Broadens_Success_Sharp|nguồn]]
- 'Một số ký ức phải phai': sự bền và suy giảm của ký ức người dùng lưu thẳng trong tham số mô hình — bộ nhớ tham số là lựa chọn thay RAG nhưng khó triển khai. [[2026-11-21_radar_Some_Memories_Must_Fade_Persis|nguồn]]
- MINTEval: đánh giá [[Radar — Bộ nhớ dài hạn và quản lý ngữ cảnh cho agent LLM|bộ nhớ agent]] dài hạn khi thông tin cập nhật liên tục và nhiễu lẫn nhau giữa nhiều mục tiêu. [[2026-11-21_radar_MINTEval_Evaluating_Memory_und|nguồn]]
- 'Forget Freely, Grep Later': bộ nhớ không mất mát, không cần index cho agent dài hạn — thay vì tóm tắt, che hay bộ nhớ cấu trúc vốn buộc quyết định trước giữ gì. [[2026-11-21_radar_Forget_Freely_Grep_Later_Lossl|nguồn]]
- [[Radar — Bộ nhớ dài hạn và quản lý ngữ cảnh cho agent LLM|ARISE]]: bộ nhớ [[Radar — Agent tự cải thiện — tiến hoá harness và thiết kế agent tự động|tự tiến hoá]] thực dụng cho agent doanh nghiệp vừa chính xác vừa tiết kiệm chi phí khi mô hình và workflow thay đổi liên tục. [[2026-11-21_radar_ARISE_Practical_Self-Evolving_|nguồn]]

**🔄 Bổ sung 2026-12-04:**
2 bài arXiv (3/12) về bộ nhớ và ngữ cảnh của agent.

- [[Radar — Bộ nhớ dài hạn và quản lý ngữ cảnh cho agent LLM|Schema-Mem]]: bộ nhớ có cấu trúc, [[Radar — Agent tự cải thiện — tiến hoá harness và thiết kế agent tự động|tự tiến hoá]] cho agent hội thoại dài hạn, thay cho lưu văn bản phẳng hay tóm tắt thô [[2026-12-03_radar_Schema-Mem_Structured_and_Evol|nguồn]]
- [[Radar — Bộ nhớ dài hạn và quản lý ngữ cảnh cho agent LLM|RACE]]: agent [[Radar — Agent tự cải thiện — tiến hoá harness và thiết kế agent tự động|tự tiến hoá]] bộ luật trong ngữ cảnh từ các lần chạy trước để thích nghi lĩnh vực chuyên biệt khi trọng số cố định [[2026-12-03_radar_RACE_Rule-evolving_Agentic_Con|nguồn]]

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