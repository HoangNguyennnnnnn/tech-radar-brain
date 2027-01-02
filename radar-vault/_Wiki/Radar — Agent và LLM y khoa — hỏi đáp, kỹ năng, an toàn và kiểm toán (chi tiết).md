---
source_count: 20
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-detail
type: note
updated: '2026-12-20'
---

# Agent và LLM y khoa — hỏi đáp, kỹ năng, an toàn và kiểm toán — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Agent và LLM y khoa — hỏi đáp, kỹ năng, an toàn và kiểm toán]] · 20 nguồn · 🗓 2026-12-04

## Tổng hợp đầy đủ

14 bài arXiv về agent và mô hình ngôn ngữ trong [[Radar — Rủi ro LLM Y tế từ bỏ tư vấn an toàn trước áp lực của bệnh nhân|y khoa]].

- Tham vấn đa agent LLM trong hỏi đáp [[Radar — Rủi ro LLM Y tế từ bỏ tư vấn an toàn trước áp lực của bệnh nhân|y khoa]] làm tăng mức đồng thuận, nhưng lại làm đồng thuận kém tin cậy khi dùng làm tín hiệu chuyển ca cho bác sĩ. [[2026-12-01_radar_Multi-agent_LLM_consultation_i|nguồn]]
- Hệ agent tự động diễn giải [[Radar — AI đọc ảnh CT, MRI, siêu âm — tổn thương nhỏ, ca cấp cứu, tái tạo ảnh|siêu âm]] tim dựa trên bằng chứng — mỗi ca gồm hơn trăm video, việc đọc đòi hỏi nhiều năm kinh nghiệm. [[2026-12-01_radar_An_agentic_system_for_automate|nguồn]]
- Giảm ảo giác trong hỏi đáp [[Radar — Rủi ro LLM Y tế từ bỏ tư vấn an toàn trước áp lực của bệnh nhân|y khoa]] theo hướng dẫn tim mạch ESC: các pipeline kiểm–sửa thường coi kết luận của bộ kiểm là đúng — giả định hiếm được kiểm tra; bài đánh giá lại và tối ưu khâu truy xuất. [[2026-11-28_radar_Mitigating_Hallucinations_in_M|nguồn]]
- MedSkill-E²: đánh giá và [[Radar — Agent tự cải thiện — tiến hoá harness và thiết kế agent tự động|tiến hoá]] kỹ năng cho agent y khoa — agent có skill ghi rõ quy trình vẫn không áp dụng đúng khi tự chạy ('có skill mà dùng không tới'). [[2026-11-28_radar_MedSkill-E2_Evaluating_and_Evo|nguồn]]
- EGSE: tiến hoá kỹ năng dựa trên bằng chứng cho agent suy luận y khoa — đáp án đúng vẫn có thể che lập luận hay cách dùng tool sai. [[2026-11-28_radar_EGSE_Evidence-Grounded_Skill_E|nguồn]]
- EATS: mở rộng kinh nghiệm dùng tool cho agent suy luận [[Radar — Rủi ro LLM Y tế từ bỏ tư vấn an toàn trước áp lực của bệnh nhân|y khoa]] — LLM tổng quát ít được tiếp xúc với tool [[Radar — Rủi ro LLM Y tế từ bỏ tư vấn an toàn trước áp lực của bệnh nhân|y khoa]] chuyên biệt có đầu ra [[Radar — Phương pháp đánh giá AI — LLM-as-judge, mô phỏng người dùng, đánh giá thưa|bất định]]. [[2026-11-28_radar_EATS_Scaling_Tool-Use_Experien|nguồn]]
- PatientFlowSynth: 18.000 tác vụ đánh giá [[Radar — Agent tìm kiếm và deep research — huấn luyện, đánh giá, đa phương thức|agent tìm kiếm]] hồ sơ bệnh án [[Radar — Agent và LLM y khoa — hỏi đáp, kỹ năng, an toàn và kiểm toán|FHIR]] trên hồ sơ khớp cặp — xử lý bằng chứng thiếu hoặc mâu thuẫn, trường trạng thái làm đổi cách hiểu. [[2026-11-27_radar_PatientFlowSynth_Evaluating_FH|nguồn]]
- Nghịch lý trong hỏi đáp y sinh: RAG thích ứng theo độ tin cậy lại thất bại đúng ở các câu quan trọng nhất — câu trả lời sai nghe hợp lý vẫn là [[Radar — Quản trị và an toàn AI|rủi ro]] lâm sàng. [[2026-11-27_radar_Confidence-Based_Adaptive_Retr|nguồn]]
- MedicalRSI: agent [[Radar — Rủi ro LLM Y tế từ bỏ tư vấn an toàn trước áp lực của bệnh nhân|y khoa]] [[Radar — Agent tự cải thiện — tiến hoá harness và thiết kế agent tự động|tự cải thiện đệ quy]] nhờ đồng [[Radar — Agent tự cải thiện — tiến hoá harness và thiết kế agent tự động|tiến hoá]] mô hình và [[Radar — Agent tự cải thiện — tiến hoá harness và thiết kế agent tự động|harness]] lâm sàng — agent cố định sau triển khai lặp lại cùng loại lỗi trên nhiều bệnh nhân. [[2026-11-24_radar_MedicalRSI_Medical_Recursive_S|nguồn]]
- Điều mô hình biết mà không nói: giám sát [[Radar — Agent và LLM y khoa — hỏi đáp, kỹ năng, an toàn và kiểm toán|LLM y khoa]] qua trạng thái nội bộ được diễn đạt thành lời — mô hình bị thao túng có thể trả lời trông hoàn toàn bình thường. [[2026-11-21_radar_What_the_model_knows_but_does_|nguồn]]
- No-Harm-Jury: khung đánh giá tự động tác hại của câu trả lời y tế do AI viết theo 7 chiều, dùng 'bồi thẩm đoàn' 5 mô hình ngôn ngữ độc lập. [[2026-11-21_radar_No-Harm-Jury_A_Jury-Based_Mult|nguồn]]
- MedPsy: mô hình ngôn ngữ y khoa nhỏ đạt mức tiên tiến để triển khai [[Radar — Riêng tư trong AI — unlearning, rò rỉ của agent, suy luận trên dữ liệu mã hoá|riêng tư]] trên thiết bị biên. [[2026-11-21_radar_MedPsy_State-of-the-Art_Small_|nguồn]]
- Hỗ trợ lâm sàng [[Radar — Công bằng, thiên kiến và kiểm duyệt nội dung bằng AI|kiểm toán]] được bằng decision agent — agent văn bản tự do đạt độ chính xác chẩn đoán ngang bác sĩ, nhưng lập luận viết ra không luôn phản ánh yếu tố thật sự quyết định. [[2026-11-21_radar_Auditable_Clinical_Support_wit|nguồn]]
- Mô hình quyết định 'System 1' cho câu hỏi trắc nghiệm [[Radar — Rủi ro LLM Y tế từ bỏ tư vấn an toàn trước áp lực của bệnh nhân|y khoa]] trên LLM đóng băng: một lượt, hai đầu nhỏ huấn luyện đặt câu hỏi và phương án vào cùng không gian. [[2026-11-21_radar_A_System_1_Decision_Model_for_|nguồn]]

