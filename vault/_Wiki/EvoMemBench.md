---
type: entity
tags:
- type/entity
sources:
- 2026-11-30_arxiv_260518421_EvoMemBench_Benchmarking_Agent
updated: '2026-12-06'
status: draft
source_count: 1
aliases:
- EvoMemBench benchmark
- Benchmarking Agent Memory from a Self-Evolving Perspective
summary: Benchmark NeurIPS 2026 so 15 phương pháp bộ nhớ agent với baseline ngữ cảnh
  dài trên 4 kiểu tiến hoá bộ nhớ; chưa có dạng bộ nhớ nào thắng mọi thiết lập.
---

# EvoMemBench

**EvoMemBench** là benchmark thống nhất đánh giá **bộ nhớ của agent LLM** từ góc tự tiến hoá (Yuyao Wang và cộng sự, Jia Li; HKUST-GZ — **Accepted by NeurIPS 2026**) [EvoMemBench, arXiv 2605.18421](https://arxiv.org/abs/2605.18421). Dữ liệu và code: [github.com/DSAIL-Memory/EvoMemBench](https://github.com/DSAIL-Memory/EvoMemBench).

## Vấn đề

Benchmark agent hiện nay chủ yếu đo suy luận, lập kế hoạch, thực thi; bộ nhớ — khả năng **lưu, cập nhật, truy lại** thông tin theo thời gian — còn bị đánh giá thiếu hệ thống. Benchmark dạng văn bản như [[LoCoMo]], LongMemEval, MemoryAgentBench chủ yếu đo giữ/truy hồi/sửa tri thức trong hội thoại; các benchmark lifelong mới (MemoryArena, Evo-Memory, StuLife, MemoryBench) gần bối cảnh tương tác hơn nhưng một số không mở mã nguồn.

## Thiết kế

Hai trục — **phạm vi** (in-episode / cross-episode) × **nội dung** (knowledge / execution) — chi tiết ở [[Phân loại tiến hoá bộ nhớ agent (phạm vi × nội dung)]]; sáu bộ dữ liệu InEp-Know, InEp-Exec, CrossEp-Know, CrossEp-Tool, CrossEp-Web, CrossEp-Emb.

So **15** phương pháp bộ nhớ (backbone chung DeepSeek-V3.2) với ba model không bộ nhớ (Gemini-3-Flash, [[GPT-5]]-mini, DeepSeek-V3.2), chia năm nhóm:

| Nhóm | Phương pháp |
|---|---|
| Truy hồi | BM25, Qwen3-Emb-4B, [[GraphRAG]] |
| Ngắn hạn | MemAgent, MemoBrain |
| Dài hạn tổng quát | [[Mem0]], [[A-MEM (Agentic Memory)|A-MEM]], MemOS, MemoryOS |
| Dài hạn thủ tục | AWM, SkillWeaver, AgentKB, ACE, ReasoningBank |
| Meta-evolution | MemEvolve |

## Tám phát hiện

1. **Baseline ngữ cảnh dài vẫn rất mạnh.** Gemini-3-Flash đứng hạng 1 cả retention lẫn revision trên InEp-Know: khi ngân sách ngữ cảnh đủ, giữ nguyên bằng chứng gốc có thể đáng tin hơn bản trừu tượng bộ nhớ bên ngoài.
2. **Giữ giỏi hơn sửa.** [[Thuật toán — BM25|BM25]], Mem0, A-MEM hơn baseline yếu ở retention nhưng sụt mạnh ở FactConsolidation (nhất là đa-hop) — xem [[Sửa bộ nhớ khi bằng chứng mâu thuẫn (memory revision)]].
3. **Bộ nhớ giúp nhiều hơn khi ngân sách ngữ cảnh chật.** So với DeepSeek-V3.2, phương pháp tốt nhất tăng tỉ lệ thành công **+14.5** điểm ở 16K, **+14.0** ở 32K, **+7.8** ở 64K, **+8.5** ở 128K. Ở 128K một số phương pháp còn **thua** baseline không bộ nhớ: bộ nhớ nối thêm có thể gây nhiễu hoặc chiếm chỗ ngữ cảnh.
4. **Tác vụ thực thi hưởng lợi từ hướng dẫn thủ tục, nhưng nén thì rủi ro.** ReasoningBank tốt nhất ở 16K, 32K, 128K (**43.0**, **49.5**, **48.0**), AWM tốt nhất ở 64K (**53.1**). Nhưng MemAgent và MemoBrain chỉ đạt **26.0** và **25.0** ở 16K, dưới DeepSeek-V3.2 (**28.5**); ở 32K MemoBrain vẫn dưới baseline (**30.5** so với **35.5**), ở 128K MemAgent cũng dưới (**37.0** so với **39.5**) — theo dõi trạng thái thực thi cần chi tiết mịn (đối số tool chính xác, tham chiếu thực thể, kết quả trung gian) mà nén làm rơi.
5. **Giúp bài khó, có thể hại bài dễ.** Tập dễ: DeepSeek-V3.2 không bộ nhớ **52.1**, phương pháp bộ nhớ tốt nhất (Qwen3-Emb-4B) chỉ **50.0**, nhóm dài hạn tổng quát **43.8–46.8**. Tập khó: DeepSeek-V3.2 **0.0**, ACE **13.0**, BM25 **10.1**, MemoryOS **9.0**.
6. **Nút thắt là hình thành tri thức tái dùng được, không chỉ lưu nhiều hơn.** ACE tốt nhất ở mức trung bình và khó (**16.5**, **13.0**); riêng Rule System Application đạt **74.9 / 24.0 / 7.8** (dễ/trung bình/khó), hơn mọi phương pháp khác ở cả ba mức → bộ nhớ hiệu quả phải hỗ trợ **cách áp dụng** tri thức, không chỉ **tri thức gì** được lưu.
7. **Mỗi miền thực thi hợp một dạng bộ nhớ.** Tool use: truy hồi tốt nhất (hạng TB **5.43**); web search: dài hạn tổng quát (**5.38**); embodied: thủ tục (**5.60**).
8. **Chuyển giao phụ thuộc độ khớp quy trình quyết định.** Tool use chuyển giao dương ổn định hơn (các môi trường có bước quyết định giống nhau); ALFWorld kém ổn định, dễ trung tính hoặc âm.

## Hạn chế

EvoMemBench là **benchmark đánh giá**, không đề xuất kiến trúc mới nên không trực tiếp chữa các điểm yếu tìm ra. Kết luận chung: phương pháp hiện có **còn xa một lời giải tổng quát** — gợi ý hướng **dùng bộ nhớ có chọn lọc khi thực sự có lợi** và **chọn dạng bộ nhớ theo cấu trúc tái dùng của tác vụ** [EvoMemBench, arXiv 2605.18421](https://arxiv.org/abs/2605.18421).

> [!note] Đối chiếu với Second Brain (không từ nguồn)
> Phát hiện 1 và 3 là lý do nên có **nhánh đối chứng "ngữ cảnh dài"** trong `sb eval` (đưa thẳng nguồn thô cho LLM, không qua wiki) để chứng minh lớp wiki đáng giá theo từng loại câu hỏi — hiện `sb eval` chỉ so các biến thể truy hồi wiki với nhau.

## Liên quan
- [[EvoMemBench — Bảng số liệu (nguồn) (3)]]
- [[EvoMemBench — Bảng số liệu (nguồn) (2)]]
- [[EvoMemBench — Bảng số liệu (nguồn)]]
- [[Memory skill (kỹ năng bộ nhớ)]]
- [[Các kiểu hỏng của consolidation bộ nhớ]]
- [[Bộ nhớ ưu tiên episode thô (gated consolidation)]]
- [[ARC-AGI Stream]]
- [[Phân loại tiến hoá bộ nhớ agent (phạm vi × nội dung)]]
- [[Sửa bộ nhớ khi bằng chứng mâu thuẫn (memory revision)]]
- [[Thoái hoá bộ nhớ khi LLM gộp liên tục]]
- [[Mem0]]
- [[A-MEM (Agentic Memory)]]
- [[Long-Term Memory (AI)]]
- [[Long-Context Language Model Inference]]