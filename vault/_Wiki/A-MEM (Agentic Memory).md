---
aliases:
- A-MEM
- Agentic Memory
- Bộ nhớ tác tử
source_count: 3
sources:
- '[[2026-06-21_250212110_A-MEM_Agentic_Memory_for_LLM_A|A-MEM (arXiv 2502.12110)]]'
- '[[2026-07-23_260609877_OnlineWiCER-Streaming|2026-07-23 260609877 OnlineWiCER-Streaming]]'
- '[[2026-06-21_250212110_A-MEM_Agentic_Memory_for_LLM_A|2026-06-21 250212110 A-MEM
  Agentic Memory for LLM A]]'
status: review
summary: Hệ thống bộ nhớ tự quản cho LLM agent, tổ chức ký ức thành mạng note liên
  kết kiểu Zettelkasten (arXiv 2502.12110).
tags:
- type/concept
type: concept
updated: '2026-07-24'
---

**A-MEM** (Agentic Memory, arXiv:2502.12110, NeurIPS 2025, công bố bởi Wujiang Xu, Zujie Liang, Kai Mei, Hang Gao, Juntao Tan và Yongfeng Zhang) là hệ thống **bộ nhớ mang tính tác nhân (agentic memory system)** cho [[AI Agent]] dựa trên [[Large Language Model|LLM]]. Hệ thống này giải quyết hạn chế của các phương pháp lưu trữ truyền thống (vốn thiếu khả năng tổ chức phức tạp và độ thích ứng linh hoạt trên nhiều tác vụ) bằng cách tổ chức ký ức thành **mạng lưới liên kết chặt chẽ kiểu [[Zettelkasten]]** thay vì kho phẳng.

## Nguyên lý hoạt động và Cấu trúc
Lấy cảm hứng từ phương pháp [[Zettelkasten]], A-MEM tổ chức tri thức thông qua cơ chế lập chỉ mục và liên kết động (dynamic indexing and linking):

1. **Tạo ghi chú có cấu trúc:** Khi một ký ức mới được đưa vào, hệ thống tạo ra một ghi chú (note) toàn diện chứa nhiều thuộc tính cấu trúc bao gồm mô tả ngữ cảnh, từ khóa (keywords) và thẻ (tags).
2. **Thiết lập liên kết ngữ nghĩa:** Hệ thống phân tích lịch sử trí nhớ để tìm ra các điểm tương đồng ý nghĩa và thiết lập các mối nối (links) tại các vị trí có sự tương đồng ý nghĩa có ý nghĩa.
3. **Tiến hóa trí nhớ (Memory Evolution - Cốt lõi):** Quá trình nạp ký ức mới có thể kích hoạt việc **cập nhật ngược** nội dung, ngữ cảnh và thuộc tính của các ký ức lịch sử sẵn có. Cơ chế này giúp mạng lưới tự tinh chỉnh và làm sâu sắc thêm hiểu biết.

## Đánh giá hiệu quả
Các thử nghiệm thực nghiệm trên 6 mô hình nền tảng ([[Frontier LLMs]]) cho thấy A-MEM mang lại sự cải thiện vượt trội so với các baseline SOTA hiện có.

## Mở rộng sang Streaming Wiki & Materiality
Trong các hệ thống wiki thời gian thực (như **Online WiCER**), tri thức từ các dòng dữ liệu streaming được quản lý thông qua tín hiệu **materiality** $\phi_t(k, n) \in [0, 1]$ (đo lường độ quan trọng thông tin của tài liệu $n$ cho thực thể $k$ tại thời điểm $t$). 
- Trong lĩnh vực tài chính, tín hiệu materiality này được định nghĩa là **Abnormal Volatility Ratio (AVR)** — tỷ lệ biến động thực tế so với trung bình thị trường trong 5 ngày giao dịch tiếp theo (hoặc độ lệch biến động giá thực tế so với mức trung bình trong 5 ngày tới vượt quá 2 lần mức trung bình thị trường).
- Tín hiệu này được dự đoán bởi một **classification head** (đầu phân loại) nhẹ gắn trên mô hình **Llama 3.1 8B** đã đóng băng (frozen backbone) (đạt AUROC = 0.728 trên 76K bài báo với strict temporal split; mang lại 1.49× realized forward volatility cao hơn cho các bài báo được dự đoán là quan trọng).
- Mục đích sử dụng: Ưu tiên đưa các tin tức có khả năng gây biến động giá mạnh vào wiki một cách chủ động (**proactive pinning**) thay vì chờ đợi truy vấn từ người dùng, qua đó tối ưu hóa quản lý tri thức trong điều kiện ngân sách token hạn chế.

## Liên hệ Second Brain
Đây là nền lý thuyết cho lớp **Memory Evolution v4.0**:
- Note [[Zettelkasten]] ↔ trang wiki nối bằng wikilink.
- "Cập nhật ngược note cũ" ↔ `evolve_neighbors` + [[Case 6 — Supersede (claim cũ sai)]].
- So với [[Mem0]] (thiên về trích xuất và cập nhật fact), A-MEM thiên về **tổ chức mạng + tiến hoá liên kết**.

## Liên quan
- [[AI Agent]]
- [[Zettelkasten]]
- [[Knowledge Graph]]
- [[Mem0]]
- [[Agentic RAG]]
- [[Frontier LLMs]]
- [[ARCH models]]
- [[Abnormal Stock Volatility]]

## Cập nhật [2026-07-24]

## Bổ sung định lượng từ nguồn

