---
type: entity
tags:
- type/entity
sources:
- 2026-11-30_arxiv_260512978_Useful_Memories_Become_Faulty_
updated: '2026-12-06'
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

Theo khung *Complementary Learning Systems*, agent giữ hai kho: **Episodic buffer** (các cặp bài–lời giải thô) và **Abstract store** (bài học đã cô đọng). Mỗi bước model có thể **Retain** (giữ một episode thô), **Delete** (xoá một mục) hoặc **Consolidate** (gộp các episode trong buffer thành bài học). Solver có thể dựa vào một trong hai kho hoặc cả hai. Trong môi trường ARC-AGI Stream, các agent bảo toàn các tình tiết thô đạt độ chính xác gấp đôi so với các agent bị buộc phải hợp nhất (forced-consolidation). Static remains at the ceiling after $R=10$ and $R=50$ refresh rounds, whereas Stream falls to $52.6\%$ by Round 10 on the same previously solved problems.

Ba vòng điều khiển được so sánh:

| Chế độ | Ý nghĩa |
|---|---|
| **Force** | Bắt buộc consolidate mỗi vòng; không episode nào sống qua vòng sau |
| **Auto** | Model tự chọn giữ thô hay trừu tượng hoá. Chế độ này thường vượt trội hơn chế độ Force |
| **Episodic Management Only** | Chỉ giữ/xoá episode thô, tắt hẳn trừu tượng hoá. Chế độ này đạt hiệu quả tương đương hoặc vượt quá chế độ Auto đầy đủ; việc loại bỏ bằng chứng tập phim và chỉ sử dụng các bài học trừu tượng khiến độ chính xác sụp đổ về mức cơ sở không có bộ nhớ (no-memory baseline) |

Hai chế độ quỹ đạo: **GT** (đưa lời giải gold, mô phỏng học từ demo) và **Running** (agent học từ chính lần thử của nó).

## Cấu hình Thực nghiệm và Kết quả Độ chính xác

Các cài đặt thực nghiệm (Table 1 Settings used across the paper) bao gồm:
- **Setting ARC-AGI: Subsets For Individual Experiments**: Figure(s) Figs. 11, 8(b), 8(a), 2.
- **Setting ARC-AGI: Stream**: Offline GT-solution; eval on $50$ held-out tasks (same family, unseen), Figure(s) Figs. 9, 7; Tab. 7.
- **Setting ARC-AGI: Stream**: Self-solve, $400$ steps, Figure(s) Fig. 5.

Quản lý bộ nhớ agentic OpenCode được đánh giá trên ARC-AGI Stream với tổng cộng $50$ bài toán. Các định nghĩa metric bao gồm: Zero-shot là độ chính xác không sử dụng bộ nhớ; Max là độ chính xác tốt nhất đạt được tại bất kỳ thời điểm nào; ckpt 400 là độ chính xác sau $400$ bước hợp nhất; cột cuối cùng là checkpoint đỉnh.

Dưới đây là bảng tổng hợp kết quả độ chính xác trên ARC-AGI Stream theo các chiến lược cập nhật và chiến lược bộ nhớ:

| Cấu hình / Phương pháp | Giá trị / Thống kê |
| :--- | :--- |
| **No memory** (baseline) trên ARC-AGI Stream | Mean accuracy $\pm$ std $38.6\pm 3.6$ |
| **Raw ground-truth-code trajectories** | Mean accuracy $\pm$ std $76.6\pm 3.1$ |
| **Raw natural-language trajectories** | Mean accuracy $\pm$ std $70.4\pm 3.2$ |
| **Batch size 1, Force** (Step 100) | Mean accuracy $\pm$ std $51.8\pm 3.0$ |
| **Batch size 1, Force** (Step 200) | Mean accuracy $\pm$ std $41.0\pm 4.7$ |
| **Batch size 1, Force** (Step 400) | Mean accuracy $\pm$ std $43.2\pm 6.8$ |
| **Default consolidation** (in-place rewrite) | 43.2 |
| **Append-only, prior store visible (A)** | 50.0 |
| **Add + delete, no in-place edit (C)** | 64.0 |
| **Append-only, prior store hidden (B)** | 70.0 |
| **Raw trajectories** (no consolidation) | 76.6 |

## Kết quả tiêu biểu và Hiệu năng của GPT-5.4

Trên lát 19 bài mà [[GPT-5]].4 giải **100%** khi không có bộ nhớ, cho các bài đó chạy qua vòng consolidation — dù có lời giải gold ở mọi bước — kéo GPT-5.4 xuống **54%** trên chính những bài nó từng giải được. GPT-5.4 thất bại trên $46\%$ các bài toán ARC-AGI mà nó từng giải được với độ chính xác $100\%$ khi không có bộ nhớ, sau khi thực hiện hợp nhất từ các lời giải đúng. Lặp 10 lần vẫn ra như vậy:

| GPT-5.4, ARC-AGI Stream (10 lần chạy) | pass@1 (mean ± std) | pass@10 |
|---|---|---|
| Không bộ nhớ (baseline) | 58.5 ± 5.4 | 100% (33/33) |
| Bộ nhớ consolidate, epoch 1 | 55.1 ± 4.9 | 66.7% (22/33) |
| Bộ nhớ consolidate, epoch 10 | 38.5 ± 5.3 | 60.6% (20/33) |

