---
aliases:
- LLM y khoa
- agent lâm sàng
- ảo giác
- FHIR
- đánh giá tác hại
- DoctorGym
- AMSAgent
- CareHarness
- kháng sinh
- số liệu y tế
source_count: 20
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-summary
type: note
updated: '2026-12-27'
---

# Agent và LLM y khoa — hỏi đáp, kỹ năng, an toàn và kiểm toán

> ⚠️ Vấn đề · 20 nguồn · 🗓 🔄 Cập nhật 2026-12-04

## Vấn đề

- Benchmark [[Radar — Rủi ro LLM Y tế từ bỏ tư vấn an toàn trước áp lực của bệnh nhân|y khoa]] đưa sẵn hồ sơ đầy đủ nên thổi phồng năng lực: mô hình hàng đầu đạt 227–228/228 khi có sẵn xét nghiệm nhưng còn 107–203/228 khi phải tự chọn xét nghiệm đầu tiên [[2026-12-03_radar_DoctorGym_Beyond_Complete-Char|nguồn]]. · 🗓 2026-12-04
- LLM ước tính số liệu y tế chưa công bố: tốt nhất chỉ lệch dưới 10% ở 49% câu hỏi, sai số có hệ thống và giống nhau giữa các hãng [[2026-12-03_radar_Language_models_as_blind_estim|nguồn]]. · 🗓 2026-12-04

## Điểm chính

- [[Radar — Quản trị và an toàn AI|Rủi ro]] đã được đo: RAG thích ứng theo độ tin cậy thất bại đúng ở câu quan trọng nhất trong y sinh [[2026-11-27_radar_Confidence-Based_Adaptive_Retr|nguồn]]; tham vấn đa agent tăng đồng thuận nhưng làm đồng thuận kém tin khi dùng để chuyển ca cho bác sĩ [[2026-12-01_radar_Multi-agent_LLM_consultation_i|nguồn]]; mô hình bị thao túng có thể trả lời bình thường — giám sát qua trạng thái nội bộ [[2026-11-21_radar_What_the_model_knows_but_does_|nguồn]].
- Lập luận khó kiểm toán: agent đạt độ chính xác ngang bác sĩ nhưng lập luận viết ra không luôn phản ánh yếu tố quyết định [[2026-11-21_radar_Auditable_Clinical_Support_wit|nguồn]]; đáp án đúng có thể che cách dùng tool sai [[2026-11-28_radar_EGSE_Evidence-Grounded_Skill_E|nguồn]].
- Kỹ năng và tool: 'có skill mà dùng không tới' (MedSkill-E²) [[2026-11-28_radar_MedSkill-E2_Evaluating_and_Evo|nguồn]]; mở rộng kinh nghiệm dùng tool [[Radar — Rủi ro LLM Y tế từ bỏ tư vấn an toàn trước áp lực của bệnh nhân|y khoa]] (EATS) [[2026-11-28_radar_EATS_Scaling_Tool-Use_Experien|nguồn]]; agent tự cải thiện qua đồng [[Radar — Agent tự cải thiện — tiến hoá harness và thiết kế agent tự động|tiến hoá]] mô hình–[[Radar — Agent tự cải thiện — tiến hoá harness và thiết kế agent tự động|harness]] [[2026-11-24_radar_MedicalRSI_Medical_Recursive_S|nguồn]].
- Đánh giá và triển khai: 18.000 tác vụ agent FHIR [[2026-11-27_radar_PatientFlowSynth_Evaluating_FH|nguồn]]; bồi thẩm 5 mô hình chấm 7 chiều tác hại [[2026-11-21_radar_No-Harm-Jury_A_Jury-Based_Mult|nguồn]]; mô hình [[Radar — Rủi ro LLM Y tế từ bỏ tư vấn an toàn trước áp lực của bệnh nhân|y khoa]] nhỏ cho thiết bị biên (MedPsy) [[2026-11-21_radar_MedPsy_State-of-the-Art_Small_|nguồn]]; agent đọc siêu âm tim [[2026-12-01_radar_An_agentic_system_for_automate|nguồn]]; giảm ảo giác theo hướng dẫn tim mạch ESC [[2026-11-28_radar_Mitigating_Hallucinations_in_M|nguồn]].
- DoctorGym: benchmark lâm sàng chạy được (19.297 ca, 3 giao diện bệnh án điện tử) kiểm tra cả việc chọn xét nghiệm và ghi y lệnh [[2026-12-03_radar_DoctorGym_Beyond_Complete-Char|nguồn]].
- Agent theo cả quy trình: đọc cấy máu và tư vấn kháng sinh theo 24 bước (AMSAgent) [[2026-12-03_radar_AMSAgent_An_End-to-End_Framewo|nguồn]]; phân tích hồ sơ sức khoẻ theo thời gian (CareHarness) [[2026-12-03_radar_CareHarness_A_Biopsychosocial_|nguồn]].
- Huấn luyện mô hình [[Radar — Rủi ro LLM Y tế từ bỏ tư vấn an toàn trước áp lực của bệnh nhân|y khoa]]: thưởng quy trình 'bi quan' để chặn lỗi suy luận sớm [[2026-12-03_radar_Pessimistic_Process_Supervisio|nguồn]]; chưng cất VLM y khoa giảm lệch văn phong (AdaOPD) [[2026-12-03_radar_AdaOPD_Mitigating_Language-Sty|nguồn]].
- 19 cấu hình mô hình ước tính 150 số liệu từ NHANES, [[Radar — Khung Hiệu chỉnh Độ Tin cậy C2Align Cho LLM Agent Trong Dự đoán Lâm sàng|MIMIC-IV]], All of Us; Claude Fable 5.2 có sai số thấp nhất [[2026-12-03_radar_Language_models_as_blind_estim|nguồn]].

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Agent và LLM y khoa — hỏi đáp, kỹ năng, an toàn và kiểm toán (chi tiết)|Agent và LLM y khoa — hỏi đáp, kỹ năng, an toàn và kiểm toán — chi tiết]]

