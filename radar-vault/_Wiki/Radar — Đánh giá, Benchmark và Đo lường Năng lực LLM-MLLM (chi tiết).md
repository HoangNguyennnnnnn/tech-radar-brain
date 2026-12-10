---
source_count: 9
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: '2026-07-22'
---

# Đánh giá, Benchmark và Đo lường Năng lực LLM/MLLM — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Đánh giá, Benchmark và Đo lường Năng lực LLM-MLLM]] · 9 nguồn · 🗓 2026-07-20

## Tổng hợp đầy đủ

Dưới đây là bản cập nhật tích hợp toàn bộ thông tin cũ và mới theo đúng các yêu cầu:

- **Nghịch lý của sự đơn giản ([[Radar — Đánh giá, Benchmark và Đo lường Năng lực LLM-MLLM|Simplicity Paradox]])**: Một nghiên cứu thực nghiệm thực hiện hơn 430.000 lần đánh giá trên 8 kỹ thuật prompt, 10 bộ dữ liệu trắc nghiệm (MCQA) và 27 cấu hình mô hình cho thấy prompt cơ bản liên tục đánh bại các kỹ thuật suy luận phức tạp (như Self-Analogical, vốn có thể làm giảm hiệu suất tới 31% / 31 điểm phần trăm). Chỉ có kỹ thuật CoT-Expert và CoT-Inductive mang lại mức tăng nhỏ khoảng 3% / 3 điểm phần trăm. Qwen3-30B-A3B-Thinking-2507 dẫn đầu bảng xếp hạng Elo trong nghiên cứu này.
- **Độ kém ổn định dưới áp lực (JKP - Just Keep Prompting)**: Khung JKP thử nghiệm khả năng chịu áp lực hội thoại của các VLM qua 10 lượt đối thoại/hỏi dồn dập (Socratic) thách thức. Kết quả cho thấy các mô hình thường xuyên thay đổi câu trả lời, lật ngược từ đúng thành sai (lật mặt). Qwen3-VL-30B đạt độ chính xác cuối cùng cao nhất nhưng dễ tin vào những điều/thông tin sai trái khi bị phản bác trực tiếp; Gemini 2.5 Pro hoạt động tương đối ổn định nhất nhưng tốn nhiều token; GPT-4o là mô hình dễ vỡ và dao động nhất.
- **Đọc hiểu trực quan hóa khoa học (SciVis / SciVis Literacy)**: Đánh giá khả năng đọc hiểu trực quan hóa khoa học của 6 mô hình MLLM trên 49 mục/câu hỏi tiêu chuẩn trực quan hóa khoa học cho thấy Gemini là mô hình mạnh nhất, đạt kết quả tốt nhất và vượt qua mức trung bình của 485 người tham gia thử nghiệm (đặc biệt xuất sắc trong các tác vụ minh họa khoa học và hiểu biết không gian). Tuy nhiên, các mô hình vẫn gặp khó khăn với các biểu đồ dựa trên kết cấu (texture-based), tích hợp thông tin và ước lượng định lượng mịn/chi tiết.
- **Độ tin cậy và hạn chế của [[Radar — Đánh giá, Benchmark và Đo lường Năng lực LLM-MLLM|IRT]] (Thuyết Ứng đáp Câu hỏi)**: Nghiên cứu giả lập 18.000 điều kiện trên 6 benchmark LLM phổ biến chỉ ra các công cụ ước lượng IRT truyền thống/cổ điển (như MML, MCMC) không khả thi/không thể mở rộng quy mô trong các cài đặt benchmark AI lớn (vốn có ít mô hình nhưng cực kỳ nhiều câu hỏi). Trong khi đó, các công cụ ước lượng có khả năng mở rộng lại đưa ra kết quả xếp hạng không đáng tin cậy khi tập hợp mô hình nhỏ hoặc không tuân theo phân phối chuẩn.
- **Các công cụ [[Radar — Đánh giá hiệu năng và Bảo mật cho AI Agent doanh nghiệp|benchmark]] mới**:
  - *[[Radar — Đánh giá, Benchmark và Đo lường Năng lực LLM-MLLM|CFM-Bench]]*: Bộ dữ liệu chuẩn hóa và [[Radar — Đánh giá hiệu năng và Bảo mật cho AI Agent doanh nghiệp|benchmark]] hợp nhất đa miền, đa nhiệm dành cho các [[Radar — Chuỗi thời gian và luồng dữ liệu — mô hình nền, drift, autoscaling|Mô hình Nền]] tảng Kênh truyền sóng vô tuyến (CFMs), cung cấp 6 cấu hình kênh truyền (từ mô phỏng 3GPP đến đo lường thực tế) và 6 nhóm nhiệm vụ.
  - *[[Radar — An toàn AI, Vượt rào và Khả năng Giải thích|MedFailBench]]*: Bộ [[Radar — Đánh giá hiệu năng và Bảo mật cho AI Agent doanh nghiệp|benchmark]] y tế mã nguồn mở (v0.2.1) do các bác sĩ xây dựng, phân loại lỗi của AI y tế theo 5 mức độ nghiêm trọng và các loại rào chắn an toàn bị vi phạm (như kê đơn sai liều từ xa, xuất viện không an toàn).
  - *[[Radar — Đánh giá, Benchmark và Đo lường Năng lực LLM-MLLM|Project Kaleidoscope]]*: Quy trình [[Radar — Khóa Học Đánh Giá Hệ Thống AI Do Google và Kaggle Tổ Chức|đánh giá AI]] thực tế cho các ứng dụng công cộng, liên kết việc tạo ca kiểm thử (test case) dựa trên chân dung người dùng (persona), các tiêu chí đánh giá (rubric) theo ngữ cảnh và cơ chế chấm điểm tự động được kiểm soát bởi con người.
  - *ChronoQG*: Benchmark đầu tiên có tính biểu đạt thời gian và giới hạn bước nhảy (hop-bounded) cho tác vụ tạo câu hỏi từ đồ thị tri thức thời gian (TKGQG).
  - *Dự đoán kiểu kiến trúc*: So sánh các VLM ([[Radar — OpenRouter tự động chuyển hướng endpoint GPT-4 và GPT-3.5 sang các mô hình mới|GPT-4o]], Claude 3.5 Sonnet, Gemini 2.0 Flash) với chuyên gia kỹ sư/kiến trúc sư qua ảnh Google Street View. VLM đạt độ chính xác ~70%, tập trung vào chỉ dấu trực quan trong khi con người chú trọng ngữ cảnh rộng hơn.

