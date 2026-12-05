---
type: concept
tags:
- type/concept
sources:
- 2026-11-30_arxiv_251224601_Recursive_Language_Models
updated: '2026-12-06'
status: draft
source_count: 1
summary: "Compaction agent là tác nhân lặp lại chịu trách nhiệm nén ngữ cảnh thông qua tích lũy tài liệu và tóm tắt khi bộ nhớ đầy."
aliases: ["Tác nhân nén ngữ cảnh"]
---

# Compaction agent

*Type: Sub-agent / Context Compression Component*  
*Summary: Compaction agent là một tác nhân lặp lại thực hiện nén ngữ cảnh bằng cách tích lũy tài liệu và tóm tắt khi bộ nhớ đầy.*

## Tổng quan và Khái niệm

**Compaction agent** là một tác nhân lặp lại (iterative agent) chịu trách nhiệm thực hiện nén ngữ cảnh thông qua cơ chế tích lũy tài liệu và thực hiện tóm tắt khi bộ nhớ đầy. 

Bên cạnh đó, hệ thống cũng xem xét **Summary agent baseline** (baseline tổng hợp / summarization agent), đóng vai trò mô phỏng cách nén ngữ cảnh trong các tác nhân như [[Claude Code]] bằng cách yêu cầu agent tóm tắt thông tin khi ngữ cảnh đầy hoặc chia nhỏ (chunk) ngữ cảnh nếu vượt quá cửa sổ ngữ cảnh của mô hình.

## Hiệu suất và Chi phí Thực nghiệm

Hiệu suất và chi phí API trung bình của **Compaction agent** trên các benchmark được tổng hợp trong bảng dưới đây:

| Benchmark / Tác vụ | Điểm số (Result) | Chi phí API trung bình (Average API Cost) |
| :--- | :--- | :--- |
| CodeQA ([[LongBench-v2 CodeQA]]) | 58.0 | $\$1.31 \pm 1.46$ |
| BrowseComp+ (1K) ([[BrowseComp-Plus]]) | 70.5 | $\$0.57 \pm 0.10$ |

## Liên quan
- [[Iterative Consolidation and Rollout Dynamics]]
- [[Runtime Context Management (agent tìm kiếm dài hơi)]]
- [[Đánh giá Điểm chuẩn và Trường hợp Sử dụng của Nén Ngữ cảnh]]