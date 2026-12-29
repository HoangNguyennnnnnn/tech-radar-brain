---
source_count: 16
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-04
---

# Huấn luyện suy luận cho LLM — RLVR, phần thưởng từ giám khảo, suy luận tiềm ẩn — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Huấn luyện suy luận cho LLM — RLVR, phần thưởng từ giám khảo, suy luận tiềm ẩn]] · 16 nguồn · 🗓 2026-12-04

## Tổng hợp đầy đủ

12 bài arXiv về huấn luyện năng lực suy luận cho mô hình ngôn ngữ.

- DART: sinh vết suy luận thay thế đa dạng cho bài toán khó trong [[Radar — Huấn luyện suy luận cho LLM — RLVR, phần thưởng từ giám khảo, suy luận tiềm ẩn|post-training]] toán, vì vết qua được [[Radar — Kiểm chứng, đánh giá và an toàn AI|verifier]] rất hiếm khi lấy mẫu độc lập. [[2026-11-28_radar_Diverse_Alternative_Reasoning_|nguồn]]
- DLaR: kiểm soát mức ngẫu nhiên động cho [[Radar — Huấn luyện suy luận cho LLM — RLVR, phần thưởng từ giám khảo, suy luận tiềm ẩn|suy luận tiềm ẩn]] ([[Radar — Latent-R1- Suy luận hỗn hợp hiệu quả với mã ẩn rời rạc|latent reasoning]]) — suy luận tất định không khám phá được nhiều đường, còn nhiễu đồng đều thì có hạn chế. [[2026-11-28_radar_DLaR_Dynamic_Stochasticity_Con|nguồn]]
- ViCARD: gán tín dụng thị giác kèm chưng cất có cổng phần thưởng cho suy luận đa phương thức — RL theo kết quả không có tín hiệu khi lỗi nhận thức làm mọi mẫu đều sai. [[2026-11-27_radar_ViCARD_Visual_Credit_Assignmen|nguồn]]
- Tự cải thiện suy luận dài hạn bằng học tóm tắt từ các tiếp nối cục bộ — mô hình suy luận yếu đi khi ngữ cảnh dài, nên định kỳ nén lịch sử thành trạng thái gọn. [[2026-11-27_radar_Self-Improving_Long-Horizon_Re|nguồn]]
- RL 'gỡ học' được suy luận SFT bị hỏng: trên GSM8K với 361 cấu hình làm hỏng quỹ đạo huấn luyện, RL vẫn thành công. [[2026-11-24_radar_Reinforcement_Learning_Unlearn|nguồn]]
- Suy luận bằng ít token hơn: scratchpad [[Radar — LLM đa ngôn ngữ — ngôn ngữ ít tài nguyên, dịch máy, an toàn xuyên ngôn ngữ|đa ngôn ngữ]] chuẩn hoá theo khái niệm và mã suy luận khả nghịch thích ứng theo mô hình — giảm chi phí CoT dài. [[2026-11-24_radar_Reasoning_in_Fewer_Tokens_Conc|nguồn]]
- LLM ghi nhớ chính ảo giác của mình trong [[Radar — Huấn luyện suy luận cho LLM — RLVR, phần thưởng từ giám khảo, suy luận tiềm ẩn|post-training]] — hệ quả khi áp nguyên công thức huấn luyện thiên suy luận (thưởng theo kết quả) sang các miền khác. [[2026-11-24_radar_LLMs_Memorize_Their_Own_Halluc|nguồn]]
- Tái token hoá không mất mát làm lệch cập nhật RLVR bao xa — cùng chuỗi ký tự nhưng chuỗi token khác, cùng phần thưởng. [[2026-11-24_radar_How_Far_Does_Lossless_Re-token|nguồn]]
- Giám sát quá trình tầm ngắn cho sinh văn bản dài bằng RL — tối ưu cả tài liệu bằng một phần thưởng kết quả thì khó định vị lỗi. [[2026-11-24_radar_Breaking_the_Long_Horizon_Shor|nguồn]]
- VisAlloc: phân bổ giám sát thị giác cho tự [[Radar — Chưng cất tri thức, học liên tục và dữ liệu pretraining|chưng cất on-policy]] ở MLLM — không phải mẫu nào cũng hưởng lợi như nhau từ hướng dẫn thị giác. [[2026-11-21_radar_VisAlloc_Allocating_Visual_Sup|nguồn]]
- RLCDR: huấn luyện LLM bằng phần thưởng quyết định đã hiệu chỉnh — giám khảo biết mình chắc tới đâu, vì điểm của [[Radar — Huấn luyện suy luận cho LLM — RLVR, phần thưởng từ giám khảo, suy luận tiềm ẩn|reward model]] và [[Radar — Huấn luyện suy luận cho LLM — RLVR, phần thưởng từ giám khảo, suy luận tiềm ẩn|LLM judge]] không phải xác suất. [[2026-11-21_radar_Calibrated_Decision_Rewards_Tr|nguồn]]
- 'Điểm mù lan truyền, tri thức ở lại': RL thừa hưởng gì từ [[Radar — Huấn luyện suy luận cho LLM — RLVR, phần thưởng từ giám khảo, suy luận tiềm ẩn|LLM judge]] — 814 lần chạy RL dạy mô hình 7–8B trả lời câu hỏi sách đóng hoặc từ chối. [[2026-11-21_radar_Blind_Spots_Travel_Knowledge_S|nguồn]]

