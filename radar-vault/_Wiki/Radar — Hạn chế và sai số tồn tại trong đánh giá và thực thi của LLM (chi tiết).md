---
source_count: 6
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-detail
type: note
updated: '2026-12-12'
---

# Hạn chế và sai số tồn tại trong đánh giá và thực thi của LLM — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Hạn chế và sai số tồn tại trong đánh giá và thực thi của LLM]] · 6 nguồn · 🗓 2026-12-04

## Tổng hợp đầy đủ

Nghiên cứu về RLVR trên tập dữ liệu toán MATH-Perturb chỉ ra rằng học tăng cường thưởng xác minh khiến mô hình thiên vị đáp án cũ đã ghi nhớ từ quá trình tiền huấn luyện thay vì phân tích yêu cầu mới của đề bài biến đổi. Tỷ lệ đưa ra đáp án cũ tăng lên (RLVR ratio 1.21), trong khi trên các đề bài mới viết hoàn toàn, tỷ lệ này giảm xuống 0.68.

Trong lĩnh vực lập trình chuyên biệt, RBioBench (296 tác vụ Bioconductor/Pharmaverse) phát hiện các agent sửa lỗi chạy được mã nhờ phản hồi thực thi (tăng tỷ lệ qua bài từ 55.4% lên 82.4%), nhưng 25% trong số đó vẫn ra kết quả phân tích sai ngầm định do gọi sai hàm hoặc tham số không tồn tại. Tương tự, MergeReady-Bench đánh giá agent trên 50 tác vụ GitHub thực tế cho thấy tỷ lệ mã đạt chuẩn Merge-Ready (đáp ứng tiêu chuẩn code review, bảo mật, báo cáo trung thực) chỉ đạt từ 11% đến 26%, không tương quan với chi phí suy luận của mô hình.

Đối với mô hình thị giác-ngôn ngữ (VLM), việc can thiệp ép bản đồ chú ý (attention map) khớp chính xác với vật thể (tăng gấp 12 lần) không làm tăng hiệu suất giải bài toán căn chỉnh thị giác, chứng minh chú ý thị giác tốt không đủ để kết luận mô hình hiểu hình ảnh. Trong hệ thống multi-agent, LatentCommBench chứng minh phương pháp truyền trạng thái ẩn (latent communication) thất bại trước giao tiếp văn bản đơn thuần ở cả môi trường chia sẻ đầu vào lẫn truyền bằng chứng [[Radar — Riêng tư trong AI — unlearning, rò rỉ của agent, suy luận trên dữ liệu mã hoá|riêng tư]].

---

## Nguồn (6)
- [[2026-12-04_radar_RLVR_Makes_Old_Answers_More_Co|RLVR Makes Old Answers More Common on MATH-Perturb but Not on New Problems]] · [link](https://arxiv.org/abs/2612.03956) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_RBioBench_an_execution-based_b|RBioBench: an execution-based benchmark for biomedical R code generation]] · [link](https://arxiv.org/abs/2612.02482) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_PhantomBench_Benchmarking_the_|PhantomBench: Benchmarking the Non-existential Threat of Language Models]] · [link](https://arxiv.org/abs/2606.11105) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_MergeReady-Bench_Evaluating_an|MergeReady-Bench: Evaluating and Improving Coding Agents Beyond Test Passing]] · [link](https://arxiv.org/abs/2612.02506) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_Looking_Is_Not_Grounding_Bette|Looking Is Not Grounding: Better-Localized Attention Does Not Ensure Grounded VLM Behavior]] · [link](https://arxiv.org/abs/2612.03353) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_LatentCommBench_Benchmarking_a|LatentCommBench: Benchmarking and Diagnosing Latent Communication in Multi-Agent LLM Systems]] · [link](https://arxiv.org/abs/2612.03355) · 📅 Thu, 03 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Tối ưu hóa LLM gia sư dựa trên mô hình phản hồi học sinh thực tế]]