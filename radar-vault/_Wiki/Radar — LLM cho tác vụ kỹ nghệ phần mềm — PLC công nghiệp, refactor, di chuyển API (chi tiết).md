---
source_count: 12
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-04
---

# LLM cho tác vụ kỹ nghệ phần mềm — PLC công nghiệp, refactor, di chuyển API — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — LLM cho tác vụ kỹ nghệ phần mềm — PLC công nghiệp, refactor, di chuyển API]] · 12 nguồn · 🗓 2026-12-04

## Tổng hợp đầy đủ

10 bài arXiv về LLM cho các tác vụ kỹ nghệ phần mềm cụ thể.

- RepoEviAgent: tổng hợp quy mô lớn tác vụ hỏi đáp mức repository có bằng chứng, để huấn luyện và đánh giá agent kỹ thuật phần mềm. [[2026-11-27_radar_RepoEviAgent_Scalable_Synthesi|nguồn]]
- 'Đúng package, sai bộ điều khiển': [[Radar — Công bằng, thiên kiến và kiểm duyệt nội dung bằng AI|kiểm toán]] tĩnh lệch nhà cung cấp–giao thức trong code [[Radar — LLM cho tác vụ kỹ nghệ phần mềm — PLC công nghiệp, refactor, di chuyển API|PLC]] công nghiệp do LLM sinh — package có thật nhưng không hợp thiết bị đích. [[2026-11-27_radar_Real_Package_Wrong_Controller_|nguồn]]
- [[Radar — LLM cho tác vụ kỹ nghệ phần mềm — PLC công nghiệp, refactor, di chuyển API|Refactor]] mức phương thức cho code Rust bằng nhiều agent phối hợp, kiểm tra lại bằng chẩn đoán của compiler và test. [[2026-11-27_radar_Multi-Agent_Coordinated_Method|nguồn]]
- GhostAPI-V: đánh giá chẩn đoán đã được người kiểm cho việc sửa lỗi khi [[Radar — LLM cho tác vụ kỹ nghệ phần mềm — PLC công nghiệp, refactor, di chuyển API|di chuyển API]] nội bộ (nghĩa vụ biểu diễn bằng hợp đồng theo thời gian). [[2026-11-27_radar_GhostAPI-V_Evaluating_Audited_|nguồn]]
- DRAFT: dùng LLM soạn hồ sơ quyết định kiến trúc (ADR) — ADR hữu ích nhưng ít được dùng vì tốn công viết tay. [[2026-11-27_radar_DRAFT-ing_Architectural_Design|nguồn]]
- [[Radar — Sparse autoencoder và điều khiển mô hình qua đặc trưng nội bộ|Đặc trưng]] hoá xuyên tầng và chẩn đoán có AI hỗ trợ về hiệu năng khi chuyển code [[Radar — LLM cho tác vụ kỹ nghệ phần mềm — PLC công nghiệp, refactor, di chuyển API|C sang Rust]] (kiểm tra an toàn lúc chạy, tối ưu [[Radar — Ngôn ngữ Lập trình và Biên dịch|compiler]], vi kiến trúc). [[2026-11-27_radar_Cross-Layer_Characterization_a|nguồn]]
- Xây mô hình chỉnh sửa code inline hợp nhất cho GitHub Copilot — dự đoán lần sửa tiếp theo của lập trình viên, có thể ở con trỏ, dòng gần đó hay chỗ xa hơn. [[2026-11-27_radar_Building_a_Unified_Inline_Code|nguồn]]
- Trace2ST: khôi phục mã Structured Text của [[Radar — LLM cho tác vụ kỹ nghệ phần mềm — PLC công nghiệp, refactor, di chuyển API|PLC]] từ log vào/ra bằng LLM sinh rồi kiểm chứng — nhiều [[Radar — LLM cho tác vụ kỹ nghệ phần mềm — PLC công nghiệp, refactor, di chuyển API|PLC]] vận hành nhà máy điện, nhà máy quy trình đang chạy chương trình đã mất mã nguồn. [[2026-11-21_radar_Trace2ST_Recovering_PLC_Struct|nguồn]]
- [[Ontology (bản đồ khái niệm cho máy) và các biến thể|Bản thể học]] (ontology) về bảo trì phần mềm, thống nhất khái niệm và thuật ngữ cho giai đoạn dài và tốn kém nhất của vòng đời phần mềm. [[2026-11-21_radar_Ontology_of_Software_Maintenan|nguồn]]
- MetaphIR: phân tích khả năng áp dụng tối ưu peephole của LLVM ở quy mô cả kho mã, cân nhắc chi phí bảo trì và thời gian biên dịch của mỗi luật mới. [[2026-11-21_radar_MetaphIR_Corpus-Scale_Applicab|nguồn]]

