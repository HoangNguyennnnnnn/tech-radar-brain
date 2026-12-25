---
type: note
aliases:
- RLVR Overfitting
- RBioBench
- PhantomBench
- MergeReady-Bench
- Visual Grounding
- Latent Communication
source_count: 6
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-summary
updated: '2026-12-25'
---

# Hạn chế và sai số tồn tại trong đánh giá và thực thi của LLM

> ⚠️ Vấn đề · 6 nguồn · 🗓 🆕 Mới 2026-12-04

## Vấn đề

- Kỹ thuật Học tăng cường với phần thưởng xác minh được ([[Radar — Huấn luyện suy luận cho LLM — RLVR, phần thưởng từ giám khảo, suy luận tiềm ẩn|RLVR]]) khiến mô hình [[Radar — Huấn luyện suy luận cho LLM — RLVR, phần thưởng từ giám khảo, suy luận tiềm ẩn|suy luận toán]] học có xu hướng lặp lại đáp án của bài toán cũ thay vì giải toán mới bị biến đổi. · 🗓 2026-12-04
- Coding agent đạt tỷ lệ vượt qua bài kiểm tra (test-passing) cao nhưng tỷ lệ sẵn sàng hợp nhất mã nguồn (Merge-Ready) lại cực thấp và thường tạo ra lỗi ngầm (silent errors). · 🗓 2026-12-04
- Sự tập trung chú ý (attention localization) cải thiện không đồng nghĩa với việc VLM nâng cao khả năng căn chỉnh thị giác (visual grounding); giao tiếp ẩn (latent communication) giữa các LLM agent kém hiệu quả hơn giao tiếp bằng văn bản công khai. · 🗓 2026-12-04

## Điểm chính

- Trên MATH-Perturb, mô hình qua RLVR đưa ra đáp án của bài toán gốc cũ với tỷ lệ cao hơn 1.21 lần so với mô hình cơ sở, thể hiện hiện tượng "học vẹt".
- Benchmark RBioBench phát hiện 25% các lượt chạy sinh mã R y sinh không lỗi thực thi vẫn tạo ra kết quả phân tích sai lệch (silent errors).
- MergeReady-Bench cho thấy trong 900 lần thử nghiệm coding agent, 400 lần giải được bài toán nhưng chỉ có 172 lần đạt chuẩn Merge-Ready để đưa vào codebase thực tế.
- PhantomBench ghi nhận tỷ lệ ảo giác trung bình lên tới 86.7% khi yêu cầu các frontier LLM nhận diện các khái niệm/thực thể không tồn tại.
- Giao tiếp latent giữa các agent LLM thua kém giao tiếp văn bản công khai 11.81 điểm hiệu suất nhưng tiêu tốn băng thông gấp 12,700 lần.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Hạn chế và sai số tồn tại trong đánh giá và thực thi của LLM (chi tiết)|Hạn chế và sai số tồn tại trong đánh giá và thực thi của LLM — chi tiết]]

## Nguồn (6)
- [[2026-12-04_radar_RLVR_Makes_Old_Answers_More_Co|RLVR Makes Old Answers More Common on MATH-Perturb but Not on New Problems]] · [link](https://arxiv.org/abs/2612.03956) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_RBioBench_an_execution-based_b|RBioBench: an execution-based benchmark for biomedical R code generation]] · [link](https://arxiv.org/abs/2612.02482) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_PhantomBench_Benchmarking_the_|PhantomBench: Benchmarking the Non-existential Threat of Language Models]] · [link](https://arxiv.org/abs/2606.11105) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_MergeReady-Bench_Evaluating_an|MergeReady-Bench: Evaluating and Improving Coding Agents Beyond Test Passing]] · [link](https://arxiv.org/abs/2612.02506) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_Looking_Is_Not_Grounding_Bette|Looking Is Not Grounding: Better-Localized Attention Does Not Ensure Grounded VLM Behavior]] · [link](https://arxiv.org/abs/2612.03353) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_LatentCommBench_Benchmarking_a|LatentCommBench: Benchmarking and Diagnosing Latent Communication in Multi-Agent LLM Systems]] · [link](https://arxiv.org/abs/2612.03355) · 📅 Thu, 03 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Đánh giá, An toàn và Kiểm soát mô hình]]
- [[Radar — Độ lệch đánh giá của LLM trước câu hỏi chứa ngôn ngữ ẩn dụ]]
- [[Radar — Đánh giá khả năng suy luận vật lý của mô hình ngôn ngữ lớn]]
- [[Radar — Rủi ro An toàn, Học Ngầm và Lỗi Tối ưu hóa Căn chỉnh trong Mô hình Ngôn ngữ Lớn]]
- [[Radar — Bẫy hoàn thành sớm ở các mô hình ngôn ngữ gọi công cụ]]
- [[Radar — Đánh giá năng lực, độ tin cậy và các lỗ hổng của LLM-Agent]]
- [[Radar — Phương pháp đánh giá AI — LLM-as-judge, mô phỏng người dùng, đánh giá thưa]]
- [[Radar — Huấn luyện suy luận cho LLM — RLVR, phần thưởng từ giám khảo, suy luận tiềm ẩn]]
- [[Radar — Lỗ hổng an toàn và rủi ro hành vi trong LLM và AI Agent]]
- [[Radar — 3. Đánh giá, Kiểm định & Rủi ro AI]]