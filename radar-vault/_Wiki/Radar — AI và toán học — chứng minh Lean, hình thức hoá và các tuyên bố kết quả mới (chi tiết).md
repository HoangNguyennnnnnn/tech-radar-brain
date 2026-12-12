---
source_count: 10
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
type: note
updated: 2026-12-04
---

# AI và toán học — chứng minh Lean, hình thức hoá và các tuyên bố kết quả mới — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — AI và toán học — chứng minh Lean, hình thức hoá và các tuyên bố kết quả mới]] · 10 nguồn · 🗓 2026-12-04

## Tổng hợp đầy đủ

Nhiều kết quả toán học gắn với AI được công bố cùng lúc, kèm các benchmark [[Radar — AI và toán học — chứng minh Lean, hình thức hoá và các tuyên bố kết quả mới|hình thức hoá]] bằng Lean.

- SkyLadder: giao thức nghiên cứu do agent dẫn dắt cho bài toán tìm kiếm chính xác, đạt cận dưới có chứng nhận là 25 cho tập Kochen–Specker trong R³. [[2026-12-01_radar_Climbing_the_SkyLadder_A_Certi|nguồn]]
- PatternMiner: khám phá toán học tự động bằng cách để LLM dẫn dắt huấn luyện và diễn giải các [[Radar — Ứng dụng LLM theo ngành — IoT, nhà thông minh, logistics, công nghiệp|mô hình nhỏ]]. [[2026-11-28_radar_PatternMiner_Automated_Mathema|nguồn]]
- AutoformBench: benchmark [[Radar — AI và toán học — chứng minh Lean, hình thức hoá và các tuyên bố kết quả mới|hình thức hoá]] Lean cho toán cao cấp — đòi tự xây định nghĩa và bổ đề trung gian nối kết quả với thư viện, không chỉ chứng minh định lý riêng lẻ. [[2026-11-28_radar_AutoformBench_A_Lean_Formaliza|nguồn]]
- Refactor chứng minh Lean 4 đã kiểm chứng bằng Codex CLI kết hợp Qwen chạy cục bộ: rút gọn mã nguồn và chi phí kiểm tra mà giữ nguyên định lý. [[2026-11-27_radar_Verified_Proof_Refactoring_wit|nguồn]]
- NL2AGBench: benchmark LLM tự động [[Radar — AI và toán học — chứng minh Lean, hình thức hoá và các tuyên bố kết quả mới|hình thức hoá]] bài toán hình học từ ngôn ngữ tự nhiên sang dạng của [[Radar — AI và toán học — chứng minh Lean, hình thức hoá và các tuyên bố kết quả mới|AlphaGeometry]]. [[2026-11-21_radar_NL2AGBench_Benchmarking_LLM_Au|nguồn]]
- Kho artifact nghiên cứu của Anthropic (không bảo trì) công bố bản ngắn hơn nhiều của chứng minh Lean 4 cho Giả thuyết Riemann và GRH với hàm L Dirichlet — dựa trên Mathlib, chỉ dùng 3 tiên đề chuẩn, theo chứng minh của Levent Alpöge làm cùng Claude. [[2026-11-26_radar_Much_shorter_version_of_GRH_Le|nguồn]]
- Bài (PDF trên GitHub) tuyên bố giả thuyết Hirsch dạng đa thức là sai. [[2026-11-26_radar_The_polynomial_Hirsch_conjectu|nguồn]]
- Bài (PDF trên GitHub) tuyên bố độ phức tạp nhân ma trận là Θ(n^2.25). [[2026-11-25_radar_Matrix_Multiplication_is_Θn225|nguồn]]
- Bản đồ tiến độ [[Radar — AI và toán học — chứng minh Lean, hình thức hoá và các tuyên bố kết quả mới|hình thức hoá]] bằng Lean một bản thảo toán học của Alessandro Masullo, đăng dưới dạng artifact Claude (168 điểm HN). [[2026-11-23_radar_Progress_map_for_the_Lean_form|nguồn]]

**🔄 Bổ sung 2026-12-04:**
1 bài arXiv (3/12) về kiểm tra bản [[Radar — AI và toán học — chứng minh Lean, hình thức hoá và các tuyên bố kết quả mới|hình thức hoá]] toán.

- Kiểm tra liên kết giữa [[Radar — AI và toán học — chứng minh Lean, hình thức hoá và các tuyên bố kết quả mới|văn bản toán]] ngôn ngữ tự nhiên và bản [[Radar — AI và toán học — chứng minh Lean, hình thức hoá và các tuyên bố kết quả mới|hình thức hoá]] (khôi phục cạnh đồ thị hai phía) khi [[Radar — AI và toán học — chứng minh Lean, hình thức hoá và các tuyên bố kết quả mới|hình thức hoá]] toán quy mô lớn [[2026-12-03_radar_Bipartite_Edge_Recovery_in_For|nguồn]]

## Nguồn (10)
- [[2026-12-03_radar_Bipartite_Edge_Recovery_in_For|Bipartite Edge Recovery in Formalized Mathematics]] · [link](https://arxiv.org/abs/2612.02458) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-01_radar_Climbing_the_SkyLadder_A_Certi|Climbing the SkyLadder: A Certified Lower Bound of 25 for Kochen-Specker Sets in $\mathbb{R}^3$]] · [link](https://arxiv.org/abs/2611.35799) · 📅 Tue, 01 Dec 2026 00:00:00 -0500
- [[2026-11-28_radar_PatternMiner_Automated_Mathema|PatternMiner: Automated Mathematical Discovery Through LLM-Guided Training and Interpretation of Small Models]] · [link](https://arxiv.org/abs/2611.33966) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-11-28_radar_AutoformBench_A_Lean_Formaliza|AutoformBench: A Lean Formalization Benchmark for Advanced Mathematics]] · [link](https://arxiv.org/abs/2611.33165) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Verified_Proof_Refactoring_wit|Verified Proof Refactoring with Codex and Qwen]] · [link](https://arxiv.org/abs/2611.31762) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_NL2AGBench_Benchmarking_LLM_Au|NL2AGBench: Benchmarking LLM Auto-Formalization for AlphaGeometry]] · [link](https://arxiv.org/abs/2608.28481) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-26_radar_Much_shorter_version_of_GRH_Le|Much shorter version of GRH Lean verification from Anthropic]] · [link](https://github.com/lsernau/grh-lean) · 📅 Wed, 25 Nov 2026 21:48:10 +0000
- [[2026-11-26_radar_The_polynomial_Hirsch_conjectu|The polynomial Hirsch conjecture is false [pdf]]] · [link](https://github.com/openai/math/blob/main/preprints/Superpolynomial-graph-diameter-of-simple-polytopes-November-24-2026/paper.pdf) · 📅 Wed, 25 Nov 2026 17:34:34 +0000
- [[2026-11-25_radar_Matrix_Multiplication_is_Θn225|Matrix Multiplication is Θ(n^2.25) [pdf]]] · [link](https://github.com/openai/math/blob/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/paper.pdf) · 📅 Wed, 25 Nov 2026 01:19:26 +0000
- [[2026-11-23_radar_Progress_map_for_the_Lean_form|Progress map for the Lean formalization of Alessandro Masullo's manuscript]] · [link](https://claude.ai/artifact/CtQyX8qfYAF822bgHJHHE3) · 📅 Sun, 22 Nov 2026 23:12:10 +0000