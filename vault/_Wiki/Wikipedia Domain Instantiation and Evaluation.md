---
aliases:
- Wikipedia Domain Instantiation
- Wikipedia Domain Evaluation
source_count: 4
sources:
- '[[2026-07-23_260609877_OnlineWiCER-Streaming|2026-07-23 260609877 OnlineWiCER-Streaming]]'
- '[[2026-07-23_260609877_OnlineWiCER-Streaming]]'
- '[[2026-07-23_260221221_LatentContextCompilation]]'
- '[[2026-07-23_240514831_HippoRAG]]'
status: draft
summary: Nghiên cứu thực nghiệm đánh giá mô hình Online WiCER trên dữ liệu Wikipedia,
  sử dụng chỉ số AER để phân tích động lực cập nhật tri thức.
tags:
- type/concept
type: concept
updated: '2026-07-26'
---

# Wikipedia Domain Instantiation and Evaluation

Đánh giá thực nghiệm mô hình [[Online WiCER framework]] trên cơ sở dữ liệu chỉnh sửa bản sửa đổi Wikipedia, sử dụng Tỷ lệ Chỉnh sửa Bất thường (AER) để phân tích động lực học cập nhật tri thức.

## Tập dữ liệu và Phương pháp Đánh giá AER
Miền Wikipedia thu thập siêu dữ liệu bản sửa đổi cho 25 thực thể thuộc năm danh mục trong cửa sổ hai năm từ 2024 đến 2025. Đánh giá QA cuối cùng trên 119 cặp khớp sử dụng Tỷ lệ Chỉnh sửa Bất thường (Abnormal Edit Ratio - AER) làm vận tốc chỉnh sửa được chuẩn hóa theo lát cắt ngang (cross-sectionally normalized edit velocity). 

Trong thực nghiệm này, hiện tượng thiên vị lựa chọn thực thể (entity selection bias) đã xuất hiện do việc lựa chọn trước 25 bài báo có tốc độ chỉnh sửa cao. Các chiến lược truy hồi và biên dịch trong môi trường này bao gồm:
- **No Wiki:** Đạt điểm QA thấp nhất ở mức $3.80$.
- **FIFO và Oracle:** Đạt điểm QA tối đa ở mức $4.74 \pm 0.60$ với mẫu $N = 232$.
- **[[Online WiCER]]:** Đạt điểm QA tổng hợp là $4.57 \pm 0.74$ với mẫu $N = 119$.

## Kết quả Hối hận và So sánh Hiệu năng
Khác với miền tài chính mang lại mức hối hận âm, việc sử dụng điểm số AER trong môi trường Wikipedia tạo ra hối hận dương là $+16.0$ tổng cộng và $+0.13$ mỗi bước so với mô hình Oracle. Bối cảnh ngữ cảnh phong phú liên tục cải thiện điểm số, so sánh giữa No Wiki (đạt $3.80$) và Oracle (đạt $4.74$). 

Toàn bộ quá trình biên dịch đầy đủ trong hệ thống kế thừa các đảm bảo hội tụ của [[WiCER]], hội tụ trong tối đa 2 vòng lặp nhờ áp dụng cơ chế tinh chỉnh lấy cảm hứng từ [[CEGAR (Counterexample-Guided Abstraction Refinement)]] kết hợp [[Fact Pinning]].

## Liên quan
- [[Applied ontology]]
- [[Abnormal Edit Ratio (AER)]]
- [[BatchWiCER and Academic References]]
- [[Online WiCER]]
- [[Finance domain instantiation (Online WiCER)]]

## Cập nhật [2026-07-26]

## Cập nhật từ truy vấn (Reactive CEGAR)

> Câu hỏi: hôm nay, tôi đã thử nghiệm điều gì? Cảm nhận của tôi ra sao

**Fact đã pin:**
- **Cơ chế hoạt động của [[Sakana Fugu]]:** Sakana Fugu sử dụng hệ thống điều phối đa tác nhân (multi-agent orchestration) dựa trên các nghiên cứu ICLR 2026 ([[Trinity and Conductor|Trinity]] và Conductor) để tự động quyết định việc xử lý tác vụ trực tiếp hoặc chia nhỏ cho các chuyên gia, thay vì sử dụng các quy tắc if-else cứng nhắc.
- **Khả năng tự cải thiện (Recursive Orchestration):** Sakana Fugu có khả năng tự đọc kết quả đầu ra của chính nó để đánh giá chiến lược điều phối và thực hiện các bước sửa lỗi (re-do) mà không cần huấn luyện lại.
- **Mô hình định giá và gói dịch vụ:** Sakana Fugu cung cấp các gói đăng ký hàng tháng ($20, $100, $200) và mô hình tính phí theo token (pay-as-you-go) với mức giá $5 cho 1 triệu token đầu vào và $30 cho 1 triệu token đầu ra đối với phiên bản Fugu Ultra.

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
alternative to [[Retrieval Augmented Generation]] (RAG) [Lewis et al., 2020]: rather than retrieving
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
failures. Amateriality signal ϕt(k, n)∈[