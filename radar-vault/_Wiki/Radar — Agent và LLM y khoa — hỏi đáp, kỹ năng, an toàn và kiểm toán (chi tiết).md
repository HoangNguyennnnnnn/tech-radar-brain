---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-12-03
status: draft
source_count: 14
---

# Agent và LLM y khoa — hỏi đáp, kỹ năng, an toàn và kiểm toán — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Agent và LLM y khoa — hỏi đáp, kỹ năng, an toàn và kiểm toán]] · 14 nguồn · 🗓 2026-12-03

## Tổng hợp đầy đủ

14 bài arXiv về agent và mô hình ngôn ngữ trong y khoa.

- Tham vấn đa agent LLM trong hỏi đáp y khoa làm tăng mức đồng thuận, nhưng lại làm đồng thuận kém tin cậy khi dùng làm tín hiệu chuyển ca cho bác sĩ. [[2026-12-01_radar_Multi-agent_LLM_consultation_i|nguồn]]
- Hệ agent tự động diễn giải siêu âm tim dựa trên bằng chứng — mỗi ca gồm hơn trăm video, việc đọc đòi hỏi nhiều năm kinh nghiệm. [[2026-12-01_radar_An_agentic_system_for_automate|nguồn]]
- Giảm ảo giác trong hỏi đáp y khoa theo hướng dẫn tim mạch ESC: các pipeline kiểm–sửa thường coi kết luận của bộ kiểm là đúng — giả định hiếm được kiểm tra; bài đánh giá lại và tối ưu khâu truy xuất. [[2026-11-28_radar_Mitigating_Hallucinations_in_M|nguồn]]
- MedSkill-E²: đánh giá và tiến hoá kỹ năng cho agent y khoa — agent có skill ghi rõ quy trình vẫn không áp dụng đúng khi tự chạy ('có skill mà dùng không tới'). [[2026-11-28_radar_MedSkill-E2_Evaluating_and_Evo|nguồn]]
- EGSE: tiến hoá kỹ năng dựa trên bằng chứng cho agent suy luận y khoa — đáp án đúng vẫn có thể che lập luận hay cách dùng tool sai. [[2026-11-28_radar_EGSE_Evidence-Grounded_Skill_E|nguồn]]
- EATS: mở rộng kinh nghiệm dùng tool cho agent suy luận y khoa — LLM tổng quát ít được tiếp xúc với tool y khoa chuyên biệt có đầu ra bất định. [[2026-11-28_radar_EATS_Scaling_Tool-Use_Experien|nguồn]]
- PatientFlowSynth: 18.000 tác vụ đánh giá agent tìm kiếm hồ sơ bệnh án FHIR trên hồ sơ khớp cặp — xử lý bằng chứng thiếu hoặc mâu thuẫn, trường trạng thái làm đổi cách hiểu. [[2026-11-27_radar_PatientFlowSynth_Evaluating_FH|nguồn]]
- Nghịch lý trong hỏi đáp y sinh: RAG thích ứng theo độ tin cậy lại thất bại đúng ở các câu quan trọng nhất — câu trả lời sai nghe hợp lý vẫn là rủi ro lâm sàng. [[2026-11-27_radar_Confidence-Based_Adaptive_Retr|nguồn]]
- MedicalRSI: agent y khoa tự cải thiện đệ quy nhờ đồng tiến hoá mô hình và harness lâm sàng — agent cố định sau triển khai lặp lại cùng loại lỗi trên nhiều bệnh nhân. [[2026-11-24_radar_MedicalRSI_Medical_Recursive_S|nguồn]]
- Điều mô hình biết mà không nói: giám sát LLM y khoa qua trạng thái nội bộ được diễn đạt thành lời — mô hình bị thao túng có thể trả lời trông hoàn toàn bình thường. [[2026-11-21_radar_What_the_model_knows_but_does_|nguồn]]
- No-Harm-Jury: khung đánh giá tự động tác hại của câu trả lời y tế do AI viết theo 7 chiều, dùng 'bồi thẩm đoàn' 5 mô hình ngôn ngữ độc lập. [[2026-11-21_radar_No-Harm-Jury_A_Jury-Based_Mult|nguồn]]
- MedPsy: mô hình ngôn ngữ y khoa nhỏ đạt mức tiên tiến để triển khai riêng tư trên thiết bị biên. [[2026-11-21_radar_MedPsy_State-of-the-Art_Small_|nguồn]]
- Hỗ trợ lâm sàng kiểm toán được bằng decision agent — agent văn bản tự do đạt độ chính xác chẩn đoán ngang bác sĩ, nhưng lập luận viết ra không luôn phản ánh yếu tố thật sự quyết định. [[2026-11-21_radar_Auditable_Clinical_Support_wit|nguồn]]
- Mô hình quyết định 'System 1' cho câu hỏi trắc nghiệm y khoa trên LLM đóng băng: một lượt, hai đầu nhỏ huấn luyện đặt câu hỏi và phương án vào cùng không gian. [[2026-11-21_radar_A_System_1_Decision_Model_for_|nguồn]]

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
