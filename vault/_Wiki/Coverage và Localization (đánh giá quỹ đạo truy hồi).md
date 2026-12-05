---
type: concept
tags:
- type/concept
sources:
- 2026-11-30_arxiv_260505242_Beyond_Semantic_Similarity_Ret
updated: '2026-12-06'
status: draft
source_count: 1
aliases:
- Coverage (truy hồi agentic)
- Localization score
- Trajectory-level retrieval metrics
summary: 'Hai thước đo cấp quỹ đạo cho tìm kiếm agentic: coverage (có chạm tài liệu
  gold không) và localization (khoanh được đoạn bằng chứng nhỏ cỡ nào).'
---

# Coverage và Localization (đánh giá quỹ đạo truy hồi)

Độ chính xác câu trả lời cuối không đủ để hiểu một agent tìm kiếm **thành công hay thất bại theo kiểu nào**. Paper [[Direct Corpus Interaction (DCI)]] đề xuất hai thước đo **cấp quỹ đạo** (trajectory-level) để so retriever với cách agent tra thẳng kho [DCI, arXiv 2605.05242](https://arxiv.org/abs/2605.05242):

- **Coverage** — quỹ đạo có *chạm tới* tài liệu gold hay không (độ tiếp cận rộng).
- **Localization** — sau khi chạm tới, quỹ đạo *thu hẹp* về một đoạn bằng chứng nhỏ, dùng được, hiệu quả đến đâu (cô lập bằng chứng *bên trong* tài liệu).

Ký hiệu: $\mathcal{D}^{*}(q)$ là tập tài liệu gold của câu hỏi $q$; $\mathcal{M}(q,\tau)\subseteq\mathcal{D}^{*}(q)$ là các tài liệu gold xuất hiện trên quỹ đạo $\tau$ — "xuất hiện" khi nó hiện rõ trong vết chạy, dưới dạng snippet truy hồi hoặc file do một lời gọi công cụ trả về.

## Coverage

$$\texttt{coverage}_{\texttt{any}}(q,\tau)=\mathbb{1}\left[|\mathcal{M}(q,\tau)|\geq 1\right],\quad \texttt{coverage}_{\texttt{mean}}(q,\tau)=\frac{|\mathcal{M}(q,\tau)|}{|\mathcal{D}^{*}(q)|},\quad \texttt{coverage}_{\texttt{all}}(q,\tau)=\mathbb{1}\left[|\mathcal{M}(q,\tau)|=|\mathcal{D}^{*}(q)|\right]$$

`any` = chạm được ít nhất một gold; `mean` = tỉ lệ gold được chạm (chính là recall); `all` = chạm đủ cả bộ gold. Đây là thước đo **tầm với**, không nói gì về việc dùng bằng chứng bên trong tài liệu.

## Localization

Quỹ đạo $\tau=(o_{1},\ldots,o_{T})$ là chuỗi quan sát. Mỗi quan sát phơi ra $\mathcal{R}(o_{t})=\{(d_{t,1},\sigma_{t,1}),\ldots,(d_{t,n},\sigma_{t,n})\}$ — tài liệu $d_{t,i}$ và snippet $\sigma_{t,i}$ dài $\ell_{t,i}=|\sigma_{t,i}|$ ký tự. Đơn vị đo là **đoạn ký tự độ dài cố định** $c_{\mathrm{seg}}$ chứ không phải dòng, vì bản xuất web/PDF hay dồn bố cục thành dòng rất dài.

Hai phép chuẩn hoá:

$$\nu(x)=\max\left(1,\left\lceil\frac{x}{c_{\mathrm{seg}}}\right\rceil\right),\qquad \psi(a;b)=\max\left(1-\frac{\log a}{\log b},\,0\right)\ \text{với } 1\leq a\leq b,\ b>1,\quad \psi(a;1)=1$$

$\nu$ đổi độ dài ký tự ra số đoạn; $\psi$ cho điểm cao khi $a$ nhỏ so với $b$. Điểm của một ứng viên khớp với tài liệu gold $d^{*}$:

$$\texttt{seg-score}(d_{t,i};d^{*})=\psi\left(\nu(\ell_{t,i});\nu(|d^{*}|)\right)$$

— snippet càng nhỏ so với cả tài liệu gold thì điểm càng cao. Lấy điểm tốt nhất trên mỗi gold, rồi trung bình trên các gold đã chạm:

$$s(d^{*},\tau)=\max_{d_{t,i}\in\mathcal{H}(d^{*},\tau)}\texttt{seg-score}(d_{t,i};d^{*}),\qquad \texttt{localization}(q,\tau)=\frac{1}{|\mathcal{M}(q,\tau)|}\sum_{d^{*}\in\mathcal{M}(q,\tau)}s(d^{*},\tau)$$

Localization cao nghĩa là agent không chỉ *tới được* tài liệu liên quan mà còn *rút ra được* bằng chứng cô đọng từ nó.

## Kết quả đo: đánh đổi giữa phủ rộng và khoanh vùng

100 câu [[BrowseComp-Plus]], cùng [[GPT-5]].4-nano (chi phí chỉ tính phía agent):

| Phương pháp | Tool TB | Chi phí/câu ($) | cov. any | cov. mean (recall) | cov. all | Localization TB | Acc. |
|---|---|---|---|---|---|---|---|
| Retrieval BM25 | 19.07 | 0.0527 | 63.0 | 42.8 | 17.0 | 23.5 | 32.0 |
| Retrieval Qwen3-Embedding-8B | 17.55 | 0.0498 | 74.0 | 56.7 | 28.0 | 21.7 | 45.0 |
| DCI-Agent-Lite (L4) | 35.35 | 0.1021 | 70.0 | 28.0 | 1.0 | **48.4** | **73.0** |

DCI phủ gold **thấp hơn nhiều** về trung bình (28.0 so với 56.7), coverage_any tương đương (70.0 so với 74.0), nhưng localization **gấp hơn hai lần** (48.4 so với 21.7) — và độ chính xác hơn **28 điểm** dù gọi công cụ gấp khoảng đôi. Vì câu BrowseComp-Plus thường chỉ có 1–4 tài liệu gold, tìm được *một* tài liệu tốt rồi khai thác sâu đáng giá hơn gom đủ cả chuỗi [DCI, arXiv 2605.05242](https://arxiv.org/abs/2605.05242).

Bài học chung: **recall cao không đồng nghĩa trả lời đúng** — ca "lấy đủ gold mà vẫn sai" (59 câu trong phân tích của paper) chỉ lộ ra khi đo cả localization.

## Liên quan
- [[Direct Corpus Interaction (DCI)]]
- [[Runtime Context Management (agent tìm kiếm dài hơi)]]
- [[Information retrieval]]