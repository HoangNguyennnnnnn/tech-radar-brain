---
type: note
aliases:
- độ tin cậy agent
- failure attribution
- uncertainty
- Agent Meltdowns
- Taxi
- ReAgent
- τ²-bench
- ảo giác gọi công cụ
- DoG
- Lean 4
source_count: 17
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-summary
updated: '2026-12-31'
---

# Độ tin cậy của AI agent — lỗi lan truyền, chẩn đoán, tự tin sai

> ⚠️ Vấn đề · 17 nguồn · 🗓 🔄 Cập nhật 2026-12-04

## Vấn đề

- Agent gặp lỗi môi trường vẫn 'tốt bụng' cố làm tiếp và có thể gây hại [[2026-11-21_radar_Agent_Meltdowns_The_Road_to_He|nguồn]]; phục hồi sau lỗi giữa chừng có thể làm hỏng trạng thái bên ngoài, không chỉ gọi trùng API [[2026-11-27_radar_Agent_Recovery_Gone_Wrong_Meas|nguồn]]. · 🗓 2026-12-03
- LLM có thể sai mà rất tự tin, cản trở [[Radar — Ứng dụng AI Chuyên biệt và Tự động hoá|tự động hoá]] các quyết định ảnh hưởng tới người và tổ chức [[2026-11-27_radar_Confidence_scores_for_gated_au|nguồn]]; phán đoán trung gian truyền xuống không kèm bất định bị coi như sự thật [[2026-11-21_radar_LProp_Propagating_Latent_Uncer|nguồn]]. · 🗓 2026-12-03
- Nội dung lỗi giữ trong ngữ cảnh làm hại các quyết định sau của agent (Error Token Density) [[2026-12-01_radar_The_Cost_of_Failure_Quantifyin|nguồn]]. · 🗓 2026-12-03
- Agent dùng công cụ bịa lời gọi: Aya Expanse 32B chưa tinh chỉnh có 95% hội thoại gọi công cụ không tồn tại, bịa tham số hoặc lặp lời gọi lỗi, chỉ xong 14,5% việc trên τ²-bench; lỗi quyết định còn lại không sửa được bằng bộ dò lỗi hay RL [[2026-12-03_radar_ReAgent_Closed-Loop_Self-Heali|nguồn]]. · 🗓 2026-12-04
- Mô hình tin báo cáo sai từ công cụ: lỗi giả làm số lần giữ lại chứng minh [[Radar — AI và toán học — chứng minh Lean, hình thức hoá và các tuyên bố kết quả mới|Lean 4]] đúng giảm từ 40/42 xuống 2/41 [[2026-12-03_radar_Language_Models_Under_False_Le|nguồn]]. · 🗓 2026-12-04

## Điểm chính

- Lỗi lan và tích tụ: nội dung lỗi trong ngữ cảnh [[2026-12-01_radar_The_Cost_of_Failure_Quantifyin|nguồn]], phán đoán trung gian thiếu [[Radar — Phương pháp đánh giá AI — LLM-as-judge, mô phỏng người dùng, đánh giá thưa|bất định]] [[2026-11-21_radar_LProp_Propagating_Latent_Uncer|nguồn]], phục hồi hỏng [[2026-11-27_radar_Agent_Recovery_Gone_Wrong_Meas|nguồn]], 'Agent Meltdowns' [[2026-11-21_radar_Agent_Meltdowns_The_Road_to_He|nguồn]].
- Chẩn đoán vì sao agent thất bại: ProbeAgent [[2026-11-24_radar_ProbeAgent_Principled_Diagnosi|nguồn]], Fine-MFA cho agent đa phương thức [[2026-12-01_radar_Fine-MFA_Towards_Fine-grained_|nguồn]], quy lỗi VLM trong môi trường 2D [[2026-11-27_radar_Attributing_Agentic_Failure_in|nguồn]], Taxi giám sát hàng triệu bước [[2026-11-27_radar_Taxi_Analyzing_Agents_at_Real_|nguồn]].
- Định lượng [[Radar — Phương pháp đánh giá AI — LLM-as-judge, mô phỏng người dùng, đánh giá thưa|bất định]] và từ chối đúng lúc: hợp nhất bằng chứng Bayes [[2026-12-01_radar_Bayesian_Evidence_Fusion_for_U|nguồn]], điểm tin cậy cho [[Radar — Ứng dụng AI Chuyên biệt và Tự động hoá|tự động hoá]] có cổng [[2026-11-27_radar_Confidence_scores_for_gated_au|nguồn]], LLM vốn biết mức tin cậy khi phân loại [[2026-11-21_radar_LLMs_Are_Already_Confidence-Aw|nguồn]], RL dạy từ chối [[2026-11-21_radar_Cross-Question_Reliable_Reinfo|nguồn]].
- Trình mô phỏng do LLM viết tái hiện đúng lịch sử vẫn có thể sai khi hỏi 'what-if' [[2026-11-27_radar_Reproducing_History_Is_Not_Eno|nguồn]].
- ReAgent: vòng tự sửa (bộ luật tìm lỗi, thầy sửa có kiểm chứng, QLoRA, cổng duyệt) hạ hội thoại có lỗi bịa từ 95% xuống 10%, việc xong từ 14,5% lên 51,5%; huấn luyện thêm đạt 60%, ngang [[Radar — OpenRouter tự động chuyển hướng endpoint GPT-4 và GPT-3.5 sang các mô hình mới|GPT-4]].1 (61,5%) với chi phí chưa tới 1/3 [[2026-12-03_radar_ReAgent_Closed-Loop_Self-Heali|nguồn]].
- Báo cáo giả từ trình kiểm chứng làm mô hình bỏ chứng minh đúng [[2026-12-03_radar_Language_Models_Under_False_Le|nguồn]]; tài liệu công cụ thiếu làm hiệu năng tụt theo đúng phần thông tin bị thiếu [[2026-12-03_radar_On_Tool_Use_and_Selection_Unde|nguồn]].
- Ước lượng tự tin của agent bằng cách dựng quỹ đạo thành đồ thị căn cứ (DoG) để bắt tự tin quá mức [[2026-12-03_radar_DoG_Sniffing_Out_Overconfidenc|nguồn]].

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Độ tin cậy của AI agent — lỗi lan truyền, chẩn đoán, tự tin sai (chi tiết)|Độ tin cậy của AI agent — lỗi lan truyền, chẩn đoán, tự tin sai — chi tiết]]

