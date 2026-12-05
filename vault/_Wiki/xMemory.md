---
type: concept
tags:
- type/concept
sources:
- 2026-11-30_arxiv_260202007_Beyond_RAG_for_Agent_Memory_Re
updated: '2026-12-06'
status: draft
source_count: 1
aliases:
- xMemory (agent memory)
- Beyond RAG for Agent Memory
summary: Bộ nhớ agent phân tầng sửa lại được (tin → đoạn → component → nhóm), truy
  hồi từ trên xuống, chỉ mở văn bản gốc khi giảm bất định; hơn RAG phẳng mà tốn ít
  token hơn (NeurIPS 2026).
---

# xMemory

**xMemory** là khung truy hồi cho **bộ nhớ dài hạn của agent**, xây một **cấu trúc phân tầng sửa lại được** từ tin nhắn gốc tới segment, memory component, và group, rồi truy hồi **từ trên xuống** (Zhanghao Hu, Qinglin Zhu, Runcong Zhao, Di Liang, Hanqi Yan, Yulan He, Lin Gui; poster NeurIPS 2026) [xMemory, arXiv 2602.02007](https://arxiv.org/abs/2602.02007). Code: [github.com/HU-xiaobai/xMemory](https://github.com/HU-xiaobai/xMemory).

## Vấn đề: RAG chuẩn không hợp với bộ nhớ agent

Khác kho tài liệu lớn và không đồng nhất, bộ nhớ agent là **một dòng tương tác có giới hạn, mạch lạc**, nhiều đoạn tương quan cao hoặc gần trùng. Truy hồi top-$k$ phẳng theo độ tương đồng vì thế trả ngữ cảnh **dư thừa**; còn phân tầng dựa trên **tóm tắt** thì **làm mờ chi tiết nhỏ** phân biệt các ứng viên.

## Phương pháp

1. **Dựng cấu trúc theo nguyên tắc** [[Decoupling before aggregation (tách bằng chứng trước, gộp nhóm sau)|tách trước, gộp sau]]: cắt lịch sử thành sự kiện cục bộ (segment) → tách mỗi segment thành memory component (fact, ràng buộc, cập nhật) → gộp component liên quan thành group bằng mục tiêu **thưa–trung thành ngữ nghĩa**; duy trì tăng dần bằng tách/gộp nhóm, kể cả gán lại nhóm cho component cũ.
2. **Truy hồi hai giai đoạn** — [[Mở rộng ngữ cảnh theo mức giảm bất định (truy hồi 2 giai đoạn)]]: chọn khung group/component bổ trợ nhau (cân độ phủ cấu trúc với độ liên quan), rồi chỉ mở xuống segment và tin gốc khi việc đó **làm giảm bất định** của model đọc.

## Thí nghiệm

Dữ liệu: **[[LoCoMo]]** (50 hội thoại nhiều phiên, trung bình ~18K token, ~300 lượt; bỏ tập adversarial không có đáp án gold) và **PerLTQA** (bộ nhớ cá nhân dài hạn, ngữ cảnh ~25K token, đáp án dạng câu). Đo [[BLEU]]-1 và F1 token (thêm [[ROUGE]]-L ở PerLTQA). Ba model đọc: Qwen3-8B, Llama-3.1-8B-Instruct, [[GPT-5]] nano; embedding text-embedding-3-small; giải mã tham lam (temperature 0.0); siêu tham số xMemory **cố định** qua mọi dữ liệu và model. Sáu baseline: Full Memory (đọc toàn bộ lịch sử), Naive RAG (top-20 chunk), LightMem (lọc + nén), Nemori, [[A-MEM (Agentic Memory)|A-Mem]], MemoryOS.

LoCoMo — trung bình BLEU/F1 và token mỗi câu hỏi:

| Model đọc | Phương pháp | BLEU | F1 | Token/câu |
|---|---|---|---|---|
| Qwen3-8B | Full Memory | 25.83 | 33.54 | 18535.90 |
| | Naive RAG | 27.95 | 36.48 | 8633.28 |
| | Nemori | 31.44 | 40.88 | 7754.66 |
| | A-Mem | 27.84 | 37.13 | 9103.46 |
| | **xMemory** | **34.48** | **43.98** | **4711.29** |
| GPT-5 nano | Full Memory | 27.58 | 38.44 | 18544.25 |
| | Naive RAG | 31.28 | 38.94 | 7531.46 |
| | Nemori | 36.65 | 48.17 | 9154.76 |
| | A-Mem | 35.22 | 44.88 | 9610.94 |
| | **xMemory** | **38.71** | **50.00** | **6581.20** |

xMemory tốt nhất trung bình với cả ba model đọc, lợi rõ nhất ở câu **đa-hop** và **thời gian** (vd Qwen3-8B đa-hop F1 **38.57**, thời gian F1 **37.46**). Với GPT-5 nano, token mỗi câu giảm từ **9155** (Nemori) xuống **6581**. Đáng chú ý: **đọc toàn bộ lịch sử** (Full Memory, 18535.90 token/câu với Qwen3-8B) thua cả Naive RAG — bằng chứng dư thừa, kém phân biệt làm hại model đọc nhỏ.

Phân tích thêm (ablation từng giai đoạn, kích thước nhóm 12, tái cấu trúc hồi tố 44.91% gán lại, mật độ bằng chứng) nằm ở hai trang con ở trên.

## Hạn chế

- Chỉ đánh giá trên LoCoMo và PerLTQA (hội thoại nhiều phiên, bộ nhớ cá nhân) — chưa phủ hết các bối cảnh bộ nhớ agent.
- **Tốn thêm chi phí dựng bộ nhớ** (rút component, duy trì phân tầng); đánh đổi thực tế phụ thuộc tần suất cập nhật và số câu hỏi về sau — **ít câu hỏi sau khi dựng thì phương pháp truy hồi đơn giản hơn có thể đáng chọn hơn**.
- Component và tóm tắt do **LLM sinh**: dù có liên kết về segment nguồn, lỗi trích component vẫn ảnh hưởng truy hồi; cần trích xuất, kiểm chứng và bảo vệ riêng tư vững hơn [xMemory, arXiv 2602.02007](https://arxiv.org/abs/2602.02007).

> [!note] Đối chiếu với Second Brain (không từ nguồn)
> Đường đọc của hệ này đã có hình dạng tương tự: trang wiki (đã tách theo khái niệm) → mục khớp query trong ngân sách → thẻ tóm tắt → rơi xuống nguồn thô khi chấm "chưa đủ". xMemory chủ yếu **xác nhận hướng đi**; điểm có thể học thêm là chọn trang theo **độ phủ bổ trợ** (tránh nạp hai trang gần trùng) thay vì chỉ theo hạng tương đồng.

## Liên quan
- [[xMemory — Bảng số liệu (nguồn)]]
- [[Memory skill (kỹ năng bộ nhớ)]]
- [[Phân loại tiến hoá bộ nhớ agent (phạm vi × nội dung)]]
- [[MemSkill]]
- [[Decoupling before aggregation (tách bằng chứng trước, gộp nhóm sau)]]
- [[Mở rộng ngữ cảnh theo mức giảm bất định (truy hồi 2 giai đoạn)]]
- [[A-MEM (Agentic Memory)]]
- [[Naive RAG]]
- [[Long-Term Memory (AI)]]
- [[EvoMemBench]]