Trên 33 bài giải được khi không bộ nhớ, bộ nhớ consolidate để **một phần ba** không còn giải được ở epoch 1 và **40%** ở epoch 10 (pass@10) [Faulty Memories, arXiv 2605.12978](https://arxiv.org/abs/2605.12978).

Chi tiết kết quả theo kích thước batch và chế độ cập nhật (Accuracy by batch size and update mode, Table 18):
- **Batch size 1, Force**: Step 100: $51.8\pm 3.0$; Step 200: $41.0\pm 4.7$; Step 400: $43.2\pm 6.8$.
- **Batch size 1, Auto**: Step 100: $51.4\pm 3.1$; Step 200: $40.4\pm 4.0$; Step 400: $49.0\pm 3.4$.
- **Batch size 8, Force**: Step 100: $38.4\pm 6.0$; Step 200: $52.6\pm 3.7$; Step 400: $47.8\pm 4.2$.
- **Batch size 8, Auto**: Step 100: $35.6\pm 2.3$; Step 200: $46.0\pm 4.5$; Step 400: $39.8\pm 4.2$.
- **Batch size 32, Force**: Step 100: $56.2\pm 2.6$; Step 200: $50.4\pm 3.7$; Step 400: $59.0\pm 4.9$.
- **Batch size 32, Auto**: Step 100: $58.6\pm 6.0$; Step 200: $56.2\pm 3.5$; Step 400: $55.4\pm 4.4$.

Đối với trường hợp 19-task regression ($100\%\to 54\%$): setting Batched có Mean acc. $\pm$ std là $70.0\pm 7.8$, trong khi setting Streamed có Mean acc. $\pm$ std là $55.8\pm 7.1$. Trong so sánh Static vs Stream consolidation, cả Static và Stream đều dùng cùng solver và prompt hợp nhất, nhưng toàn bộ pool duy trì $18/19$ trong khi hợp nhất tăng dần giảm xuống $10/19$ trên slice hồi quy.

Khi được tự quyết, agent **lấp đầy episodic buffer rất nhanh** và giữ abstract store thưa thớt. Nó cũng cần thời gian để phân nhóm đúng: chỉ sau **71 bước (568 ví dụ)** model mới đưa đủ cả **6** loại bài vào buffer. Chi tiết các kiểu hỏng ở [[Các kiểu hỏng của consolidation bộ nhớ]]; nguyên tắc chữa ở [[Bộ nhớ ưu tiên episode thô (gated consolidation)]].

## Trì hoãn Nén (Delayed Compression) và Độ phủ Bộ nhớ

Việc tăng kích thước batch cho bộ hợp nhất từ $8$ lên $32$ làm tăng thành công cuối cùng và tăng gần gấp đôi tỷ lệ các ví dụ mà agent chọn để hợp nhất trong chế độ tự trị. Tuy nhiên, việc trì hoãn hợp nhất chỉ giúp giảm bớt sự suy giảm hiệu năng chứ không xóa bỏ được khoảng cách so với việc lưu giữ trải nghiệm thô.

Cụ thể theo Table 24:
- **Batch size 8**: Up to 100 là $27$, Up to 200 là $37$, Up to 400 là $74$, Ratio là $18.5\%$.
- **Batch size 32**: Up to 100 là $45$, Up to 200 là $76$, Up to 400 là $183$, Ratio là $46\%$.

Các thông số về độ phủ bộ nhớ (Memory Coverage, Table 7):
- $\lVert B \rVert = 1$, Auto Avg. Covered: $1.33$ | Force Avg. Covered: $1.67$
- $\lVert B \rVert = 8$, Auto Avg. Covered: $2.17$ | Force Avg. Covered: $5.00$
- $\lVert B \rVert = 1$, Auto Avg. Fused: $1.00$ | Force Avg. Fused: $1.04$
- $\lVert B \rVert = 8$, Auto Avg. Fused: $1.06$ | Force Avg. Fused: $1.20$
- $\lVert B \rVert = 1$, Auto Buffer Size: $3.33$ | $\lVert B \rVert = 8$, Auto Buffer Size: $50.00$

## Các Sụt giảm (Drawdowns) và Khôi phục GEPA

Theo Table 28 (GPT-5.4), mức sụt giảm (drawdowns) của các framework là:
- LangMem: $8$
- Letta: $8$
- ProPlay: $22$
- [[Mem0]] v3: $6$

Độ chính xác của trạng thái Streamed, epoch 10 là $47.9\pm 5.0$, tăng lên $66.3\pm 4.4$ khi áp dụng tối ưu hóa prompt (GEPA). Như vậy, GEPA khôi phục một phần mất mát nhưng không khắc phục hoàn toàn hiệu ứng suy giảm bộ nhớ củng cố.

## Liên quan
- [[EvoMemBench]]
- [[A-MEM (Agentic Memory)]]
- [[Thoái hoá bộ nhớ khi LLM gộp liên tục]]
- [[Bộ nhớ ưu tiên episode thô (gated consolidation)]]
- [[Các kiểu hỏng của consolidation bộ nhớ]]