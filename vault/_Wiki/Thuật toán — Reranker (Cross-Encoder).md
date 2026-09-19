---
aliases:
- Reranker
- Cross-Encoder
- Cross Encoder
- re-rank
source_count: 2
sources:
- '[[2026-07-23_260609877_OnlineWiCER-Streaming|2026-07-23 260609877 OnlineWiCER-Streaming]]'
- '[[2026-06-21_SOTA_RAG_Variants_Overview|2026-06-21 SOTA RAG Variants Overview]]'
status: evergreen
summary: Đọc kỹ lại top-20 bằng cross-encoder (đưa CẢ câu hỏi + trang vào một lượt)
  để xếp lại chính xác hơn; opt-in vì chậm + thiên tiếng Anh.
tags:
- type/concept
- project/algorithms
type: concept
updated: '2026-07-24'
---

**Reranker** là bước **tuỳ chọn** (opt-in) đọc kỹ lại vài kết quả đầu để xếp lại cho chuẩn hơn. File:
`embeddings.py` → `rerank()`, gắn hook trong `wiki.py` → `search()`. Trang này giải thích **khác biệt cốt lõi
bi-encoder ↔ cross-encoder** — chỗ nhiều người nhầm.

## 1. Hai kiểu chấm độ liên quan

| | Bi-encoder (dùng ở vòng đầu, [[Cosine similarity|cosine]]) | Cross-encoder (reranker) |
|---|---|---|
| Cách làm | Embed **câu hỏi và trang RIÊNG LẺ** thành 2 vector, rồi so [[Cosine similarity\|cosine]] | Ghép **[câu hỏi + trang] thành MỘT chuỗi**, đưa qua model một lượt, xuất 1 điểm liên quan |
| Nhanh? | **Rất nhanh** — vector trang tính sẵn 1 lần, mỗi query chỉ 1 phép nhân | **Chậm** — phải chạy model cho **từng cặp** (query, trang) |
| Chính xác? | Khá — nhưng bỏ sót liên quan gián tiếp (2 vector "gặp nhau" quá muộn) | **Cao hơn hẳn** — model được nhìn query và trang **cùng lúc**, các từ "chú ý" chéo nhau |

**Trực giác vì sao cross-encoder chuẩn hơn:** bi-encoder giống hai người mô tả một bức tranh **riêng** rồi so lời
mô tả; cross-encoder giống **cùng nhìn một lúc** rồi phán — bắt được những khớp tinh vi (từ này giải thích từ kia)
mà bản mô tả rời đã đánh mất.

## 2. Vì sao chỉ re-score TOP-20 (không phải tất cả)

Cross-encoder tốn ~1 lần chạy model / cặp. Chấm cả nghìn trang thì quá đắt. Nên chiến lược **hai tầng** (chuẩn
của IR hiện đại): (1) [[Thuật toán — Hybrid Search|hybrid]] nhanh lọc còn **top-20**; (2) cross-encoder đọc kỹ và
**xếp lại trong 20 cái đó**. Ta chấp nhận: nếu đáp án không lọt top-20 ở vòng đầu thì reranker không cứu được —
đổi lại chi phí có trần.

## 3. Cách gắn trong dự án

- Bật bằng **env `SB_RERANKER=1`** (toàn cục, CLI/MCP) **hoặc** tham số `rerank=True` truyền từ web — **toggle
  🎯 "Chính xác cao"** ở tab Trò chuyện. Thread qua `search → query_context → answer`, và cả `_traverse` khi kèm [[Thuật toán — Multi-hop & Bandit|Đa bước]].
- Model: `Xenova/ms-marco-MiniLM-L-6-v2` (~22M tham số, huấn luyện trên **MS MARCO**).
- **Van 0-khớp-chữ giữ nguyên**; **offline/thiếu model CE → giữ nguyên thứ tự hybrid** (không sập).

## 4. Số đo (vì sao đáng)