**🔄 Bổ sung 2026-12-04:**
2 bài arXiv (3/12) đánh giá agent lập trình ở hạ tầng LLM và sửa giao diện web.

- [[Radar — LLM cho tác vụ kỹ nghệ phần mềm — PLC công nghiệp, refactor, di chuyển API|AscendInfraBench]]: 24 bài đánh giá coding agent làm kỹ thuật hạ tầng LLM trọn vòng đời trên [[Radar — LLM cho tác vụ kỹ nghệ phần mềm — PLC công nghiệp, refactor, di chuyển API|NPU Ascend]] [[2026-12-03_radar_AscendInfraBench_Benchmarking_|nguồn]]
- [[Radar — LLM cho tác vụ kỹ nghệ phần mềm — PLC công nghiệp, refactor, di chuyển API|UI-Redline-bench]]: đánh giá VLM sửa code giao diện web theo các dấu '[[Radar — LLM cho tác vụ kỹ nghệ phần mềm — PLC công nghiệp, refactor, di chuyển API|redline]]' vẽ tay, tức ký hiệu thị giác phi ngôn ngữ [[2026-12-03_radar_UI-Redline-bench_A_Benchmark_f|nguồn]]

## Nguồn (12)
- [[2026-12-03_radar_AscendInfraBench_Benchmarking_|AscendInfraBench: Benchmarking Coding Agents for Full-Lifecycle LLM Infrastructure Engineering on Ascend NPUs]] · [link](https://arxiv.org/abs/2612.03065) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_UI-Redline-bench_A_Benchmark_f|UI-Redline-bench: A Benchmark for Web UI Code Modification based on Redline Instructions]] · [link](https://arxiv.org/abs/2612.03171) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-11-27_radar_RepoEviAgent_Scalable_Synthesi|RepoEviAgent: Scalable Synthesis of Evidence-Grounded Repository-Level Question Answering Tasks]] · [link](https://arxiv.org/abs/2611.31873) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Real_Package_Wrong_Controller_|Real Package, Wrong Controller: Static Auditing of Vendor--Protocol Mismatches in LLM-Generated PLC Code]] · [link](https://arxiv.org/abs/2611.33227) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Multi-Agent_Coordinated_Method|Multi-Agent Coordinated Method-Level Refactoring of Rust Code]] · [link](https://arxiv.org/abs/2611.29321) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_GhostAPI-V_Evaluating_Audited_|GhostAPI-V: Evaluating Audited Diagnostics for Internal API Migration Repair]] · [link](https://arxiv.org/abs/2611.33396) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_DRAFT-ing_Architectural_Design|DRAFT-ing Architectural Design Decisions using LLMs]] · [link](https://arxiv.org/abs/2504.08207) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Cross-Layer_Characterization_a|Cross-Layer Characterization and AI-Assisted Diagnosis of C-to-Rust Performance]] · [link](https://arxiv.org/abs/2611.33490) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Building_a_Unified_Inline_Code|Building a Unified Inline Code Editing Model for GitHub Copilot]] · [link](https://arxiv.org/abs/2611.33314) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Trace2ST_Recovering_PLC_Struct|Trace2ST: Recovering PLC Structured Text from I/O Traces with LLM Generation and Verification]] · [link](https://arxiv.org/abs/2611.24979) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Ontology_of_Software_Maintenan|Ontology of Software Maintenance]] · [link](https://arxiv.org/abs/2611.25196) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_MetaphIR_Corpus-Scale_Applicab|MetaphIR: Corpus-Scale Applicability Analysis for LLVM Peephole Optimizations]] · [link](https://arxiv.org/abs/2611.23555) · 📅 Fri, 20 Nov 2026 00:00:00 -0500