**🔄 Bổ sung 2026-12-04:**
4 bài arXiv (3/12) về hậu huấn luyện và [[Radar — Huấn luyện suy luận cho LLM — RLVR, phần thưởng từ giám khảo, suy luận tiềm ẩn|suy luận toán]].

- Chẩn đoán chính xác từng bit sự lệch giữa huấn luyện và suy luận gây bất ổn khi RL trên 3 họ mô hình MoE (định tuyến lật, BF16, PPO clipping) [[2026-12-03_radar_Beyond_Routing_Flips_Asymmetri|nguồn]]
- Siêu tham số chọn trên [[Radar — Ứng dụng LLM theo ngành — IoT, nhà thông minh, logistics, công nghiệp|mô hình nhỏ]] có chuyển sang mô hình rộng, sâu hơn khi hậu huấn luyện RL được không, để bớt chi phí dò [[2026-12-03_radar_Hyperparameter_Transfer_For_Re|nguồn]]
- Thí nghiệm có kiểm soát trên [[Radar — Dấu vết ngầm mang ý nghĩa thuộc tính trong mô hình ngôn ngữ lớn|Llama-3.2]]-3B-Instruct ([[Radar — Thích ứng mô hình LLaMA 3.2 cho tiếng Serbia và Hỏi-Đáp|QLoRA]] 4-bit) tách tác động của thuật toán DPO và của dữ liệu ưu tiên lên suy luận toán [[2026-12-03_radar_When_Does_Preference_Optimizat|nguồn]]
- Dùng kinh nghiệm sửa lỗi trước đây để nhận ra bước dễ sai và nhắc mô hình tự kiểm tra khi giải toán nhiều bước, chặn lỗi lan dây chuyền [[2026-12-03_radar_Guide_as_You_Go_Experience-Dri|nguồn]]

## Nguồn (16)
- [[2026-12-03_radar_Beyond_Routing_Flips_Asymmetri|Beyond Routing Flips: Asymmetric Silencing, Phase Bifurcation, and Bitwise-Exact Diagnosis of MoE Reinforcement Learning]] · [link](https://arxiv.org/abs/2612.02954) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_Hyperparameter_Transfer_For_Re|Hyperparameter Transfer For Reinforcement Learning Post-Training]] · [link](https://arxiv.org/abs/2612.02728) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_When_Does_Preference_Optimizat|When Does Preference Optimization Transfer to Reasoning? A Preference-Signal Ablation on Llama-3.2-3B-Instruct]] · [link](https://arxiv.org/abs/2612.03912) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_Guide_as_You_Go_Experience-Dri|Guide as You Go: Experience-Driven Streaming Guidance for Mathematical Reasoning]] · [link](https://arxiv.org/abs/2612.02997) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-11-28_radar_Diverse_Alternative_Reasoning_|Diverse Alternative Reasoning Traces for Hard Math Problems]] · [link](https://arxiv.org/abs/2611.34928) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-11-28_radar_DLaR_Dynamic_Stochasticity_Con|DLaR: Dynamic Stochasticity Control for Latent Reasoning in Large Language Models]] · [link](https://arxiv.org/abs/2611.33962) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_ViCARD_Visual_Credit_Assignmen|ViCARD: Visual Credit Assignment with Reward-Gated Distillation for Multimodal Reasoning]] · [link](https://arxiv.org/abs/2611.33437) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Self-Improving_Long-Horizon_Re|Self-Improving Long-Horizon Reasoning by Learning Summaries from Local Continuations]] · [link](https://arxiv.org/abs/2611.31621) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-24_radar_Reinforcement_Learning_Unlearn|Reinforcement Learning Unlearns Corrupted SFT Reasoning]] · [link](https://arxiv.org/abs/2611.26756) · 📅 Mon, 23 Nov 2026 00:00:00 -0500
- [[2026-11-24_radar_Reasoning_in_Fewer_Tokens_Conc|Reasoning in Fewer Tokens: Concept-Normalized Multilingual Scratchpads and Reversible Model-Adaptive Reasoning Codes]] · [link](https://arxiv.org/abs/2611.27326) · 📅 Mon, 23 Nov 2026 00:00:00 -0500
- [[2026-11-24_radar_LLMs_Memorize_Their_Own_Halluc|LLMs Memorize Their Own Hallucinations During Post-Training]] · [link](https://arxiv.org/abs/2611.26863) · 📅 Mon, 23 Nov 2026 00:00:00 -0500
- [[2026-11-24_radar_How_Far_Does_Lossless_Re-token|How Far Does Lossless Re-tokenization Move an RLVR Update?]] · [link](https://arxiv.org/abs/2611.27083) · 📅 Mon, 23 Nov 2026 00:00:00 -0500
- [[2026-11-24_radar_Breaking_the_Long_Horizon_Shor|Breaking the Long Horizon: Short-Horizon Process Supervision for Long-Form Generation in LLMs]] · [link](https://arxiv.org/abs/2611.27348) · 📅 Mon, 23 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_VisAlloc_Allocating_Visual_Sup|VisAlloc: Allocating Visual Supervision for On-Policy Self-Distillation]] · [link](https://arxiv.org/abs/2611.25069) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Calibrated_Decision_Rewards_Tr|Calibrated Decision Rewards: Training Language Models with a Judge That Knows How Sure It Is]] · [link](https://arxiv.org/abs/2611.25135) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Blind_Spots_Travel_Knowledge_S|Blind Spots Travel, Knowledge Stays Home: What RL Inherits from an LLM Judge]] · [link](https://arxiv.org/abs/2611.25191) · 📅 Fri, 20 Nov 2026 00:00:00 -0500