## Nguồn (20)
- [[2026-12-03_radar_DoctorGym_Beyond_Complete-Char|DoctorGym: Beyond Complete-Chart Shortcuts---Benchmarking Clinical Agents from Autonomous Diagnostic Inquiry to Verified Order Execution]] · [link](https://arxiv.org/abs/2612.03266) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_AMSAgent_An_End-to-End_Framewo|AMSAgent: An End-to-End Framework for Blood-Culture Review and Antimicrobial Stewardship]] · [link](https://arxiv.org/abs/2612.03028) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_CareHarness_A_Biopsychosocial_|CareHarness: A Biopsychosocial Clinical Reasoning Harness for Longitudinal Healthcare Agents]] · [link](https://arxiv.org/abs/2612.03330) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_AdaOPD_Mitigating_Language-Sty|AdaOPD: Mitigating Language-Style Gap in On-Policy Distillation for Medical VLM Post-Training]] · [link](https://arxiv.org/abs/2612.02892) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_Pessimistic_Process_Supervisio|Pessimistic Process Supervision for Medical Reasoning]] · [link](https://arxiv.org/abs/2612.04036) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_Language_models_as_blind_estim|Language models as blind estimators of real-world health data]] · [link](https://arxiv.org/abs/2612.02538) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-01_radar_Multi-agent_LLM_consultation_i|Multi-agent LLM consultation increases agreement but weakens it as a deferral signal in medical question answering]] · [link](https://arxiv.org/abs/2611.35773) · 📅 Tue, 01 Dec 2026 00:00:00 -0500
- [[2026-12-01_radar_An_agentic_system_for_automate|An agentic system for automated evidence-grounded echocardiography interpretation]] · [link](https://arxiv.org/abs/2611.35311) · 📅 Tue, 01 Dec 2026 00:00:00 -0500
- [[2026-11-28_radar_Mitigating_Hallucinations_in_M|Mitigating Hallucinations in Medical Question Answering on ESC Cardiology Guidelines: Evaluation and Retrieval Optimization]] · [link](https://arxiv.org/abs/2611.34427) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-11-28_radar_MedSkill-E2_Evaluating_and_Evo|MedSkill-E$^{2}$: Evaluating and Evolving Skills for Medical Agents]] · [link](https://arxiv.org/abs/2611.34250) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-11-28_radar_EGSE_Evidence-Grounded_Skill_E|EGSE: Evidence-Grounded Skill Evolution for Medical Reasoning Agents]] · [link](https://arxiv.org/abs/2611.33909) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-11-28_radar_EATS_Scaling_Tool-Use_Experien|EATS: Scaling Tool-Use Experience for Medical Reasoning Agents]] · [link](https://arxiv.org/abs/2611.33897) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_PatientFlowSynth_Evaluating_FH|PatientFlowSynth: Evaluating FHIR Agents with Matched Patient Charts]] · [link](https://arxiv.org/abs/2611.31521) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Confidence-Based_Adaptive_Retr|Confidence-Based Adaptive Retrieval Fails Where It Matters Most: A Paradox in Biomedical Question Answering]] · [link](https://arxiv.org/abs/2611.33210) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-24_radar_MedicalRSI_Medical_Recursive_S|MedicalRSI: Medical Recursive Self-Improving Agents via Clinical Model-Harness Co-Evolution]] · [link](https://arxiv.org/abs/2611.26806) · 📅 Mon, 23 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_What_the_model_knows_but_does_|What the model knows but does not say: monitoring medical LLMs through verbalized thoughts]] · [link](https://arxiv.org/abs/2611.24994) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_No-Harm-Jury_A_Jury-Based_Mult|No-Harm-Jury A Jury-Based Multi-Dimensional Harm Evaluation Framework for Medical AI Responses]] · [link](https://arxiv.org/abs/2611.24972) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_MedPsy_State-of-the-Art_Small_|MedPsy: State-of-the-Art Small Medical Language Models for Efficient Edge Deployment]] · [link](https://arxiv.org/abs/2611.02011) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Auditable_Clinical_Support_wit|Auditable Clinical Support with Decision Agents]] · [link](https://arxiv.org/abs/2611.23700) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_A_System_1_Decision_Model_for_|A System 1 Decision Model for Medical Multiple-Choice Questions Built on Frozen Language Models]] · [link](https://arxiv.org/abs/2611.23832) · 📅 Fri, 20 Nov 2026 00:00:00 -0500

## Liên quan
- [[Radar — Rủi ro LLM Y tế từ bỏ tư vấn an toàn trước áp lực của bệnh nhân]]
- [[Radar — Phương pháp trích xuất chứng cứ và tối ưu hóa LLM trong phân tích dữ liệu y tế]]
- [[Radar — Sự Bất ổn Phân loại Theo Dạng Diễn đạt Trong Phân luồng Y tế Bằng LLM]]
- [[Radar — Ứng dụng Mô hình Ngôn ngữ và Đánh giá AI trong Y tế]]