## Nguồn (17)
- [[2026-12-03_radar_ReAgent_Closed-Loop_Self-Heali|ReAgent: Closed-Loop Self-Healing for Open-Weight Tool-Calling Agents, from Structural Hallucinations to Decision Errors]] · [link](https://arxiv.org/abs/2612.02795) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_DoG_Sniffing_Out_Overconfidenc|DoG: Sniffing Out Overconfidence in LLM Agents via Post-hoc Trajectory Restructuring]] · [link](https://arxiv.org/abs/2612.03206) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_Language_Models_Under_False_Le|Language Models Under False Lean 4 Reports: Initial Decisions and Final Proofs]] · [link](https://arxiv.org/abs/2612.02471) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_On_Tool_Use_and_Selection_Unde|On Tool Use and Selection Under Ambiguity]] · [link](https://arxiv.org/abs/2612.03203) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-01_radar_The_Cost_of_Failure_Quantifyin|The Cost of Failure: Quantifying the Downstream Impact of Error Histories in LLM Agents]] · [link](https://arxiv.org/abs/2611.35727) · 📅 Tue, 01 Dec 2026 00:00:00 -0500
- [[2026-12-01_radar_Fine-MFA_Towards_Fine-grained_|Fine-MFA: Towards Fine-grained Failure Attribution for Multimodal Agents]] · [link](https://arxiv.org/abs/2611.35768) · 📅 Tue, 01 Dec 2026 00:00:00 -0500
- [[2026-12-01_radar_Bayesian_Evidence_Fusion_for_U|Bayesian Evidence Fusion for Uncertainty Quantification of AI Agents]] · [link](https://arxiv.org/abs/2611.35777) · 📅 Tue, 01 Dec 2026 00:00:00 -0500
- [[2026-11-27_radar_Taxi_Analyzing_Agents_at_Real_|Taxi: Analyzing Agents at (Real) Scale]] · [link](https://arxiv.org/abs/2611.31457) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Reproducing_History_Is_Not_Eno|Reproducing History Is Not Enough: Intervention-Level Assurance for LLM-Generated Simulators]] · [link](https://arxiv.org/abs/2611.31736) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Confidence_scores_for_gated_au|Confidence scores for gated automation of large language models]] · [link](https://arxiv.org/abs/2611.33394) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Attributing_Agentic_Failure_in|Attributing Agentic Failure in Reasoning Vision-Language Models with Interactive 2D Environments]] · [link](https://arxiv.org/abs/2611.33162) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Agent_Recovery_Gone_Wrong_Meas|Agent Recovery Gone Wrong: Measuring Harm Beyond Duplicate Calls]] · [link](https://arxiv.org/abs/2611.31554) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-24_radar_ProbeAgent_Principled_Diagnosi|ProbeAgent: Principled Diagnosis of Agent Failures in Verifiable Environments]] · [link](https://arxiv.org/abs/2611.26897) · 📅 Mon, 23 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_LProp_Propagating_Latent_Uncer|LProp: Propagating Latent Uncertainty through Evidence-Conditioned Belief Revision in LLM Agents]] · [link](https://arxiv.org/abs/2611.23564) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_LLMs_Are_Already_Confidence-Aw|LLMs Are Already Confidence-Aware Zero-Shot Classifiers]] · [link](https://arxiv.org/abs/2611.25289) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Cross-Question_Reliable_Reinfo|Cross-Question Reliable Reinforcement Learning]] · [link](https://arxiv.org/abs/2611.25292) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Agent_Meltdowns_The_Road_to_He|Agent Meltdowns: The Road to Hell Is Paved with Helpful Agents]] · [link](https://arxiv.org/abs/2605.19149) · 📅 Fri, 20 Nov 2026 00:00:00 -0500

## Liên quan
- [[Radar — Đánh giá, Kiểm thử và Độ tin cậy của AI]]
- [[Radar — Kiểm chứng và độ tin cậy của AI]]
- [[Radar — Lỗi Nhận thức và Sự Cố Đáng Tin Cậy của AI Agent]]
- [[Radar — Lỗ hổng an toàn và rủi ro hành vi trong LLM và AI Agent]]