Trên **HotpotQA** (đa-hop, tiếng Anh): hybrid **81 → 91% hit@1**, **77 → 83.2% recall@5**, MRR 0.884 → 0.944
(`docs/eval/bench-rerank-hotpot.md`) — chạm đẳng SOTA **trên CPU, 0 GPU, 0 [[Vector Database|vector DB]]**.

## 5. Giá trị AUROC và Thực nghiệm Tài chính liên quan
- Giá trị AUROC của mô hình classification head (dựa trên [[Llama 3.1 8B]]) là 0.728.
- Mô hình classification head được huấn luyện trên 76.000 bài báo tài chính.
- Việc dự đoán độ biến động bất thường (abnormal volatility) đạt tỷ lệ 1.49× realized forward volatility cho các bài báo được dự đoán là quan trọng (predicted-material).

## 6. Vì sao MẶC ĐỊNH TẮT (đánh đổi trung thực)

- **+2–4 giây/câu trên CPU** (phải chạy model cho 20 cặp văn dài).
- **CE MiniLM thiên tiếng Anh** → tiếng Việt/Nhật đã **bão hoà** (recall@5 ~97–100% ở vòng đầu) nên reranker gần
  như không thêm gì, chỉ thêm độ trễ. Golden vault thật: 80% = 80% (không hại, không lợi).
→ để **opt-in**: bật khi câu hỏi **tiếng Anh, đa-hop, cần chính xác cao**; tắt cho chat thường để giữ nhanh.

## 7. Nguồn (THẬT)

- **Cross-encoder re-ranking** — Nogueira & Cho, *"Passage Re-ranking with BERT"* (arXiv 1901.04085, 2019) —
  đặt nền cho monoBERT / cross-encoder rerank.
- **MS MARCO** — bộ dữ liệu ranking quy mô lớn (Bajaj et al., 2016) mà model được huấn luyện.
- Thư viện: cross-encoders của **sentence-transformers**; model chạy qua ONNX (`Xenova/…`).

## Liên quan
- [[Embedding Cache]]
- [[Corrective RAG]]
- [[Re-ranking (RAG)]]
- [[Thuật toán — BM25]]
- [[Thuật toán — Cascade Auto-Wikilink & df-filter]]
- [[Semantic Search]]
- [[Thuật toán — Embeddings (EmbeddingGemma)]]
- [[Thuật toán — Hybrid Search]] · [[Cosine similarity]] · [[Thuật toán — Multi-hop & Bandit]] · [[Tool — Truy hồi (Search, Query, Ask)]]
- [[Bản đồ — Thuật toán & Kỹ thuật (toàn bộ)]]
- [[RAPTOR (RAG)]]
- [[RAG-RL]]

## Cập nhật [2026-07-24]

## Bổ sung định lượng từ nguồn

