---
type: entity
tags:
- type/entity
sources:
- 2026-11-30_arxiv_260512978_Useful_Memories_Become_Faulty_
updated: '2026-11-30'
status: draft
source_count: 1
aliases:
- ARC-AGI Stream testbed
summary: 'Testbed có kiểm soát để soi quá trình trừu tượng hoá bộ nhớ của agent: 2
  kho (episode thô / bài học), 3 hành động Retain–Delete–Consolidate, nhãn gold.'
---

# ARC-AGI Stream

**ARC-AGI Stream** là môi trường thử nghiệm có kiểm soát, do paper *Useful Memories Become Faulty When Continuously Updated by LLMs* (Dylan Zhang và cộng sự, Hao Peng; NeurIPS 2026) dựng để **soi chính quá trình trừu tượng hoá bộ nhớ**, chứ không chỉ đo độ chính xác ở hạ nguồn [Faulty Memories, arXiv 2605.12978](https://arxiv.org/abs/2605.12978). Nó xây trên ARCGEN và đi kèm các benchmark agent quen thuộc (ALFWorld, ScienceWorld, WebShop, AppWorld, Mind2Web) mà paper dùng để kiểm chứng [[Thoái hoá bộ nhớ khi LLM gộp liên tục]].

## Ba tính chất mà benchmark agent khác thiếu

1. **Phân loại tác vụ tiềm ẩn được đặc tả đầy đủ** — theo ConceptARC, mỗi khái niệm là một loại bài riêng, nên hành động quản lý bộ nhớ và kết quả lần theo được **từng họ bài**.
2. **Lời giải gold sinh bằng chương trình.**
3. **Bộ từ vựng thao tác bộ nhớ có cấu trúc, kiểm toán được từng bước.**

Nhờ vậy lỗi trừu tượng hoá **quy được trách nhiệm**: nếu model nhận đúng episode của các họ đã biết mà sau đó lại gộp lẫn họ này với họ kia, thì lỗi nằm ở bước trừu tượng hoá bộ nhớ chứ không ở đâu khác.

## Thiết kế: hai kho, ba hành động

Theo khung *Complementary Learning Systems*, agent giữ hai kho: **Episodic buffer** (các cặp bài–lời giải thô) và **Abstract store** (bài học đã cô đọng). Mỗi bước model có thể **Retain** (giữ một episode thô), **Delete** (xoá một mục) hoặc **Consolidate** (gộp các episode trong buffer thành bài học). Solver có thể dựa vào một trong hai kho hoặc cả hai.

Ba vòng điều khiển được so sánh:

| Chế độ | Ý nghĩa |
|---|---|
| **Force** | Bắt buộc consolidate mỗi vòng; không episode nào sống qua vòng sau |
| **Auto** | Model tự chọn giữ thô hay trừu tượng hoá |
| **Episodic Management Only** | Chỉ giữ/xoá episode thô, tắt hẳn trừu tượng hoá |

Hai chế độ quỹ đạo: **GT** (đưa lời giải gold, mô phỏng học từ demo) và **Running** (agent học từ chính lần thử của nó).

## Kết quả tiêu biểu

Trên lát 19 bài mà GPT-5.4 giải **100%** khi không có bộ nhớ, cho các bài đó chạy qua vòng consolidation — dù có lời giải gold ở mọi bước — kéo GPT-5.4 xuống **54%** trên chính những bài nó từng giải được. Lặp 10 lần vẫn ra như vậy:

| GPT-5.4, ARC-AGI Stream (10 lần chạy) | pass@1 (mean ± std) | pass@10 |
|---|---|---|
| Không bộ nhớ (baseline) | 58.5 ± 5.4 | 100% (33/33) |
| Bộ nhớ consolidate, epoch 1 | 55.1 ± 4.9 | 66.7% (22/33) |
| Bộ nhớ consolidate, epoch 10 | 38.5 ± 5.3 | 60.6% (20/33) |

Trên 33 bài giải được khi không bộ nhớ, bộ nhớ consolidate để **một phần ba** không còn giải được ở epoch 1 và **40%** ở epoch 10 (pass@10) [Faulty Memories, arXiv 2605.12978](https://arxiv.org/abs/2605.12978).

Khi được tự quyết, agent **lấp đầy episodic buffer rất nhanh** và giữ abstract store thưa thớt. Nó cũng cần thời gian để phân nhóm đúng: chỉ sau **71 bước (568 ví dụ)** model mới đưa đủ cả **6** loại bài vào buffer. Chi tiết các kiểu hỏng ở [[Các kiểu hỏng của consolidation bộ nhớ]]; nguyên tắc chữa ở [[Bộ nhớ ưu tiên episode thô (gated consolidation)]].

## Liên quan
- [[EvoMemBench]]
- [[A-MEM (Agentic Memory)]]
- [[Thoái hoá bộ nhớ khi LLM gộp liên tục]]
- [[Bộ nhớ ưu tiên episode thô (gated consolidation)]]
- [[Các kiểu hỏng của consolidation bộ nhớ]]