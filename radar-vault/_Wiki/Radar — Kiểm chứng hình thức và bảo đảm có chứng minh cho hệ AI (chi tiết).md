---
source_count: 10
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-03
---

# Kiểm chứng hình thức và bảo đảm có chứng minh cho hệ AI — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Kiểm chứng hình thức và bảo đảm có chứng minh cho hệ AI]] · 10 nguồn · 🗓 2026-12-03

## Tổng hợp đầy đủ

10 bài arXiv về [[Radar — Kiểm chứng hình thức và bảo đảm có chứng minh cho hệ AI|kiểm chứng hình thức]] có LLM tham gia và bảo đảm hình thức cho hệ AI.

- DATUM: [[Radar — Kiểm chứng hình thức và bảo đảm có chứng minh cho hệ AI|kiểm chứng hình thức]] [[Radar — VLM cho video và suy luận không gian|suy luận không gian]] của LLM dưới dạng đồ thị có kiểu (nhân cú pháp + vỏ ngữ nghĩa), tương tự vai trò của Lean với chứng minh toán. [[2026-12-01_radar_DATUM_A_System_of_Syntactic_Ke|nguồn]]
- Dùng chứng minh tương tác (interactive proofs) làm khung thống nhất để đánh giá và tận dụng khả năng sinh chứng minh kiểm chứng được của agent LLM. [[2026-11-28_radar_Interactive_Proofs_as_a_Unifie|nguồn]]
- Tự động [[Radar — AI và toán học — chứng minh Lean, hình thức hoá và các tuyên bố kết quả mới|hình thức hoá]] an toàn: kiểm tra điều kiện đủ và cần bằng đồ thị kéo theo, vì đầu ra xác suất của LLM không có bảo đảm hình thức. [[2026-11-27_radar_Safe_Autoformalization_Suffici|nguồn]]
- Diễn giải trừu tượng nhanh và mở rộng được để chứng nhận thuộc tính của mạng nơ-ron sâu. [[2026-11-27_radar_Fast_and_Scalable_Abstract_Int|nguồn]]
- Casper: lớp neurosymbolic dựa trên phép chiếu, bảo đảm thoả ràng buộc chính xác mà vẫn mở rộng được — vốn phải đánh đổi giữa bảo đảm và quy mô. [[2026-11-27_radar_Casper_A_Projection-Based_Neur|nguồn]]
- Agentic [[Radar — Kiểm chứng hình thức và bảo đảm có chứng minh cho hệ AI|model checking]]: kiểm chứng phần mềm lớn bằng agent khi không có đặc tả hình thức và các giả định nằm ngầm ở nơi gọi hàm. [[2026-11-27_radar_Agentic_Model_Checking|nguồn]]
- Mở rộng tổng hợp GR(1) bằng khung tổ hợp cho điều khiển hệ sự kiện rời rạc với mục tiêu logic thời gian tuyến tính (LTL). [[2026-11-21_radar_Scaling_GR1_Synthesis_via_a_Co|nguồn]]
- RefinementGuard: kiểm định phép dịch có dẫn hướng phản ví dụ cho thực thi tool ẩn của agent — runtime hạ thao tác agent chọn thành đồ thị song song ẩn, có thể dịch sai ngữ nghĩa. [[2026-11-21_radar_RefinementGuard_Counterexample|nguồn]]
- Bộ giải quy hoạch nửa xác định (SDP) bậc nhất bằng Rust được [[Radar — Kiểm chứng hình thức và bảo đảm có chứng minh cho hệ AI|kiểm chứng hình thức]]: tác giả viết tay solver rồi để Claude sinh toàn bộ phần chứng minh trong Verus. [[2026-11-21_radar_Formally_Verified_Semidefinite|nguồn]]
- Formal Atlas: [[Radar — AI và toán học — chứng minh Lean, hình thức hoá và các tuyên bố kết quả mới|hình thức hoá]] ngữ nghĩa học hình thức bằng trợ lý chứng minh để kiểm dự đoán và so sánh các lý thuyết ngữ nghĩa. [[2026-11-21_radar_Formalizing_Formal_Semantics_T|nguồn]]

## Nguồn (10)
- [[2026-12-01_radar_DATUM_A_System_of_Syntactic_Ke|DATUM: A System of Syntactic Kernel and Semantic Wrapper for Trustworthy LLM Spatial Reasoning]] · [link](https://arxiv.org/abs/2611.35600) · 📅 Tue, 01 Dec 2026 00:00:00 -0500
- [[2026-11-28_radar_Interactive_Proofs_as_a_Unifie|Interactive Proofs as a Unified Framework for Evaluating and Leveraging Verifiable Proof Generation by LLM Agents]] · [link](https://arxiv.org/abs/2611.33676) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Safe_Autoformalization_Suffici|Safe Autoformalization: Sufficiency and Necessity with Entailment Graphs]] · [link](https://arxiv.org/abs/2611.31571) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Fast_and_Scalable_Abstract_Int|Fast and Scalable Abstract Interpretation for Deep Neural Networks]] · [link](https://arxiv.org/abs/2611.33259) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Casper_A_Projection-Based_Neur|Casper: A Projection-Based Neurosymbolic Layer for Scalable & Guaranteed Constraint Satisfaction]] · [link](https://arxiv.org/abs/2611.33527) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Agentic_Model_Checking|Agentic Model Checking]] · [link](https://arxiv.org/abs/2605.21434) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Scaling_GR1_Synthesis_via_a_Co|Scaling GR(1) Synthesis via a Compositional Framework for LTL Discrete Event Control]] · [link](https://arxiv.org/abs/2506.16557) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_RefinementGuard_Counterexample|RefinementGuard: Counterexample-Directed Semantic Qualification for Hidden Agent-Tool Execution]] · [link](https://arxiv.org/abs/2611.23611) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Formally_Verified_Semidefinite|Formally Verified Semidefinite Programming]] · [link](https://arxiv.org/abs/2611.25174) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Formalizing_Formal_Semantics_T|Formalizing Formal Semantics: The Formal Atlas]] · [link](https://arxiv.org/abs/2611.19509) · 📅 Fri, 20 Nov 2026 00:00:00 -0500