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
- Uncertainty-gated expansion
- Adaptive text expansion
- Backbone selection (xMemory)
summary: 'Truy hồi top-down của xMemory: chọn khung bằng chứng cấp cao bổ trợ nhau,
  rồi chỉ mở xuống đoạn/tin gốc khi việc đó làm giảm bất định của model đọc.'
---

# Mở rộng ngữ cảnh theo mức giảm bất định (truy hồi 2 giai đoạn)

Trong [[xMemory]] (NeurIPS 2026), cấu trúc bộ nhớ tách hai vai trò mà lịch sử thô trộn lẫn: **group và memory component** phơi bằng chứng cấp cao, còn **segment và tin nhắn gốc** giữ ngữ cảnh nguyên vẹn nơi bằng chứng được nói ra. Vì thế truy hồi đi **từ trên xuống** qua hai giai đoạn [xMemory, arXiv 2602.02007](https://arxiv.org/abs/2602.02007).

## Giai đoạn I — chọn khung bằng chứng cấp cao (bổ trợ, không trùng lặp)

Đáp án trong bộ nhớ agent thường dựa trên **nhiều** đơn vị bằng chứng liên quan, không một đơn vị khớp nhất. Vì vậy giai đoạn I chọn một **tập gọn các đơn vị bổ trợ nhau** thay vì lấy đi lấy lại bằng chứng gần trùng theo độ tương đồng thuần.

Lấy một nhóm nhỏ group theo độ tương đồng câu hỏi–tâm nhóm, thêm nhóm láng giềng (theo liên kết kNN giữa nhóm) và component liên quan làm tập ứng viên $V$. Gọi $R\subseteq V$ là khung đã chọn, $\mathcal{N}(i)$ là láng giềng của $i$, $w_{iu}>0$ là trọng số cạnh. Tập đã phủ $C(R)=\{u\in V\mid\exists r\in R,\;u\in\{r\}\cup\mathcal{N}(r)\}$; phần phủ mới mà $i$ đóng góp $\Delta(i;R)=(\{i\}\cup\mathcal{N}(i))\setminus C(R)$. Chọn tham lam:

$$i^{\star}=\arg\max_{i\in V\setminus R}\left[\frac{\sum_{u\in\Delta(i;R)}w_{iu}}{Z}+\tilde{s}(q,i)\right]$$

— cân **độ phủ cấu trúc** với **độ liên quan câu hỏi** ($\tilde{s}\in[0,1]$ đã chuẩn hoá, $Z$ là tổng trọng số phủ của ứng viên). Áp dụng phân tầng: chọn group trước, rồi tinh chỉnh xuống component.

## Giai đoạn II — chỉ mở rộng văn bản khi giảm bất định

Khung cấp cao chỉ ra bằng chứng **nằm ở đâu**, chưa quyết định **lộ bao nhiêu văn bản gốc** cho model đọc. Mở hết mọi segment/tin liên kết sẽ đưa dư thừa trở lại. Từ các component đã chọn, gom segment liên kết thành ngữ cảnh thô $C$; với bất định của model đọc $U(C,q)$ (hiện thực bằng **predictive entropy**), mức giảm biên của một segment ứng viên $s$:

$$\Delta U(s\mid C,q)=U(C,q)-U(C\cup\{s\},q)$$

Chỉ thêm $s$ khi $\Delta U>0$; tương tự cho từng tin nhắn $m$. Dừng khi không ứng viên nào còn giảm được bất định. (Với [[GPT-5]] nano không lộ logit token, bất định ước lượng bằng GPT-4.1-mini.)

## Kết quả

**Ablation** ([[LoCoMo]], Qwen3-8B): chỉ dùng cấu trúc bộ nhớ (Memory-only) đã nâng [[BLEU]]/F1 trung bình từ **27.95/36.48** (Naive RAG) lên **31.81/40.77**; thêm giai đoạn I cải thiện chọn group/component, thêm giai đoạn II cải thiện mở rộng; **kết hợp cả hai** cho BLEU/F1 cao nhất và **ít token nhất**.

**Mật độ bằng chứng**: coi từ nội dung (bỏ stopword) của đáp án tham chiếu là "đơn vị bằng chứng", đếm khối truy hồi chứa 1, 2, hay ≥3 đơn vị. [[xMemory]] có tỉ lệ khối 2-hit và multi-hit cao hơn ở mọi loại câu hỏi; câu đa-hop: **13.14%** và **12.19%**, so với **7.82%** và **6.53%** của Naive RAG. Nén sau truy hồi ([[LLMLingua|LLMLingua-2]], như LightMem) lại đẩy về khối 1-hit — **nén có thể xé vụn bằng chứng đan xen**.

| Phương pháp | BLEU | F1 | Số khối để phủ đủ bằng chứng ↓ | Token ↓ |
|---|---|---|---|---|
| Naive RAG | 27.95 | 36.48 | 10.81 | 1979.26 |
| RAG + Pruning | 26.55 | 34.58 | 13.31 | 1587.99 |
| [[xMemory]] | **34.48** | **43.98** | **5.66** | **974.56** |

> [!note] Đối chiếu với Second Brain (không từ nguồn)
> Đường trả lời `answer` của hệ này có cấu trúc tương tự: đọc trang wiki (cấp cao) trước; chỉ khi `_judge_answerable` chấm đủ-chưa dưới ngưỡng mới **rơi xuống nguồn thô** (`raw_fallback`). Khác biệt: tín hiệu dừng ở đây là điểm LLM-judge, không phải mức giảm entropy; và ngân sách truy hồi cắt trang theo **mục khớp query** chứ chưa đo đóng góp biên của từng mục.

## Liên quan
- [[Bộ nhớ ưu tiên episode thô (gated consolidation)]]
- [[Phân loại tiến hoá bộ nhớ agent (phạm vi × nội dung)]]
- [[Thoái hoá bộ nhớ khi LLM gộp liên tục]]
- [[MemSkill]]
- [[xMemory]]
- [[Decoupling before aggregation (tách bằng chứng trước, gộp nhóm sau)]]
- [[Naive RAG]]
- [[Coverage và Localization (đánh giá quỹ đạo truy hồi)]]