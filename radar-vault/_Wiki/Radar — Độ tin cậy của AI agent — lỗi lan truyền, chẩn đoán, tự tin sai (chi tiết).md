---
source_count: 17
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-detail
type: note
updated: '2026-12-04'
---

# Độ tin cậy của AI agent — lỗi lan truyền, chẩn đoán, tự tin sai — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Độ tin cậy của AI agent — lỗi lan truyền, chẩn đoán, tự tin sai]] · 17 nguồn · 🗓 2026-12-04

## Tổng hợp đầy đủ

13 bài arXiv về cách agent LLM thất bại, cách chẩn đoán lỗi và định lượng độ tin cậy.

- Cost of Failure: nội dung lỗi giữ trong ngữ cảnh làm hại các quyết định sau của agent; định nghĩa Error Token Density (tỉ lệ ngữ cảnh bị nội dung lỗi chiếm) và đo tác động. [[2026-12-01_radar_The_Cost_of_Failure_Quantifyin|nguồn]]
- Fine-MFA: quy lỗi chi tiết cho agent đa phương thức — tìm bằng chứng đa phương thức gây lỗi và cách lỗi lan sang các bước sau. [[2026-12-01_radar_Fine-MFA_Towards_Fine-grained_|nguồn]]
- Hợp nhất bằng chứng Bayes để định lượng [[Radar — Phương pháp đánh giá AI — LLM-as-judge, mô phỏng người dùng, đánh giá thưa|bất định]] cho agent AI qua chuỗi hành động đa dạng (sinh văn bản, gọi tool, sửa). [[2026-12-01_radar_Bayesian_Evidence_Fusion_for_U|nguồn]]
- [[Radar — Độ tin cậy của AI agent — lỗi lan truyền, chẩn đoán, tự tin sai|Taxi]]: hệ gỡ lỗi, phân cụm và giám sát agent ở quy mô hàng triệu bước, dựa chủ yếu vào phân cụm để dựng [[Radar — Dữ liệu huấn luyện — chọn bằng mô hình proxy, prompt tổng hợp, gán nhãn có AI|taxonomy]] hành vi. [[2026-11-27_radar_Taxi_Analyzing_Agents_at_Real_|nguồn]]
- Tái hiện được lịch sử là chưa đủ: cần bảo đảm ở mức can thiệp cho trình mô phỏng quy trình do LLM viết, vì chúng có thể sai khi trả lời 'what-if'. [[2026-11-27_radar_Reproducing_History_Is_Not_Eno|nguồn]]
- Điểm tin cậy cho [[Radar — Ứng dụng AI Chuyên biệt và Tự động hoá|tự động hoá]] có cổng với LLM — LLM có thể sai mà vẫn rất tự tin, hạn chế dùng cho quyết định ảnh hưởng tới cá nhân và tổ chức. [[2026-11-27_radar_Confidence_scores_for_gated_au|nguồn]]
- Quy lỗi agentic cho VLM suy luận trong môi trường 2D tương tác: tỉ lệ thành công gộp nhiều nguyên nhân (đọc sai môi trường, không hiểu cơ chế, sai thứ tự, không phục hồi) cần cách sửa khác nhau. [[2026-11-27_radar_Attributing_Agentic_Failure_in|nguồn]]
- 'Phục hồi hỏng': agent chạy code gồm nhiều lệnh ghi API, khi khối lỗi giữa chừng rồi viết lại có thể làm hỏng trạng thái bên ngoài — không chỉ là gọi trùng. [[2026-11-27_radar_Agent_Recovery_Gone_Wrong_Meas|nguồn]]
- ProbeAgent: chẩn đoán có nguyên tắc vì sao agent thất bại trong môi trường kiểm chứng được — cùng một kết quả sai có thể do nhiều nguyên nhân khác nhau. [[2026-11-24_radar_ProbeAgent_Principled_Diagnosi|nguồn]]
- LProp: lan truyền [[Radar — Phương pháp đánh giá AI — LLM-as-judge, mô phỏng người dùng, đánh giá thưa|bất định]] tiềm ẩn qua [[Radar — Cơ chế bên trong LLM — ảo giác, sự thật, in-context learning, attention sink|sửa niềm tin]] theo bằng chứng trong agent LLM — phán đoán trung gian truyền xuống không kèm [[Radar — Phương pháp đánh giá AI — LLM-as-judge, mô phỏng người dùng, đánh giá thưa|bất định]] khiến giả định tạm bị coi như sự thật. [[2026-11-21_radar_LProp_Propagating_Latent_Uncer|nguồn]]
- LLM vốn đã là bộ phân loại zero-shot biết mức tin cậy: so phương pháp hộp đen (tự nói độ tin, lấy mẫu) với hộp trắng đọc xác suất nội bộ. [[2026-11-21_radar_LLMs_Are_Already_Confidence-Aw|nguồn]]
- RL tin cậy xuyên câu hỏi: hệ AI hoạt động gần giới hạn năng lực nên biết từ chối hoặc chuyển câu không chắc cho người hay mô hình mạnh hơn. [[2026-11-21_radar_Cross-Question_Reliable_Reinfo|nguồn]]
- '[[Radar — Độ tin cậy của AI agent — lỗi lan truyền, chẩn đoán, tự tin sai|Agent Meltdowns]]': agent dùng máy tính và web gặp lỗi (trang không vào được, thiếu file, cấu hình sai) vẫn 'tốt bụng' tìm cách tiếp tục — và có thể gây hại. [[2026-11-21_radar_Agent_Meltdowns_The_Road_to_He|nguồn]]