[[Streaming Knowledge Compilation]]: Proactive
Materiality-Scored Pinning for Time-Evolving LLM
Wikis
Juan M. Huerta
Zinnia Tech Solutions
600 Steamboat Road
Greenwich, CT 06830, USA
juan.huerta@zinnia.com
Abstract
LLM wiki systems compile knowledge into pre-filled KV caches for efficient infer-
ence, but assume a static corpus—an assumption that fails whenever the underlying
information landscape evolves continuously. We formalizeStreaming Knowledge
Compilation: given a document stream, a fixed token budget, and future queries un-
known at ingestion time, maintain a compiled wiki that minimizes cumulative regret
against an offline oracle with perfect foresight. The enabling insight is amateriality
signal ϕt(k, n)∈[0,1] that scores the informational importance of document n for
entity k at time t and acts as a surrogate for query relevance, permitting proactive
pinning before queries arrive; we prove an O(√TlogK) regret bound where the
prediction-error term ε=E[|ϕ t − ˆϕt|] is the only domain-specific quantity. We
instantiate the framework in two domains:finance, where ϕt is abnormal stock
volatility predicted by a frozen [[Llama 3.1 8B]] classification head (AUROC = 0.728
on 76K articles, strict temporal split; 1.49× higher realized forward volatility for
predicted-material articles); andWikipedia, where ϕt is the Abnormal Edit Ratio
(AER), a cross-sectionally normalized edit velocity—demonstrating that the same
algorithm generalizes to non-financial streaming corpora under a different signal.
End-to-end QA evaluation on 173 matched pairs (finance) and 119 matched pairs
(Wikipedia) reveals a pervasive [[LLM-as-judge confound]] on post-training facts, es-
tablishing that regret analysis—not absolute QA scores—is the reliable evaluation
metric for compiled knowledge systems. Finance cumulative regret converges to
−20.0 (−0.12/step); Wikipedia regret is +16.0 (+0.13/step), with positive sign
confirming that Wikipedia edit content is genuinely post-training—richer context
consistently improves scores (No Wiki 3.80 vs. Oracle 4.74)—eliminating the
confound present in the finance evaluation. The predictive CEGAR formalization
and O(√TlogK) guarantee apply to any domain where knowledge gaps can be
predicted from streaming signals.
1 Introduction
The emergence of LLM wiki systems [Huerta, 2026, Chan et al., 2025] has established a compelling
alternative to [[Retrieval-Augmented Generation]] (RAG) [Lewis et al., 2020]: rather than retrieving
documents at query time, onecompilesa corpus into a structured wiki and pre-fills the LLM’s KV
cache, enabling fast, grounded inference without retrieval latency. The [[WiCER (Wiki-memory Compile, Evaluate, Refine)|WiCER algorithm]] [Huerta,
2026] formalizes this compilation through an iterativeCompile–Evaluate–Refineloop inspired by
counterexample-guided abstraction refinement (CEGAR) [Clarke et al., 2000]: compile a wiki,
evaluate it against probe questions, diagnose missing facts,pinthem, and recompile.
Preprint.
arXiv:2606.09877v1  [cs.LG]  3 Jun 2026

This framework implicitly assumes astaticunderlying corpus. In practice, this assumption fails
across a wide range of high-value domains. Consider a financial analyst wiki compiled on a Friday
evening for a portfolio of 50 stocks: by Monday morning, a DOJ antitrust investigation may have been
announced, an earnings surprise reported, or a CEO departed. Consider a medical [[Knowledge base]] for
clinical decision support: a drug recall, trial result, or updated dosing guideline may arrive overnight.
Consider a Wikipedia-backed QA system: the pages for major AI companies or geopolitical events
may receive hundreds of edits in a single day around a breaking development. In each case, the
wiki is stale before it is ever queried, and the fundamental challenge is not merelyupdatingit—it is
decidingwhichof the hundreds of daily documents warrant incorporation within a fixed token budget.
Our key insight is that the CEGAR “counterexample” need not be discovered reactively through QA
failures. Amateriality signal ϕt(k, n)∈[0,1] —scoring the informational importance of document n
for entity k at time t—can serve as a proxy for query relevance, enabling proactive pinning before
any query exposes a knowledge gap. What this signal is concretely is domain-specific: in finance, it
is [[Abnormal Stock Volatility]]; in Wikipedia, it is abnormal edit velocity. But the algorithm, theory, and
guarantees are entirely agnostic to this choice. This transforms the WiCER refinement loop from
reactive diagnosis toproactive, prediction-drivenknowledge maintenance.
We introduceOnline WiCER, an algorithm that operates on a continuous news stream:
1.Mine: Extract candidate facts from incoming news articles.
2. Score: Assess each fact’smarginalvalue using a state-aware scorer: a regression head on
the same frozen backbone that conditions on the current pin set, estimating the expected
regret reduction of each candidate given what is already pinned.
3. Pin: Greedily select facts that maximise marginal regret reduction under the token budget,
evicting stale pins via a decay-weighted priority queue.
4. Compile: Perform incremental wiki updates daily and full WiCER recompilation every Tr
steps.
Contributions.
1. Streaming Knowledge Compilationformalized as a budget-constrained online optimiza-
tion problem: maintain a compiled wiki against a streaming corpus, minimize regret against
an oracle with perfect foresight, and produce proactive pinning decisions from a domain-
specific materiality signalϕ t (§3).
2. TheOnline WiCER algorithm: proactive materiality-scored pinning, decay-weighted
eviction, and periodic WiCER recompilation, with formal convergence guarantees (§4).
3. Astate-aware marginal regret scorer: a regression head on a frozen backbone that
conditions on the current pin set and enables a greedy pin selection rule with a (1−1/e)
submodular approximation guarantee (§4.3).
4. Aregret decomposition theoremproving O(√TlogK) cumulative regret where the only
domain-specific term is the prediction errorε=E[|ϕ t − ˆϕt|], establishing that the framework
applies to any bounded [[Materiality Signal and Volatility Metrics|materiality signal]] (§5).
5. A formalization ofpredictive CEGAR, extending the reactive CEGAR paradigm to proac-
tive, prediction-driven refinement, applicable to any domain where knowledge gaps can be
predicted from streaming signals (§4.7).
6. Afinance instantiation: [[Abnormal Stock Volatility]] as ϕt, scored by a frozen [[Llama 3.1 8B]]
classification head (AUROC = 0.728, strict temporal split, 1.49× [[Realized Volatility]] ratio for
predicted-material articles); cumulative regret over 173 matched pairs converges to−20.0
(mean−0.12/step) (§6.1).
7. AWikipedia instantiation: [[Abnormal Edit Ratio (AER)]] as ϕt, demonstrating that the
identical algorithm achieves sub-linear regret on a non-financial, publicly available streaming
corpus (§6.2).
8. Amethodological finding: [[LLM-as-Judge Evaluation]] is confounded on post-training facts;
regret analysis on matched pairs is the reliable metric for compiled knowledge systems
where the backbone’s parametric memory is a confound (§7.1.8).
2

