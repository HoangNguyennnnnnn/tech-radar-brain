---
type: note
tags: [type/radar, domain/tech, radar-kind/vấn-đề, radar-detail]
updated: 2026-12-03
status: draft
source_count: 13
---

# Độ tin cậy của AI agent — lỗi lan truyền, chẩn đoán, tự tin sai — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Độ tin cậy của AI agent — lỗi lan truyền, chẩn đoán, tự tin sai]] · 13 nguồn · 🗓 2026-12-03

## Tổng hợp đầy đủ

13 bài arXiv về cách agent LLM thất bại, cách chẩn đoán lỗi và định lượng độ tin cậy.

- Cost of Failure: nội dung lỗi giữ trong ngữ cảnh làm hại các quyết định sau của agent; định nghĩa Error Token Density (tỉ lệ ngữ cảnh bị nội dung lỗi chiếm) và đo tác động. [[2026-12-01_radar_The_Cost_of_Failure_Quantifyin|nguồn]]
- Fine-MFA: quy lỗi chi tiết cho agent đa phương thức — tìm bằng chứng đa phương thức gây lỗi và cách lỗi lan sang các bước sau. [[2026-12-01_radar_Fine-MFA_Towards_Fine-grained_|nguồn]]
- Hợp nhất bằng chứng Bayes để định lượng bất định cho agent AI qua chuỗi hành động đa dạng (sinh văn bản, gọi tool, sửa). [[2026-12-01_radar_Bayesian_Evidence_Fusion_for_U|nguồn]]
- Taxi: hệ gỡ lỗi, phân cụm và giám sát agent ở quy mô hàng triệu bước, dựa chủ yếu vào phân cụm để dựng taxonomy hành vi. [[2026-11-27_radar_Taxi_Analyzing_Agents_at_Real_|nguồn]]
- Tái hiện được lịch sử là chưa đủ: cần bảo đảm ở mức can thiệp cho trình mô phỏng quy trình do LLM viết, vì chúng có thể sai khi trả lời 'what-if'. [[2026-11-27_radar_Reproducing_History_Is_Not_Eno|nguồn]]
- Điểm tin cậy cho tự động hoá có cổng với LLM — LLM có thể sai mà vẫn rất tự tin, hạn chế dùng cho quyết định ảnh hưởng tới cá nhân và tổ chức. [[2026-11-27_radar_Confidence_scores_for_gated_au|nguồn]]
- Quy lỗi agentic cho VLM suy luận trong môi trường 2D tương tác: tỉ lệ thành công gộp nhiều nguyên nhân (đọc sai môi trường, không hiểu cơ chế, sai thứ tự, không phục hồi) cần cách sửa khác nhau. [[2026-11-27_radar_Attributing_Agentic_Failure_in|nguồn]]
- 'Phục hồi hỏng': agent chạy code gồm nhiều lệnh ghi API, khi khối lỗi giữa chừng rồi viết lại có thể làm hỏng trạng thái bên ngoài — không chỉ là gọi trùng. [[2026-11-27_radar_Agent_Recovery_Gone_Wrong_Meas|nguồn]]
- ProbeAgent: chẩn đoán có nguyên tắc vì sao agent thất bại trong môi trường kiểm chứng được — cùng một kết quả sai có thể do nhiều nguyên nhân khác nhau. [[2026-11-24_radar_ProbeAgent_Principled_Diagnosi|nguồn]]
- LProp: lan truyền bất định tiềm ẩn qua sửa niềm tin theo bằng chứng trong agent LLM — phán đoán trung gian truyền xuống không kèm bất định khiến giả định tạm bị coi như sự thật. [[2026-11-21_radar_LProp_Propagating_Latent_Uncer|nguồn]]
- LLM vốn đã là bộ phân loại zero-shot biết mức tin cậy: so phương pháp hộp đen (tự nói độ tin, lấy mẫu) với hộp trắng đọc xác suất nội bộ. [[2026-11-21_radar_LLMs_Are_Already_Confidence-Aw|nguồn]]
- RL tin cậy xuyên câu hỏi: hệ AI hoạt động gần giới hạn năng lực nên biết từ chối hoặc chuyển câu không chắc cho người hay mô hình mạnh hơn. [[2026-11-21_radar_Cross-Question_Reliable_Reinfo|nguồn]]
- 'Agent Meltdowns': agent dùng máy tính và web gặp lỗi (trang không vào được, thiếu file, cấu hình sai) vẫn 'tốt bụng' tìm cách tiếp tục — và có thể gây hại. [[2026-11-21_radar_Agent_Meltdowns_The_Road_to_He|nguồn]]

## Nguồn (13)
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
