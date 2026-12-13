---
source_count: 6
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: '2026-07-13'
---

# Nghiên cứu AI: Tác nhân Thông minh (Agents) & Đánh giá Đa phương thức — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Nghiên cứu AI- Tác nhân Thông minh (Agents) & Đánh giá Đa phương thức]] · 6 nguồn · 🗓 2026-07-12

## Tổng hợp đầy đủ

- **Đánh giá LLM trong tâm thần học**: Dự án MentalHospital mô phỏng quy trình lâm sàng S.O.A.P. đầy đủ bằng cách sử dụng các bệnh nhân chuẩn hóa được xây dựng từ 1.193 ca bệnh án điện tử (EHR) thuộc 76 chứng rối loạn tâm thần. Hệ thống đi kèm bộ đánh giá chuyên biệt MentalEval (đạt độ tương đồng 0,944 với chuyên gia). Kết quả thử nghiệm cho thấy LLM mạnh nhất vẫn kém các bác sĩ lâm sàng thực tế tới 37,28 điểm phần trăm về năng lực chuyên môn khách quan.
- **Tiến hóa nhân cách AI với AutoPersonas**: Các tác nhân AI dài hạn thường gặp lỗi "tự khóa" (self-locking) khiến hành vi bị lặp lại và suy thoái vào các môi trường quen thuộc. AutoPersonas giải quyết vấn đề này bằng cách tách biệt Sự kiện môi trường, Quan sát tích lũy và Trạng thái nhân vật trong vòng lặp OSO, cho phép nhân vật AI tiến hóa hành vi một cách tự nhiên và đa dạng hơn.
- **Tín hiệu nhận thức trong VLM**: Nghiên cứu phân tích entropy của chuỗi suy nghĩ (thinking chain entropy) trên các dòng mô hình như Qwen3-VL, GLM-4.1V và InternVL3. Kết quả cho thấy entropy của chuỗi suy nghĩ là chỉ dấu dự báo độ tin cậy tốt hơn so với entropy của token câu trả lời cuối cùng, đặc biệt là đối với các câu hỏi tự do hoặc các tác vụ suy luận phức tạp (như HallusionBench).
- **Tác nhân đa phương thức cấu trúc nhận thức**: Đề xuất kiến trúc tác nhân đa phương thức mới giúp giải quyết vấn đề bùng nổ token thị giác trong hội thoại dài bằng cách đưa thông tin hình ảnh vào Bộ nhớ Thị giác Phân đoạn (Episodic Visual Memory) và truy xuất có chọn lọc. Tác nhân 8B đạt độ chính xác truy xuất 91,4% trong các phiên hội thoại 20 lượt, vượt qua các mô hình 32B và giảm gần một nửa thời gian suy luận.
- **Đánh giá dinh dưỡng với OmniFood-Bench**: Bộ [[Radar — Đánh giá hiệu năng và Bảo mật cho AI Agent doanh nghiệp|benchmark]] này chỉ ra "Khoảng cách Ngữ nghĩa - Vật lý" của các [[Radar — Đánh giá, Benchmark và Đo lường Năng lực LLM-MLLM|VLM]] hiện nay: dù nhận diện tên món ăn rất tốt, các mô hình thất bại nghiêm trọng trong việc ước tính khối lượng thực phẩm và thường xuyên ảo tưởng ra các lời khuyên y tế nguy hiểm cho người dùng có bệnh lý nền.
- **SolarChain-Eval**: Đề xuất môi trường thử nghiệm ràng buộc vật lý để đánh giá các tác nhân kinh tế trong thị trường năng lượng phi tập trung, tích hợp lớp LLM Planner/Auditor để giám sát và điều chỉnh các hành vi giao dịch [[Radar — Quản trị và an toàn AI|rủi ro]] cao hoặc vi phạm quy tắc an toàn vật lý của lưới điện.

## Nguồn (6)
- [[2026-07-11_radar_MentalHospital_A_Virtual_Envir|MentalHospital: A Virtual Environment for Evaluating Psychiatric Clinical Encounters]] · [link](https://arxiv.org/abs/2607.08257) · 📅 Fri, 10 Jul 2026 00:00:00 -0400
- [[2026-07-11_radar_AutoPersonas_A_Multi-Timescale|AutoPersonas: A Multi-Timescale Loop Engine for Open-Ended Persona Evolution]] · [link](https://arxiv.org/abs/2607.08252) · 📅 Fri, 10 Jul 2026 00:00:00 -0400
- [[2026-07-11_radar_When_Thinking_Hurts_Epistemic_|When Thinking Hurts: Epistemic Signals in the Reasoning Chains of Visual Language Models]] · [link](https://arxiv.org/abs/2607.08059) · 📅 Fri, 10 Jul 2026 00:00:00 -0400
- [[2026-07-11_radar_Cognitive-structured_Multimoda|Cognitive-structured Multimodal Agent for Multimodal Understanding, Generation, and Editing]] · [link](https://arxiv.org/abs/2607.08497) · 📅 Fri, 10 Jul 2026 00:00:00 -0400
- [[2026-07-11_radar_OmniFood-Bench_Evaluating_VLMs|OmniFood-Bench: Evaluating VLMs for Nutrient Reasoning and Personalized Health Advice]] · [link](https://arxiv.org/abs/2607.08423) · 📅 Fri, 10 Jul 2026 00:00:00 -0400
- [[2026-07-11_radar_SolarChain-Eval_A_Physics-Cons|SolarChain-Eval: A Physics-Constrained Benchmark for Trustworthy Economic Agents in Decentralized Energy Markets]] · [link](https://arxiv.org/abs/2607.08681) · 📅 Fri, 10 Jul 2026 00:00:00 -0400

## Liên quan
- [[Radar — Nghiên cứu Khoa học và Kỹ thuật AI mới]]