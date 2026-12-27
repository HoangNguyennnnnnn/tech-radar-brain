---
type: note
aliases:
- kiểm chứng hình thức
- Verus
- model checking
- neurosymbolic
- autoformalization
source_count: 10
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
updated: '2026-12-27'
---

# Kiểm chứng hình thức và bảo đảm có chứng minh cho hệ AI

> 🔬 Nghiên cứu · 10 nguồn · 🗓 🆕 Mới 2026-12-03

## Điểm chính

- LLM viết phần chứng minh: tác giả viết tay solver SDP bằng Rust rồi để Claude sinh toàn bộ chứng minh trong Verus [[2026-11-21_radar_Formally_Verified_Semidefinite|nguồn]]; agentic model checking cho phần mềm lớn không có đặc tả [[2026-11-27_radar_Agentic_Model_Checking|nguồn]].
- Kiểm chứng đầu ra của LLM: [[Radar — VLM cho video và suy luận không gian|suy luận không gian]] dạng đồ thị có kiểu (DATUM) [[2026-12-01_radar_DATUM_A_System_of_Syntactic_Ke|nguồn]]; hình thức hoá có kiểm điều kiện đủ và cần [[2026-11-27_radar_Safe_Autoformalization_Suffici|nguồn]]; chứng minh tương tác làm khung đánh giá [[2026-11-28_radar_Interactive_Proofs_as_a_Unifie|nguồn]].
- Bảo đảm cho hệ nơ-ron và agent: diễn giải trừu tượng nhanh cho DNN [[2026-11-27_radar_Fast_and_Scalable_Abstract_Int|nguồn]]; lớp neurosymbolic bảo đảm thoả ràng buộc mà vẫn mở rộng được (Casper) [[2026-11-27_radar_Casper_A_Projection-Based_Neur|nguồn]]; kiểm định phép dịch tool ẩn của agent (RefinementGuard) [[2026-11-21_radar_RefinementGuard_Counterexample|nguồn]]; tổng hợp GR(1) với mục tiêu LTL [[2026-11-21_radar_Scaling_GR1_Synthesis_via_a_Co|nguồn]].
- Ngữ nghĩa học hình thức trên trợ lý chứng minh (Formal Atlas) [[2026-11-21_radar_Formalizing_Formal_Semantics_T|nguồn]].

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Kiểm chứng hình thức và bảo đảm có chứng minh cho hệ AI (chi tiết)|Kiểm chứng hình thức và bảo đảm có chứng minh cho hệ AI — chi tiết]]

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

## Liên quan
- [[Radar — Kiểm chứng và độ tin cậy của AI]]
- [[Radar — AI Agent trong Suy luận Cấu trúc, Mã nguồn và Tối ưu hóa Thuật toán]]
- [[Radar — Phương pháp Verification of Thoughts kiểm chứng đầu ra LLM]]