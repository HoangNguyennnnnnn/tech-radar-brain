---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-07-19
status: draft
source_count: 8
---

# Đánh giá, Benchmark và Đo lường Năng lực LLM/MLLM — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Đánh giá, Benchmark và Đo lường Năng lực LLM-MLLM]] · 8 nguồn · 🗓 2026-07-19

## Tổng hợp đầy đủ

- **Nghịch lý của sự đơn giản (Simplicity Paradox)**: Một nghiên cứu thực nghiệm trên 8 kỹ thuật prompt, 10 bộ dữ liệu MCQA và 27 cấu hình mô hình cho thấy prompt cơ bản liên tục đánh bại các kỹ thuật suy luận phức tạp (như Self-Analogical, vốn có thể làm giảm hiệu suất tới 31%). Chỉ có kỹ thuật CoT-Expert và CoT-Inductive mang lại mức tăng nhỏ khoảng 3%. Qwen3-30B-A3B-Thinking-2507 dẫn đầu bảng xếp hạng Elo trong nghiên cứu này.
- **Độ kém ổn định dưới áp lực (JKP)**: Khung JKP thử nghiệm các VLM qua 10 lượt đối thoại thách thức. Kết quả cho thấy các mô hình thường xuyên thay đổi câu trả lời (lật mặt). Qwen3-VL-30B đạt độ chính xác cuối cùng cao nhất nhưng dễ tin vào những điều sai trái khi bị phản bác trực tiếp; Gemini 2.5 Pro tương đối ổn định nhưng tốn token; GPT-4o là mô hình dễ vỡ và dao động nhất.
- **Đọc hiểu trực quan hóa khoa học (SciVis)**: Đánh giá 6 MLLM trên 49 mục trực quan hóa khoa học cho thấy Gemini là mô hình mạnh nhất, vượt qua mức trung bình của 485 người tham gia. Tuy nhiên, các mô hình vẫn gặp khó khăn với các biểu đồ dựa trên kết cấu (texture-based), tích hợp thông tin và ước lượng định lượng mịn.
- **Độ tin cậy của IRT**: Nghiên cứu chỉ ra các công cụ ước lượng IRT truyền thống (như MML, MCMC) không khả thi trong các cài đặt benchmark AI lớn, trong khi các công cụ ước lượng có khả năng mở rộng lại đưa ra kết quả không đáng tin cậy khi tập hợp mô hình nhỏ hoặc không phân phối chuẩn.
- **Các công cụ benchmark mới**:
  - *CFM-Bench*: Benchmark hợp nhất đa miền, đa nhiệm cho các Mô hình nền tảng kênh truyền vô tuyến (CFMs), cung cấp 6 cấu hình kênh truyền và 6 nhóm nhiệm vụ.
  - *Project Kaleidoscope*: Quy trình đánh giá AI thực tế cho các ứng dụng công cộng, kết hợp tạo test case dựa trên persona, rubric ngữ cảnh và đánh giá tự động có kiểm soát của con người.
  - *ChronoQG*: Benchmark đầu tiên có tính biểu đạt thời gian và giới hạn bước nhảy (hop-bounded) cho tác vụ tạo câu hỏi từ đồ thị tri thức thời gian (TKGQG).
  - *Dự đoán kiểu kiến trúc*: So sánh các VLM (GPT-4o, Claude 3.5 Sonnet, Gemini 2.0 Flash) với chuyên gia kỹ sư/kiến trúc sư qua ảnh Google Street View. VLM đạt độ chính xác ~70%, tập trung vào chỉ dấu trực quan trong khi con người chú trọng ngữ cảnh rộng hơn.

---

## Nguồn (8)
- [[2026-07-18_radar_Can_We_Trust_Item_Response_The|Can We Trust Item Response Theory for AI Evaluation?]] · [link](https://arxiv.org/abs/2607.15190) · 📅 Sat, 18 Jul 2026 00:00:00 -0400
- [[2026-07-18_radar_CFM-Bench_A_Unified_Multi-Doma|CFM-Bench: A Unified Multi-Domain, Multi-Task Benchmark for Channel Foundation Models]] · [link](https://arxiv.org/abs/2607.14975) · 📅 Sat, 18 Jul 2026 00:00:00 -0400
- [[2026-07-18_radar_Simplicity_Paradox_Debunking_m|Simplicity Paradox: Debunking myths about prompting and datasets for LLM evaluation]] · [link](https://arxiv.org/abs/2607.14109) · 📅 Sat, 18 Jul 2026 00:00:00 -0400
- [[2026-07-18_radar_Project_Kaleidoscope_Contextua|Project Kaleidoscope: Contextual, Human-Aligned Evaluation for Real-World AI Applications]] · [link](https://arxiv.org/abs/2607.14673) · 📅 Sat, 18 Jul 2026 00:00:00 -0400
- [[2026-07-18_radar_Just_Keep_Prompting_Evaluating|Just Keep Prompting: Evaluating Repetitive Socratic Prompting in VLMs]] · [link](https://arxiv.org/abs/2607.14099) · 📅 Sat, 18 Jul 2026 00:00:00 -0400
- [[2026-07-18_radar_Benchmarking_Multimodal_Large_|Benchmarking Multimodal Large Language Models for Scientific Visualization Literacy]] · [link](https://arxiv.org/abs/2607.15176) · 📅 Sat, 18 Jul 2026 00:00:00 -0400
- [[2026-07-18_radar_ChronoQG_Towards_a_Temporally_|ChronoQG: Towards a Temporally Expressive and Hop-Bounded Benchmark for Temporal Knowledge Graph Question Generation]] · [link](https://arxiv.org/abs/2607.14770) · 📅 Sat, 18 Jul 2026 00:00:00 -0400
- [[2026-07-18_radar_AI_vs_Human_Expert_Reasoning_A|AI vs Human Expert Reasoning: Assessing Agreements in Building Typology Predictions based on Street View Imagery]] · [link](https://arxiv.org/abs/2607.14756) · 📅 Sat, 18 Jul 2026 00:00:00 -0400
