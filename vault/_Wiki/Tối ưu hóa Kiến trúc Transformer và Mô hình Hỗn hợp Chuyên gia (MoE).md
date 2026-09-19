---
source_count: 7
sources:
- '[[2026-06-23_Everything_a_Senior_Engineer_Needs_to_Kn|2026-06-23 Everything a Senior
  Engineer Needs to Kn]]'
- '[[2026-06-23_Everything_a_Senior_Engineer_Needs_to_Kn]]'
- '[[2026-06-20_gist_LLM_Wiki_2]]'
- '[[2026-06-20_llm-wiki_GitHub]]'
- '[[2026-07-23_260609877_OnlineWiCER-Streaming]]'
- '[[2026-06-20_GitHub_-_nashsullm_wiki_LLM_Wiki_is_a_cr]]'
- '[[2026-06-21_httpsrawgithubusercontentcomnashsullm_wi]]'
status: draft
summary: Chi tiết về cấu trúc mạng chuyển tiếp (FFN), cơ chế chuyên gia hỗn hợp Mixture
  of Experts (MoE) và các kỹ thuật định tuyến chuyên gia quy mô lớn.
tags:
- type/concept
type: concept
updated: '2026-07-26'
aliases: []
---

# Tối ưu hóa Kiến trúc Transformer và Mô hình Hỗn hợp Chuyên gia (MoE)

Chi tiết về cấu trúc mạng chuyển tiếp (FFN), cơ chế chuyên gia hỗn hợp [[Mixture of Experts|MoE]], và các cơ chế định tuyến chuyên gia quy mô lớn.

Bên cạnh cơ chế [[Cơ chế Attention và Tối ưu hóa Vector trong Transformer|Attention]], tầng mạng chuyển tiếp (feed-forward network) trong transformer đóng vai trò mở rộng vector của mỗi token lên gấp $4$ lần chiều rộng trước khi nén thu nhỏ trở lại. Đối với transformer 512 chiều nguyên bản, các tham số feed-forward chiếm xấp xỉ $2.1$ triệu tham số cho mỗi tầng, cao gấp khoảng đôi so với lượng tham số mà tầng attention sử dụng.

### Mô Hình Hỗn Hợp Chuyên Gia (Mixture of Experts - MoE)
Ý tưởng [[Mixture of Experts|MoE]] bắt nguồn từ Shazeer et al. vào năm 2017 và ngày nay đã trở thành tiêu chuẩn cho các siêu mô hình nguồn mở nhờ khả năng tăng số lượng tham số tổng thể nhưng vẫn giữ nguyên lượng tham số hoạt động (active parameters) trên mỗi token ở mức thấp nhằm tiết kiệm chi phí tính toán:
* **Mixtral 8x7B**: Sở hữu $8$ chuyên gia với cơ chế định tuyến top-2, tổng cộng có $47$ tỷ tham số nhưng chỉ có $13$ tỷ tham số hoạt động trên mỗi token.
* **DeepSeek-V3**: Sở hữu tới $256$ chuyên gia cộng thêm $1$ chuyên gia chung (shared expert) với cơ chế định tuyến top-8, tổng cộng đạt $671$ tỷ tham số với $37$ tỷ tham số hoạt động trên mỗi token.

Ngoài ra, các thành phần như **induction heads** trong mô hình có khả năng nhận diện các mẫu lặp dạng $A \ B \dots \ A$ trong prompt để dự đoán rằng $B$ là token tiếp theo xuất hiện.

## Liên quan
- [[Attention Is All You Need]]
- [[Kiến trúc Transformer và Biểu diễn Token]]
- [[Nghiên cứu Kiến trúc và Tối ưu hóa LCLM]]
- [[Encoder-decoder compressor]]
- [[Tham số và Kỹ thuật Tối ưu hóa trong iMF]]
- [[Kiến trúc và Lịch sử Tiến hóa Transformer]]

