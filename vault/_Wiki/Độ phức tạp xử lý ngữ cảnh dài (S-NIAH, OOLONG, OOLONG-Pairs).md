---
type: concept
tags:
- type/concept
sources:
- 2026-11-30_arxiv_251224601_Recursive_Language_Models
updated: '2026-12-06'
status: draft
source_count: 1
aliases:
- OOLONG-Pairs
- S-NIAH
- Information-dense long-context tasks
summary: 'Ngữ cảnh dài khó theo hai chiều: độ dài và độ phức tạp xử lý (hằng/tuyến
  tính/bậc hai); LLM thường tụt nhanh ở tác vụ dày thông tin dù còn trong cửa sổ.'
---

# Độ phức tạp xử lý ngữ cảnh dài (S-NIAH, OOLONG, OOLONG-Pairs)

Một tác vụ ngữ cảnh dài khó **không chỉ vì dài**, mà còn vì **lượng việc phải làm tăng theo độ dài nhanh cỡ nào**. Paper [[Recursive Language Models (RLM)]] dựng bộ đánh giá để thay đổi được độ dài prompt và phân loại tác vụ theo **độ phức tạp xử lý** đối với độ dài đầu vào [RLM, arXiv 2512.24601](https://arxiv.org/abs/2512.24601).

## Năm tác vụ

| Tác vụ | Việc phải làm | Độ phức tạp theo độ dài | Quy mô đánh giá |
|---|---|---|---|
| **S-NIAH** (needle-in-a-haystack đơn, theo RULER) | Tìm một cụm từ hoặc con số trong khối văn bản không liên quan | $O(1)$ | 50 tác vụ |
| **BrowseComp-Plus (1K tài liệu)** | Hỏi đáp đa-hop kiểu DeepResearch trên kho offline; ghép thông tin từ nhiều tài liệu | Số tài liệu cố định nhưng khó hơn S-NIAH | 150 mẫu, 1000 tài liệu/mẫu (chắc chắn có gold) |
| **OOLONG** (split `trec_coarse`) | Gán nhãn ngữ nghĩa rồi tổng hợp nhãn | Tuyến tính (dùng gần hết mọi câu) | 50 tác vụ |
| **OOLONG-Pairs** (biến thể mới) | Tổng hợp **từng cặp** đoạn để dựng đáp án (đo F1 trên danh sách) | **Bậc hai** (gần mọi cặp) | 20 truy vấn |
| **LongBench-v2 CodeQA** | Trắc nghiệm hiểu kho mã, lý luận trên một số file cố định | Cố định | — |

Độ dài đầu vào trong bảng chính: CodeQA 23K–4.2M token, BrowseComp+ (1K) 6M–11M, OOLONG 131K, OOLONG-Pairs 32K.

## Phát hiện: LLM tụt theo cả độ dài lẫn độ phức tạp

S-NIAH, OOLONG, OOLONG-Pairs có số tác vụ cố định trên ngữ cảnh dài từ $2^{13}$ tới $2^{20}$ token, ứng với độ phức tạp gần hằng, tuyến tính, bậc hai. So RLM([[GPT-5]], depth=1) với GPT-5 gốc: **GPT-5 tụt nhanh hơn hẳn ở tác vụ phức tạp hơn**, còn RLM tụt chậm hơn; từ $2^{14}$ token trở lên RLM luôn hơn GPT-5. Chi phí RLM tăng tỉ lệ với độ phức tạp tác vụ nhưng vẫn cùng bậc độ lớn với GPT-5.

Ngay cả **bên trong** cửa sổ ngữ cảnh, tác vụ dày thông tin vẫn hạ gục model gốc:
- OOLONG: RLM(depth=1) hơn model gốc **28.4%** (GPT-5) và **33.3%** ([[Qwen3-Coder]]).
- OOLONG-Pairs (chỉ 32K token): GPT-5 và Qwen3-Coder gốc đều F1 **≤ 0.1%**, trong khi RLM(depth=1) đạt **58.0%** và **23.1%**; RLM(GPT-5) độ sâu cao hơn còn lên **65.5%** (depth=2) và **76.0%** (depth=3).

## Hàm ý

"Cửa sổ ngữ cảnh đủ lớn" không có nghĩa là "đọc được hết": với tác vụ mà lượng xử lý tăng tuyến tính hay bậc hai theo độ dài, cách hiệu quả hơn là **chia nhỏ bằng chương trình và gọi model trên từng lát** thay vì nhồi cả khối vào một lần gọi. Ở tác vụ dày thông tin như OOLONG, **lời gọi đệ quy theo chương trình là bắt buộc**: bản bỏ sub-call phải đoán bằng từ khoá, còn RLM(Qwen3-Coder) biến đổi ngữ nghĩa **từng dòng** qua lời gọi con.

> [!note] Đối chiếu với Second Brain (không từ nguồn)
> Ingest một paper dài (65–160 KB) thành trang wiki là tác vụ kiểu OOLONG: phải giữ **mọi** số liệu/công thức rải khắp nguồn. Lỗi lịch sử "paper 65 KB gói vào trang 4 KB, giữ 4/99 số" là đúng dạng tụt này; `source_coverage` + `sb wiki enrich` vá ở hạ nguồn, còn ingest đệ quy theo mục (mỗi mục một lời gọi con) là hướng nâng cấp đã đề xuất.

## Liên quan
- [[LongCoT-mini]]
- [[Recursive Language Models (RLM) — Bảng số liệu (nguồn)]]
- [[OOLONG]]
- [[Lost in the Middle Problem]]
- [[Prompt Bloat]]
- [[Runtime Context Management (agent tìm kiếm dài hơi)]]
- [[Recursive Language Models (RLM)]]
- [[Thiết kế scaffold RLM (prompt là biến, đệ quy biểu tượng)]]
- [[Long-Context Language Model Inference]]
- [[LongBench (Benchmark)]]
- [[Context Bottleneck]]

## Cập nhật [2026-12-06]

Tác vụ tìm kiếm một cụm từ hoặc con số cụ thể trong tập văn bản lớn với độ phức tạp thông tin hằng số.

## Định nghĩa
S-NIAH là một tác vụ yêu cầu tìm một cụm từ hoặc số cụ thể trong một tập hợp lớn các văn bản không liên quan. Tác vụ này được sử dụng trong bối cảnh nghiên cứu về [[Recursive Language Models (RLM)|Recursive Language Models (RLMs)]].

## Đặc điểm kỹ thuật
Trong tác vụ S-NIAH, thông tin cần tìm có đặc điểm là tỉ lệ thuận theo $O(1)$ đối với độ dài đầu vào.