**🔄 Bổ sung 2026-12-04:**
6 bài arXiv (3/12) về agent và [[Radar — Agent và LLM y khoa — hỏi đáp, kỹ năng, an toàn và kiểm toán|LLM y khoa]]: benchmark sát thực tế, quy trình lâm sàng, huấn luyện và độ chính xác số liệu.

- DoctorGym: benchmark lâm sàng chạy được (19.297 ca, 10 nhánh, 3 giao diện bệnh án điện tử); mô hình hàng đầu đạt 227–228/228 khi có sẵn xét nghiệm nhưng còn 107–203/228 khi phải tự chọn xét nghiệm đầu tiên [[2026-12-03_radar_DoctorGym_Beyond_Complete-Char|nguồn]]
- [[Radar — Agent và LLM y khoa — hỏi đáp, kỹ năng, an toàn và kiểm toán|AMSAgent]]: khung agent trọn quy trình đọc kết quả cấy máu dương tính và tư vấn dùng [[Radar — Agent và LLM y khoa — hỏi đáp, kỹ năng, an toàn và kiểm toán|kháng sinh]], theo đặc tả 24 bước, xuất báo cáo lâm sàng có giao diện cho bác sĩ duyệt [[2026-12-03_radar_AMSAgent_An_End-to-End_Framewo|nguồn]]
- [[Radar — Agent và LLM y khoa — hỏi đáp, kỹ năng, an toàn và kiểm toán|CareHarness]]: khung suy luận lâm sàng sinh–tâm–xã hội cho agent chăm sóc sức khoẻ cá nhân, phân tích hồ sơ sức khoẻ theo thời gian [[2026-12-03_radar_CareHarness_A_Biopsychosocial_|nguồn]]
- AdaOPD: giảm lệch văn phong khi chưng cất on-policy các VLM y khoa chuyên gia (viết báo cáo X-quang, hỏi đáp ảnh) sang một mô hình gọn [[2026-12-03_radar_AdaOPD_Mitigating_Language-Sty|nguồn]]
- Mô hình thưởng quy trình 'bi quan' cho suy luận y khoa: phân biệt bước đúng, bước sai và lỗi thừa hưởng từ bước trước, đoán nguồn lỗi để chặn sớm [[2026-12-03_radar_Pessimistic_Process_Supervisio|nguồn]]
- 19 cấu hình mô hình hiện hành trả lời 150 câu hỏi định lượng về số liệu y tế chưa công bố (NHANES, MIMIC-IV, All of Us): tốt nhất ước tính lệch dưới 10% ở 49% câu; sai số có hệ thống và giống nhau giữa các hãng [[2026-12-03_radar_Language_models_as_blind_estim|nguồn]]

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
- [[Radar — Phương pháp trích xuất chứng cứ và tối ưu hóa LLM trong phân tích dữ liệu y tế]]
- [[Radar — Ứng dụng Mô hình Ngôn ngữ và Đánh giá AI trong Y tế]]