## Nguồn (9)
- [[2026-07-18_radar_Can_We_Trust_Item_Response_The|Can We Trust Item Response Theory for AI Evaluation?]] · [link](https://arxiv.org/abs/2607.15190) · 📅 Sat, 18 Jul 2026 00:00:00 -0400
- [[2026-07-18_radar_CFM-Bench_A_Unified_Multi-Doma|CFM-Bench: A Unified Multi-Domain, Multi-Task Benchmark for Channel Foundation Models]] · [link](https://arxiv.org/abs/2607.14975) · 📅 Sat, 18 Jul 2026 00:00:00 -0400
- [[2026-07-18_radar_Simplicity_Paradox_Debunking_m|Simplicity Paradox: Debunking myths about prompting and datasets for LLM evaluation]] · [link](https://arxiv.org/abs/2607.14109) · 📅 Sat, 18 Jul 2026 00:00:00 -0400
- [[2026-07-18_radar_Project_Kaleidoscope_Contextua|Project Kaleidoscope: Contextual, Human-Aligned Evaluation for Real-World AI Applications]] · [link](https://arxiv.org/abs/2607.14673) · 📅 Sat, 18 Jul 2026 00:00:00 -0400
- [[2026-07-18_radar_Just_Keep_Prompting_Evaluating|Just Keep Prompting: Evaluating Repetitive Socratic Prompting in VLMs]] · [link](https://arxiv.org/abs/2607.14099) · 📅 Sat, 18 Jul 2026 00:00:00 -0400
- [[2026-07-18_radar_MedFailBench_A_Clinician-Built|MedFailBench: A Clinician-Built Open-Source Benchmark for Medical AI Safety Boundary Inspection]] · [link](https://arxiv.org/abs/2607.15166) · 📅 Sat, 18 Jul 2026 00:00:00 -0400
- [[2026-07-18_radar_Benchmarking_Multimodal_Large_|Benchmarking Multimodal Large Language Models for Scientific Visualization Literacy]] · [link](https://arxiv.org/abs/2607.15176) · 📅 Sat, 18 Jul 2026 00:00:00 -0400
- [[2026-07-18_radar_ChronoQG_Towards_a_Temporally_|ChronoQG: Towards a Temporally Expressive and Hop-Bounded Benchmark for Temporal Knowledge Graph Question Generation]] · [link](https://arxiv.org/abs/2607.14770) · 📅 Sat, 18 Jul 2026 00:00:00 -0400
- [[2026-07-18_radar_AI_vs_Human_Expert_Reasoning_A|AI vs Human Expert Reasoning: Assessing Agreements in Building Typology Predictions based on Street View Imagery]] · [link](https://arxiv.org/abs/2607.14756) · 📅 Sat, 18 Jul 2026 00:00:00 -0400

## Liên quan
- [[Radar — Nghiên cứu Tối ưu hóa, Căn chỉnh & Đánh giá LLM]]