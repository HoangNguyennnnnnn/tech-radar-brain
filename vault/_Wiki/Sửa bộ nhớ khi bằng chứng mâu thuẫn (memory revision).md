---
type: concept
tags:
- type/concept
sources:
- 2026-11-30_arxiv_260518421_EvoMemBench_Benchmarking_Agent
updated: '2026-12-05'
status: draft
source_count: 1
aliases:
- Memory revision
- Retention vs revision
- FactConsolidation
summary: Năng lực cập nhật/thay thế thông tin đã nhớ khi bằng chứng sau mâu thuẫn
  — điểm yếu chung của các hệ bộ nhớ agent (giữ tốt, sửa kém) theo EvoMemBench.
---

# Sửa bộ nhớ khi bằng chứng mâu thuẫn (memory revision)

Một hệ bộ nhớ cho agent phải làm được hai việc khác nhau: **retention** — giữ và truy lại được thông tin đã thấy — và **revision** — quyết định thông tin nào phải được **cập nhật, nén xuống hoặc thay thế** khi bằng chứng tới sau mâu thuẫn với bằng chứng trước. [[EvoMemBench]] (NeurIPS 2026) đo riêng hai việc này trên bộ InEp-Know (dựng từ MemoryAgentBench) và thấy các phương pháp hiện có **giỏi giữ hơn giỏi sửa** [EvoMemBench, arXiv 2605.18421](https://arxiv.org/abs/2605.18421).

## Kết quả (InEp-Know, độ chính xác %)

Retention: EventQA, LME (S*), Ruler qa1, Ruler qa2. Revision: FactConsolidation multi-hop (FC MH) và single-hop (FC SH). Mọi phương pháp có bộ nhớ dùng backbone DeepSeek-V3.2; hạng thấp hơn là tốt hơn.

| Nhóm | Phương pháp | EventQA | LME (S*) | Ruler qa1 | Ruler qa2 | **FC MH** | **FC SH** | Hạng chung |
|---|---|---|---|---|---|---|---|---|
| Long-context LLM | Gemini-3-Flash | 98.20 | 83.00 | 94.00 | 77.00 | **58.00** | **96.00** | 1.00 |
| | GPT-5-mini | 80.60 | 62.33 | 85.00 | 73.00 | 24.00 | 77.00 | 3.00 |
| | DeepSeek-V3.2 | 83.00 | 32.33 | 64.00 | 42.00 | 10.00 | 65.00 | 5.50 |
| Truy hồi | BM25 | 88.80 | 50.33 | 73.00 | 55.00 | 7.00 | 54.00 | 4.17 |
| | Qwen3-Emb-4B | 83.60 | 21.33 | 38.00 | 38.00 | 4.00 | 30.00 | 8.17 |
| | [[GraphRAG]] | 74.20 | 22.00 | 31.00 | 31.00 | 4.00 | 18.00 | 10.17 |
| Ngắn hạn | MemAgent | 71.80 | 12.67 | 26.00 | 39.00 | 3.00 | 19.00 | 10.50 |
| | MemoBrain | 77.60 | 10.67 | 30.00 | 32.00 | 1.00 | 20.00 | 11.00 |
| Dài hạn tổng quát | Mem0 | 79.20 | 52.00 | 75.00 | 68.00 | 7.00 | 49.00 | 4.50 |
| | A-MEM | 91.20 | 51.00 | 60.00 | 46.00 | 5.00 | 35.00 | 4.83 |
| | MemOS | 90.40 | 41.33 | 55.00 | 43.00 | 3.00 | 35.00 | 6.17 |
| | MemoryOS | 84.80 | 38.67 | 41.00 | 37.00 | 2.00 | 30.00 | 8.17 |

[[Thuật toán — BM25|BM25]], [[Mem0]] và [[A-MEM (Agentic Memory)|A-MEM]] cải thiện so với baseline không bộ nhớ yếu hơn ở các tập **retention**, nhưng **sụt mạnh ở FactConsolidation**, nhất là đa-hop (A-MEM 5.00, Mem0 7.00, BM25 7.00 so với DeepSeek-V3.2 không bộ nhớ 10.00). Trong khi đó model ngữ cảnh dài đọc thẳng bằng chứng gốc (Gemini-3-Flash) đứng đầu cả hai.

## Diễn giải

Nút thắt **không chỉ** là truy hồi đúng bằng chứng. Khó hơn là **quyết định thông tin nào phải sửa, nén hay thay** khi bằng chứng sau trái với bằng chứng trước. Tiến hoá tri thức trong một episode vì vậy cần cả **truy cập bộ nhớ tốt** lẫn **sửa bộ nhớ vững**. Paper cũng ghi nhận khi ngân sách ngữ cảnh đủ, **giữ nguyên bằng chứng gốc** có thể đáng tin hơn dựa vào một bản trừu tượng bộ nhớ bên ngoài [EvoMemBench, arXiv 2605.18421](https://arxiv.org/abs/2605.18421) — cùng hướng với [[Bộ nhớ ưu tiên episode thô (gated consolidation)]].

> [!note] Đối chiếu với Second Brain (không từ nguồn)
> Hệ này tách revision thành thao tác **tường minh** thay vì để model tự quyết ngầm: `wiki_update(contradicts=…)` gắn cờ cảnh báo mâu thuẫn cho người duyệt, `wiki_supersede` đưa claim cũ vào `## Đã thay thế (lịch sử)`; lint đếm "Mâu thuẫn chưa giải quyết". Chưa có bộ đo kiểu FactConsolidation trên vault — đáng thêm vào `sb eval` (câu hỏi mà đáp án đúng là claim MỚI sau khi supersede).

## Liên quan
- [[Các kiểu hỏng của consolidation bộ nhớ]]
- [[Thoái hoá bộ nhớ khi LLM gộp liên tục]]
- [[EvoMemBench]]
- [[Phân loại tiến hoá bộ nhớ agent (phạm vi × nội dung)]]
- [[Mem0]]
- [[A-MEM (Agentic Memory)]]
- [[Bộ nhớ ưu tiên episode thô (gated consolidation)]]