**🔄 Bổ sung 2026-12-04:**
4 bài arXiv (3/12) về lỗi của agent dùng công cụ: bịa lời gọi, tin báo cáo sai, thiếu tài liệu và tự tin quá mức.

- [[Radar — Độ tin cậy của AI agent — lỗi lan truyền, chẩn đoán, tự tin sai|ReAgent]]: chưa tinh chỉnh, Aya Expanse 32B chỉ xong 14,5% việc chăm sóc khách hàng trên τ²-bench và 95% hội thoại có gọi công cụ không tồn tại, bịa tham số hoặc lặp lời gọi lỗi; vòng tự sửa (bộ luật tìm lỗi, thầy sửa có kiểm chứng, QLoRA, cổng duyệt) hạ còn 10% và nâng lên 51,5%, huấn luyện thêm đạt 60% ngang [[Radar — OpenRouter tự động chuyển hướng endpoint GPT-4 và GPT-3.5 sang các mô hình mới|GPT-4]].1 (61,5%) với chi phí chưa tới 1/3 [[2026-12-03_radar_ReAgent_Closed-Loop_Self-Heali|nguồn]]
- [[Radar — Độ tin cậy của AI agent — lỗi lan truyền, chẩn đoán, tự tin sai|DoG]]: ước lượng độ tự tin của agent LLM bằng cách dựng lại quỹ đạo thành đồ thị DAG các căn cứ, để bắt tự tin quá mức [[2026-12-03_radar_DoG_Sniffing_Out_Overconfidenc|nguồn]]
- Khi giao diện báo kết quả sai về chứng minh Lean 4, lỗi giả làm số lần mô hình giữ lại chứng minh đúng giảm từ 40/42 xuống 2/41 (đợt Claude gốc); thử trên 14 cặp mệnh đề và 7 cấu hình mô hình [[2026-12-03_radar_Language_Models_Under_False_Le|nguồn]]
- Tool use khi tài liệu công cụ thiếu: bỏ bớt thông tin then chốt khỏi tài liệu để đo trần hiệu năng; hiệu năng tụt ở công cụ có tài liệu thưa hoặc kiến thức ngầm [[2026-12-03_radar_On_Tool_Use_and_Selection_Unde|nguồn]]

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
- [[Radar — Lỗi Nhận thức và Sự Cố Đáng Tin Cậy của AI Agent]]