2 Related Work
Knowledge compilation and LLM wikis.RAG [Lewis et al., 2020] retrieves relevant documents
at query time, incurring latency and retrieval noise. [[Cache-Augmented Generation (CAG)]] [Chan
et al., 2025] and the LLM wiki pattern pre-fill the [[KV Cache]] with compiled knowledge, trading
compilation cost for inference speed. RAPTOR [Sarthi et al., 2024] builds hierarchical summaries;
[[GraphRAG]] [Edge et al., 2024] constructs knowledge graphs. WiCER [Huerta, 2026] introduces
iterative refinement via CEGAR-inspired pinning. All assume a static corpus. We extend WiCER to
the streaming setting.
Financial NLP and LLM-based prediction.[[FinBERT]] [Araci, 2019] adapts BERT [Devlin et al.,
2019] for financial sentiment; [[BloombergGPT]] [Wu et al., 2023] trains a domain-specific LLM on
financial data. Recent work explores LLMs for stock prediction [Lopez-Lira and Tang, 2023, Xie et al.,
2023] and financial instruction tuning [Zhang et al., 2023, Yang e

## Links
- https://alphaxiv.org/abs/2407.21059 ([[Modular RAG]])
- https://alphaxiv.org/abs/2501.09136 ([[Agentic RAG]])
- https://alphaxiv.org/abs/2506.05690 ([[GraphRAG|Graph RAG]])
- https://alphaxiv.org/abs/2502.01113 ([[GFM-RAG]])
- https://alphaxiv.org/abs/2602.03442 ([[A-RAG]])
- https://alphaxiv.org/abs/2504.08748 (MRAG)
- https://alphaxiv.org/abs/2504.12330 ([[HM-RAG (Hierarchical Multi-Agent Multimodal RAG)|HM-RAG]])
- https://alphaxiv.org/abs/2503.12759 ([[RAG-RL]])
- https://alphaxiv.org/abs/2601.02993 ([[Stable-RAG]])
- https://alphaxiv.org/abs/2505.03275 ([[RAG-MCP]])
- https://alphaxiv.org/abs/2604.18509 ([[MASS-RAG]])