Submission history 
 From: Wujiang Xu [ view email ] 
 [v1] Mon, 17 Feb 2025 18:36:14 UTC (603 KB) 
 [v2] Mon, 3 Mar 2025 04:14:02 UTC (603 KB) 
 [v3] Tue, 4 Mar 2025 15:09:10 UTC (603 KB) 
 [v4] Mon, 14 Apr 2025 15:21:49 UTC (603 KB) 
 [v5] Fri, 18 Apr 2025 17:26:57 UTC (603 KB) 
 [v6] Sun, 11 May 2025 18:10:25 UTC (2,620 KB) 
 [v7] Wed, 21 May 2025 05:16:32 UTC (2,629 KB) 
 [v8] Tue, 27 May 2025 02:44:13 UTC (1,002 KB) 
 [v9] Mon, 2 Jun 2025 22:21:21 UTC (995 KB) 
 [v10] Tue, 15 Jul 2025 00:44:52 UTC (600 KB) 
 [v11] Wed, 8 Oct 2025 01:46:37 UTC (607 KB)

Streaming Knowledge Compilation: Proactive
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
volatility predicted by a frozen Llama 3.1 8B classification head (AUROC = 0.728
on 76K articles, strict temporal split; 1.49× higher realized forward volatility for
predicted-material articles); andWikipedia, where ϕt is the Abnormal Edit Ratio
(AER), a cross-sectionally normalized edit velocity—demonstrating that the same
algorithm generalizes to non-financial streaming corpora under a different signal.
End-to-end QA evaluation on 173 matched pairs (finance) and 119 matched pairs
(Wikipedia) reveals a pervasive LLM-as-judge confound on post-training facts, es-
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
alternative to retrieval-augmented generation (RAG) [Lewis et al., 2020]: rather than retrieving
documents at query time, onecompilesa corpus into a structured wiki and pre-fills the LLM’s KV
cache, enabling fast, grounded inference without retrieval latency. The WiCER algorithm [Huerta,
2026] formalizes this compilation through an iterativeCompile–Evaluate–Refineloop inspired by
counterexample-guided abstraction refinement (CEGAR) [Clarke et al., 2000]: compile a wiki,
evaluate it against probe questions, diagnose missing facts,pinthem, and recompile.
Preprint.
arXiv:2606.09877v1  [cs.LG]  3 Jun 2026

This framework implicitly assumes astaticunderlying corpus. In practice, this assumption fails
across a wide range of high-value domains. Consider a financial analyst wiki compiled on a Friday
evening for a portfolio of 50 stocks: by Monday morning, a DOJ antitrust investigation may have been
announced, an earnings surprise reported, or a CEO departed. Consider a medical knowledge base for
clinical decision support: a drug recall, trial result, or updated dosing guideline may arrive overnight.
Consider a Wikipedia-backed QA system: the pages for major AI companies or geopolitical events
may receive hundreds of edits in a single day around a breaking development. In each case, the
wiki is stale before it is ever queried, and the fundamental challenge is not merelyupdatingit—it is
decidingwhichof the hundreds of daily documents warrant incorporation within a fixed token budget.
Our key insight is that the CEGAR “counterexample” need not be discovered reactively through QA
failures. Amateriality signal ϕt(k, n)∈[0,1] —scoring the informational importance of document n
for entity k at time t—can serve as a proxy for query relevance, enabling proactive pinning before
any query exposes a knowledge gap. What this signal is concretely is domain-specific: in finance, it
is abnormal stock volatility; in Wikipedia, it is abnormal edit velocity. But the algorithm, theory, and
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
applies to any bounded materiality signal (§5).
5. A formalization ofpredictive CEGAR, extending the reactive CEGAR paradigm to proac-
tive, prediction-driven refinement, applicable to any domain where knowledge gaps can be
predicted from streaming signals (§4.7).
6. Afinance instantiation: abnormal stock volatility as ϕt, scored by a frozen Llama 3.1 8B
classification head (AUROC = 0.728, strict temporal split, 1.49× realized volatility ratio for
predicted-material articles); cumulative regret over 173 matched pairs converges to−20.0
(mean−0.12/step) (§6.1).
7. AWikipedia instantiation: Abnormal Edit Ratio (AER) as ϕt, demonstrating that the
identical algorithm achieves sub-linear regret on a non-financial, publicly available streaming
corpus (§6.2).
8. Amethodological finding: LLM-as-judge evaluation is confounded on post-training facts;
regret analysis on matched pairs is the reliable metric for compiled knowledge systems
where the backbone’s parametric memory is a confound (§7.1.8).
2

2 Related Work
Knowledge compilation and LLM wikis.RAG [Lewis et al., 2020] retrieves relevant documents
at query time, incurring latency and retrieval noise. Cache-augmented generation (CAG) [Chan
et al., 2025] and the LLM wiki pattern pre-fill the KV cache with compiled knowledge, trading
compilation cost for inference speed. RAPTOR [Sarthi et al., 2024] builds hierarchical summaries;
GraphRAG [Edge et al., 2024] constructs knowledge graphs. WiCER [Huerta, 2026] introduces
iterative refinement via CEGAR-inspired pinning. All assume a static corpus. We extend WiCER to
the streaming setting.
Financial NLP and LLM-based prediction.FinBERT [Araci, 2019] adapts BERT [Devlin et al.,
2019] for financial sentiment; BloombergGPT [Wu et al., 2023] trains a domain-specific LLM on
financial data. Recent work explores LLMs for stock prediction [Lopez-Lira and Tang, 2023, Xie et al.,
2023] and financial instruction tuning [Zhang et al., 2023, Yang e