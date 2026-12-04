---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-summary]
aliases: ["PLC", "GitHub Copilot", "C sang Rust", "refactor", "di chuyển API", "AscendInfraBench", "UI-Redline-bench", "NPU Ascend", "redline"]
updated: 2026-12-04
status: draft
source_count: 12
---

# LLM cho tác vụ kỹ nghệ phần mềm — PLC công nghiệp, refactor, di chuyển API

> 🔬 Nghiên cứu · 12 nguồn · 🗓 🔄 Cập nhật 2026-12-04

## Điểm chính

- Phần mềm công nghiệp: khôi phục mã PLC đã mất nguồn từ log vào/ra (Trace2ST) [[2026-11-21_radar_Trace2ST_Recovering_PLC_Struct|nguồn]]; code PLC do LLM sinh dùng package có thật nhưng sai thiết bị đích [[2026-11-27_radar_Real_Package_Wrong_Controller_|nguồn]].
- Chuyển ngôn ngữ và refactor: hiệu năng khi chuyển C sang Rust [[2026-11-27_radar_Cross-Layer_Characterization_a|nguồn]]; refactor Rust bằng nhiều agent [[2026-11-27_radar_Multi-Agent_Coordinated_Method|nguồn]]; sửa lỗi khi di chuyển API nội bộ (GhostAPI-V) [[2026-11-27_radar_GhostAPI-V_Evaluating_Audited_|nguồn]].
- Công cụ lập trình: mô hình chỉnh sửa inline hợp nhất cho GitHub Copilot [[2026-11-27_radar_Building_a_Unified_Inline_Code|nguồn]]; dữ liệu hỏi đáp mức repository có bằng chứng (RepoEviAgent) [[2026-11-27_radar_RepoEviAgent_Scalable_Synthesi|nguồn]]; soạn ADR bằng LLM [[2026-11-27_radar_DRAFT-ing_Architectural_Design|nguồn]]; tối ưu peephole của LLVM [[2026-11-21_radar_MetaphIR_Corpus-Scale_Applicab|nguồn]]; ontology bảo trì phần mềm [[2026-11-21_radar_Ontology_of_Software_Maintenan|nguồn]].
- Benchmark mới cho coding agent: kỹ thuật hạ tầng LLM trọn vòng đời trên NPU Ascend (24 bài) [[2026-12-03_radar_AscendInfraBench_Benchmarking_|nguồn]]; sửa code giao diện web theo dấu redline vẽ tay [[2026-12-03_radar_UI-Redline-bench_A_Benchmark_f|nguồn]].

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — LLM cho tác vụ kỹ nghệ phần mềm — PLC công nghiệp, refactor, di chuyển API (chi tiết)|LLM cho tác vụ kỹ nghệ phần mềm — PLC công nghiệp, refactor, di chuyển API — chi tiết]]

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