This generative pre-training is the first step of an AI model, where it is trained on a massive general dataset to learn general-purpose representations and patterns (think grammar, language, reasoning). 
 Alec, together with Karthik Narasimhan, Tim Salimans and Ilya Sutskever, came up with GPT-1 in June 2018, a decoder-only transformer. 
 While Google was doubling down on BERT, OpenAI doubled down on Generative Pre-Training (GPT), pushing out GPT-2 in 2019 with the same architecture but roughly 10x the parameters and data. Now, the model could start doing tasks zero-shot from prompting, without any fine-tuning. GPT-3 in 2020 scaled another 100x. 
 What happened to the fine-tuning step? By GPT-3, the model showed that it mostly didn’t need it. A big enough model was smart enough to understand most tasks from a prompt alone. More work was put into post-training, which we will cover in a future chapter. 
 Encoder Only vs Encoder-Decoder Models

Repeat step 2-3 until the vocabulary hits your target size (which is a model hyperparameter, typically around 32-200k).

There are a couple of places where BPE falters. Here’s three of them: 
 Token spelling: “How many r’s are there in strawberry?” This is hard for a model because it could have broken out “straw” and “berry” into two different tokens, say token 2516 and 426. There would be no way for the model to know the spelling of token 426.

The model handles this by generating a unique positional vector for each index and merging it with the word vector . 
 Positional Vector: A 512-length vector is generated specifically for Position 1 . We used sine and [[Cosine similarity|cosine]] waves in 2017 since they would fluctuate strictly between -1 and 1 and would not overpower the actual meaning of words.

Step 1: “sat”’s Query dot-producted with every Key, then divided by √d k . 
 We then divide by √d k . This refers to the key dimension (e.g. if the Key is [0.1, -0.5, 0.9, 0.2], the dimension is 4, and the sqrt of that is 2). 
 The reason we do this is that dot products of bigger vectors produce bigger numbers: the variance of the dot product of two random d k -dimensional vectors grows to d k , so dividing by sqrt(d k ) brings the scores back to a sane scale before they hit the softmax. 
 Then we need to convert these scores to probabilities. 
 To do this, we use the softmax function. Softmax exponentiates each score and normalizes. 
 The reason for the exponent is to eliminate negative numbers, since e raised to any power is always positive.

Now to take this even more parallel, we can split up the vector dimension into multiple smaller vectors. Each of these smaller vectors is a head. In the paper, the model’s total vector dimension was set to 512, split into 8 heads of 64 dimensions each. Each head learns to look for something different: one might track which noun a word refers to, another might track syntax.

The 512-dimensional vector is split into 8 heads of 64 dims each. The heads run in parallel, then their outputs are concatenated back into a single 512-dim vector. 
 That 64 turns out to be a very hardware-friendly number. Remember GPU warps from the first chapter? A warp is a group of 32 threads executing in lockstep, so a 64-dimensional head divides cleanly across warps. These days, AI engineers choose the head dimension - usually 64, 128 or 256 - to align with the GPU’s Tensor Cores. 
 What do thousands of heads actually learn? Anthropic’s interpretability team found induction heads - heads that spot the pattern “A B ... A” in your prompt and predict B comes next. They’re one of the clearest known mechanisms behind in-context learning, where the model picks up a pattern from your prompt and continues it.

The FFN blows each token’s vector up 4x, bends it, and squashes it back. No token-to-token communication. 
 Why do we do this? When we blow up the vector, we can analyze it across many more dimensions. Think of a detective who empties a cramped case folder out across a huge table: in the origin

## Cập nhật [2026-07-26]

**Fact đã pin:**
- **Cơ chế Masking (Masking Matrices):** Trong quá trình huấn luyện, mô hình sử dụng ma trận mặt nạ để thiết lập các kết nối bất hợp pháp thành $-\infty$ trong hàm softmax, ngăn chặn việc "nhìn trộm" các token tương lai (tính chất tự hồi quy).
- **Nguyên nhân lỗi đếm ký tự (ví dụ: "strawberry"):** Lỗi này xuất phát từ quá trình tokenization, khi các từ bị chia nhỏ thành các token con (ví dụ: "straw" và "berry") khiến mô hình không thể truy xuất chính xác cách đánh vần của từng token, buộc phải dựa vào suy luận hoặc công cụ bên ngoài.
- **Cơ chế Rotary Positional Encoding (RoPE):** Thay vì cộng trực tiếp các số vị trí vào vector (gây nhiễu ngữ nghĩa), RoPE injects thứ tự bằng cách xoay các vector trong không gian toán học dựa trên chỉ số vị trí, giúp bảo toàn độ dài (ý nghĩa) của vector.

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