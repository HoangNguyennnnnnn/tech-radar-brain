---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-summary]
aliases: ["LLM y khoa", "agent lâm sàng", "ảo giác", "FHIR", "đánh giá tác hại"]
updated: 2026-12-03
status: draft
source_count: 14
---

# Agent và LLM y khoa — hỏi đáp, kỹ năng, an toàn và kiểm toán

> 🔬 Nghiên cứu · 14 nguồn · 🗓 🆕 Mới 2026-12-03

## Điểm chính

- Rủi ro đã được đo: RAG thích ứng theo độ tin cậy thất bại đúng ở câu quan trọng nhất trong y sinh [[2026-11-27_radar_Confidence-Based_Adaptive_Retr|nguồn]]; tham vấn đa agent tăng đồng thuận nhưng làm đồng thuận kém tin khi dùng để chuyển ca cho bác sĩ [[2026-12-01_radar_Multi-agent_LLM_consultation_i|nguồn]]; mô hình bị thao túng có thể trả lời bình thường — giám sát qua trạng thái nội bộ [[2026-11-21_radar_What_the_model_knows_but_does_|nguồn]].
- Lập luận khó kiểm toán: agent đạt độ chính xác ngang bác sĩ nhưng lập luận viết ra không luôn phản ánh yếu tố quyết định [[2026-11-21_radar_Auditable_Clinical_Support_wit|nguồn]]; đáp án đúng có thể che cách dùng tool sai [[2026-11-28_radar_EGSE_Evidence-Grounded_Skill_E|nguồn]].
- Kỹ năng và tool: 'có skill mà dùng không tới' (MedSkill-E²) [[2026-11-28_radar_MedSkill-E2_Evaluating_and_Evo|nguồn]]; mở rộng kinh nghiệm dùng tool y khoa (EATS) [[2026-11-28_radar_EATS_Scaling_Tool-Use_Experien|nguồn]]; agent tự cải thiện qua đồng tiến hoá mô hình–harness [[2026-11-24_radar_MedicalRSI_Medical_Recursive_S|nguồn]].
- Đánh giá và triển khai: 18.000 tác vụ agent FHIR [[2026-11-27_radar_PatientFlowSynth_Evaluating_FH|nguồn]]; bồi thẩm 5 mô hình chấm 7 chiều tác hại [[2026-11-21_radar_No-Harm-Jury_A_Jury-Based_Mult|nguồn]]; mô hình y khoa nhỏ cho thiết bị biên (MedPsy) [[2026-11-21_radar_MedPsy_State-of-the-Art_Small_|nguồn]]; agent đọc siêu âm tim [[2026-12-01_radar_An_agentic_system_for_automate|nguồn]]; giảm ảo giác theo hướng dẫn tim mạch ESC [[2026-11-28_radar_Mitigating_Hallucinations_in_M|nguồn]].

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Agent và LLM y khoa — hỏi đáp, kỹ năng, an toàn và kiểm toán (chi tiết)|Agent và LLM y khoa — hỏi đáp, kỹ năng, an toàn và kiểm toán — chi tiết]]

## Nguồn (14)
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
