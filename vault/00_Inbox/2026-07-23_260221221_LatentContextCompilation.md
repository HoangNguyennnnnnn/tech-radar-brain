---
confidence: low
created: 2026-07-23
ingested_at: '2026-07-24'
ingested_hash: c8a7fd4d29b8446748e44d0155c48e00bb69f2c6
source: file:2602.21221_LatentContextCompilation.pdf
status: draft
tags:
- type/file-capture
- type/pdf
type: file-capture
wiki_status: ingested
---

# 2602.21221_LatentContextCompilation

> Nguồn (file): 2602.21221_LatentContextCompilation.pdf

## Trang 1

Latent Context Compilation: Distilling Long Context into Compact Portable
Memory
Zeju Li 1 2 Yizhou Zhou † 2 Qiang Xu † 1
Abstract
Efficient long-context LLM deployment is stalled
by a dichotomy between amortized compression,
which struggles with out-of-distribution gener-
alization, and Test-Time Training, which incurs
prohibitive synthetic data costs and requires mod-
ifying model weights, creating stateful param-
eters that complicate concurrent serving. We
proposeLatent Context Compilation, a frame-
work that fundamentally shifts context process-
ing from adaptation to compilation. By utiliz-
ing a disposable LoRA module as a compiler,
we distill long contexts into compactbuffer to-
kens—stateless, portable memory artifacts that are
plug-and-play compatible with frozen base mod-
els. Crucially, we introduce a self-aligned opti-
mization strategy that eliminates the need for syn-
thetic context-relevant QA pairs. By regularizing
context reconstruction task with context-agnostic
random queries, we force compressed tokens to
reside within the model’s existing instruction-
following manifold. Experiments with Llama-3.1-
8B demonstrate that Latent Context Compilation
preserves fine-grained details and reasoning ca-
pabilities where prior methods falter, effectively
decoupling memory density from model parame-
ters even at a 16×compression ratio.
1. Introduction
While LLMs now support million-token windows, the
quadratic cost of attention and prohibitive KV cache foot-
prints create a “Context Bottleneck” that renders scalable
deployment cost-prohibitive. Consequently, High-Fidelity
Context Compression has become imperative to reduce in-
put length without compromising semantic integrity.
†Corresponding Author 1The Chinese University of
Hong Kong 2Bytedance. Correspondence to: Zeju
Li <zjli24@cse.cuhk.edu.hk>, Yizhou Zhou <zhouy-
izhou@bytedance.com>, Qiang Xu<qxu@cse.cuhk.edu.hk>.
Preprint. February 26, 2026.
Current approaches generally fall into two paradigms, each
facing a fundamental trade-off. The first, Amortized Com-
pression (or General Context Compression), learns a fixed
policy to compress inputs. Methods like LLMLingua (Pan
et al., 2024), 500xCompressor (Li et al., 2025), and ICAE
(Ge et al., 2023) are efficient but suffer from a general-
ization gap: a compressor trained on a pre-defined corpus
inevitably struggles to capture the fine-grained nuances of
out-of-distribution (OOD) contexts at test time. They of-
ten sacrifice detail for brevity, making them unsuitable for
precision-critical tasks.
To bridge this gap, recent research has pivoted towards
Instance-Specific Optimization, leveraging the emerging
paradigm of “Test-Time Compute” to adapt models dy-
namically. This landscape is generally divided into two
streams, yet neither fully resolves the efficiency-deployment
dilemma.
• Test-Time Adaptation (TTA)(Hu et al., 2025; Niu et al.,
2024), optimizes the model to align with the test data
distribution. While effective for mitigating domain
shifts, TTA primarily targets prediction robustness
rather than dimensionality reduction; the raw context
is still required as input, leaving the prohibitive com-
putational overhead unresolved.
• Test-Time Training (TTT)(Wang et al., 2024; Cao et al.,
2025; Muhtar et al., 2024), attempts to address this
by “memorizing” specific context content directly into
model parameters. However, this introduces signifi-
cantarchitectural friction. By encoding memory into
weights, these methods transform the LLM from a
stateless engine into a stateful entity. While these
weights are technically swappable, managing concur-
rent requests with different parameter states precludes
standard KV-caching optimizations and complicates
high-throughput serving. Furthermore, this parameter
coupling risks degrading general reasoning capabilities
due to overfitting on the specific context.
In this paper, we proposeLatent Context Compilation,
a novel framework that fundamentally shifts context pro-
cessing fromadaptationtocompilation. Synthesizing the
1
arXiv:2602.21221v1  [cs.LG]  31 Jan 2026

## Trang 2

Latent Context Compilation: Distilling Long Context into Compact Portable Memory
Table 1.Comparison of our Latent Context Compilation with other methods on training stage and inference stage.
Method Hierarchy Training Stage Inference Stage
Pretraining Context-relevant Queries Optimization Target Inference Dependency Frozen Parameter
General Compression
LLMLingua2 (Pan et al., 2024)✓ ✗ Global Encoder
θenc(Fixed)
Memory Slots /
Soft Prompts ✓AutoCompressor (Chevalier et al., 2023)✓ ✗
GIST (Mu et al., 2023)✓ ✗
Test Time Adaption
TLM (Hu et al., 2025)✗ ✓ Model Weights
∆θ(Distribution)
LoRA Weights +
Raw Context ✗SIFT (H¨ubotter et al., 2024)✗ ✓
TTT-NN (Hardt & Sun, 2023)✗ ✓
Test Time Training
Temp-LoRA (Wang et al., 2024)✗ ✗ Model Weights
∆θ(Instance-Specific)LoRA Weights ✗StreamAdapter (Muhtar et al., 2024)✗ ✓
InfiniteICL (Cao et al., 2025)✗ ✓
Latent Context Compilation ✗ ✗ Buffer Tokens Buffer Tokens
(KV Cache Only) ✓
instance-specificity of TTT with the deployment efficiency
of standard caching, we leverage a disposable LoRA mod-
ule as a compiler to distill the context into a compact set of
Buffer Tokens(Input KV cache). Crucially, this results in
Data Portabilityrather than weight portability: the LoRA
is discarded after optimization, leaving a portable memory
artifact that can be plugged into the frozen base model as
standard input. To ensure this compilation is robust without
ground-truth supervision, we introduce a self-aligned opti-
mization strategy: we optimize for Context Reconstruction
Task to ensure high fidelity, while simultaneously regulariz-
ing the model with context-agnostic random queries to main-
tain its general instruction-following manifold. A detailed
comparison of methodological differences is presented in
Table 1, highlighting how Latent Context Compilation over-
comes the stateful limitations of TTT and the generalization
gap of Amortized Compression.
To validate our approach, we employ Llama-3.1-8B-Instruct
(Grattafiori et al., 2024) across a diverse suite of bench-
marks. On context-specific QA and summarization tasks,
Latent Context Compilationsignificantly outperforms
baselines, confirming that our buffer tokens successfully
encode both the fine-grained details and global semantics
required for high-fidelity retrieval. Crucially, on general
reasoning benchmarks, we demonstrate that the model main-
tains performance parity with the original base model. This
proves that our context self-aligned training successfully
prevents the catastrophic forgetting common in prior distilla-
tion works, preserving the model’s fundamental capabilities
while compressing memory.
Our contributions are summarized as follows:
• We introduceLatent Context Compilation, a frame-
work that uses a disposable LoRA to compile contexts
into portable Buffer Tokens. This decouples memory
from model weights, overcoming the stateful serving
bottlenecks of Test-Time Training.
• We propose a self-aligned optimization strategy that
combines context reconstruction task with agnostic
queries regularization. This prevents manifold collapse
and ensures high-fidelity compression without the cost
or bias of synthetic data.
• Experiments demonstrate that Latent Context Compila-
tion achieves a 16× - 32× compression ratio with sig-
nificantly higher retention than extractive and weight-
based baselines, while fully preserving general reason-
ing capabilities.
2. Related Work
2.1. General Context Compression
Current strategies for long-context efficiency primarily rely
on learning a general-purpose compression policy over large-
scale datasets, generally falling into extractive pruning or
amortized soft compression categories. Extractive prun-
ing strategies, such as LLMLingua (Jiang et al., 2023),
LLMLingua-2 (Pan et al., 2024), KV cache compression
(Liu et al., 2025; Devoto et al., 2025) and Selective Context
(Li et al., 2023), operate by employing budget controllers or
distilled token classifiers to explicitly identify and remove
tokens deemed redundant based on information-theoretic
metrics. However, physically severing tokens from the se-
quence risks disrupting long-range dependencies and dimin-
ishing context integrity (Li et al., 2024; Zhang et al., 2023),
particularly in tasks requiring fine-grained reasoning.
Alternatively, amortized soft compression approaches fo-
cus on condensing text into compact latent representa-
tions or memory slots to preserve semantic information.
This paradigm encompasses autoencoder-based models like
ICAE (Ge et al., 2023) and AutoCompressors (Chevalier
et al., 2023), which leverage massive pre-training on autoen-
coding objectives to encode long contexts into summary
vectors. Other works explore soft prompt learning, such
2

## Trang 3

Latent Context Compilation: Distilling Long Context into Compact Portable Memory
as Gist Tokens (Mu et al., 2023; Deng et al., 2025) and
contrastive conditioning (Wingate et al., 2022), or introduce
specialized compression modules, including Activation Bea-
con (Zhang et al., 2024), retrieval-augmented compressors
like RECOMP (Xu et al., 2023), and lightweight adapters
for streaming contexts (Kim et al., 2024; Liu & Qiu, 2025).
While these amortized methods offer efficient inference,
they fundamentally suffer from thegeneralization gap: they
rely on a fixed compression function learned from a pre-
defined training distribution. Consequently, they often gen-
eralize poorly to out-of-distribution (OOD) texts and require
expensive pre-training to cover diverse domains.
2.2. Test-Time Adaptation
Test-Time Adaptation (TTA) focuses on adapting the model
to specific test instances to mitigate distribution shifts, pri-
marily aiming to improve prediction accuracy rather than
achieving dimensionality reduction. Standard approaches,
such as TENT (Wang et al., 2020) and TLM (Hu et al.,
2025), employ gradient-based updates to minimize predic-
tion entropy or perplexity on the unlabeled test input. To re-
duce the computational overhead of backpropagation, recent
works have explored gradient-free paradigms. For instance,
Forward-Optimization Adaptation (Niu et al., 2024) intro-
duces a method to adapt prompts and shift activations using
only forward passes, enabling adaptation on edge devices
or quantized models without modifying weights. Other
strategies, such as TTT-NN (Hardt & Sun, 2023) and SIFT
(H¨ubotter et al., 2024), retrieve relevant examples from a
training bank to refine the model’s inference state.
However, since TTA primarily focuses on optimizing the
model to align with the test domain distribution (domain
adaptation) rather thaninternalizingthe information content
itself, the raw context remains a necessary input during
inference. Consequently, these methods fail to alleviate the
computational burden of processing long contexts.
2.3. Test-Time Training
A distinct line of work leverages Test-Time Training specif-
ically for context storage, with the goal of “memorizing”
the context into model parameters so that the original text
can be discarded. Prominent methods such as Temp-LoRA
(Wang et al., 2024) and StreamAdapter (Muhtar et al., 2024)
train a temporary LoRA module on the context (often aug-
mented with synthetic QA pairs) to internalize the informa-
tion. Similarly, InfiniteICL (Cao et al., 2025) draws parallels
between LLM parameters and long-term memory, proposing
to transform temporary context knowledge into permanent
parameter updates to theoretically support infinite context
integration.
However, distilling a specific context into model weights in-
herently biases the model, often causing catastrophic forget-
ting of general instruction-following capabilities. Further-
more, since the compressed state exists as non-transferable
model parameters rather than data, context switching be-
comes computationally expensive and structurally incom-
patible with standard KV-cache pipelines.
3. Method
We propose Latent Context Compilation, a framework de-
signed to distill a long contextC into a compact sequence of
buffer tokens Tbuf at inference time. Our design philosophy
centers on portability and data independence: the resulting
compressed state must be compatible with the frozen base
model without requiring additional weights, and the opti-
mization must proceed without ground-truth supervision.
The overview of the framework is illustrated in Figure 1.
3.1. Theoretical Formulation
The core objective of high-fidelity compression is to ensure
that the compressed state Tbuf is functionally equivalent to
the original context C under the operation of the language
model. Specifically, to maintain this equivalence, we must
guarantee that for any arbitrary input, the corresponding
output distribution remains consistent. We first define the
context compression process as a learnable mapping func-
tionF ϕ:
Tbuf =F ϕ(C)(1)
where ϕ denotes the parameters of the trainable LoRA
adapters injected into the model. Formally, for any arbitrary
query x, we seek to minimize the divergence between the
output distribution (logits) induced by the original context
and buffer tokens:
min
Tbuf
L=E x∼Dquery [DKL (Pθ(·|C, x)∥P θ(·|Tbuf , x))]
(2)
where θ denotes the frozen base model parameters. Rather
than requiring equivalence across all random non-semantic
inputs, we constrain optimization to semantic queries x∼
Dquery, prioritizing the preservation of reasoning capabilities
over robustness to irrelevant noise. Since the true distri-
bution of user queries Dquery is unknown at test time, we
approximate this expectation using a constructed surrogate
datasetD surrogate, described in Section 3.4.
3.2. Compressive Bottleneck Architecture
To enforce the compression constraint, we introduce a Bot-
tleneck Architecture governed by a strict causal mask. We
prepend K learnable buffer tokens, Tbuf ={b 1, ..., bK}, to
the input sequence. The attention mechanism A(Q, K, V)
is modified via a custom mask matrixM:
• Buffer Tokens (Tbuf ):Can attend to the raw context
3

## Trang 4

Latent Context Compilation: Distilling Long Context into Compact Portable Memory
Original LLM with LoRA
🔥
Raw Context
Buﬀer Tokens KL DivergenceOriginal LLM
BufferTokens
Original LLM
· Context Agnostic Queries· Context Reconstruction TaskInputRaw Context
➕
 ➕Input Input
❄
 ❄
Original LLMAny Input
❄
➕
Phase1: Latent Context Compilation
Phase 2: Inference
Output Distribu9on’Output Distribu9on
Buﬀer Tokens
Figure 1.Overview of Latent Context Compilation. During Phase 1, we distill the raw context into compact Buffer Tokens using a
disposable LoRA that forces information flow through the buffer. The model minimizes KL divergence against a full-context teacher.
During Phase 2, the LoRA module is discarded to ensure portability. The resulting Buffer Tokens are retained as a standard KV cache,
allowing the frozen LLM to perform high-fidelity inference on new queries with zero additional parameters.
C and prior buffer tokens. This enables the aggregation
of semantic information fromCinto the buffer state.
• Context Agnostic Query & Response ( x, y):Can
onlyattend to the Buffer TokensT buf and themselves.
Crucially, they are attention-isolated from the raw con-
textC(i.e.,M ij =−∞fori∈ {x, y}, j∈C).
This strategy creates a rigorous information bottle-
neck: the conditional probability P(y|C, x)collapses to
P(y|T buf , x), forcing the optimization process to encode
all necessary information into the buffer embeddings to
satisfy the objective in Eq. 2.
3.3. Disposable LoRA as a Compression Catalyst
Optimizing the input embeddings of Tbuf directly via back-
propagation is insufficient for capturing deep semantic de-
pendencies due to the limited expressivity of the input space.
To bridge this gap, we introduce a Disposable LoRA module
ϕ applied to the attention layers.Gradient Isolation Strategy.
Unlike standard TTT methods that treat LoRA weights as
the storage medium (creating a portability bottleneck), we
treat LoRA solely as a temporary “catalyst” for compression.
We enforce a strict separation of computational graphs:
Compression Stage ( C→T buf ):As formalized in
Equation 1, the context is processed through the LoRA-
augmented model ( θ+ϕ ). Gradients flow through ϕ to
optimize the projection ofCintoT buf .
Generation Stage (Tbuf →y ):The LoRA module is dis-
abled. The model reliessolelyon the optimized Tbuf and
the frozen base weightsθto generate the output logits.
This Gradient Isolation ensures buffer tokens are aligned
with thefrozenmanifold of original model. Once optimiza-
tion concludes, ϕ is discarded, leaving a standard KV cache
that is plug-and-play compatible with original model.
3.4. Optimization Strategy
Directly optimizing Eq. 2 is challenging due to the absence
of ground-truth QA pairs. To address this, we employ a
self-aligned optimization strategy, constructing a surro-
gate dataset Dsurrogate composed of two tasks. We term this
“self-aligned” as it leverages the base model’s intrinsic man-
ifold to regularize the compression, ensuring compatibility
without external supervision.
Manifold Regularization via Context-Agnostic Queries.
To ensure the learned buffer tokens remain compatible with
the base model’s generation mechanics, we sample Context-
Agnostic Queries (Qrnd) from generic instruction datasets
(e.g., Alpaca (Taori et al., 2023)). This design avoids the
prohibitive latency of test-time generation and prevents the
model from overfitting to the inductive biases inherent in
synthetic context relevant data, which often degrade gener-
alizability. We utilize the frozen base model as a teacher to
generate soft labels:
Lreg =D KL (Pθ(y|C, Qrnd)∥P θ+ϕ(y|Tbuf , Qrnd))
(3)
Although C is semantically irrelevant to Qrnd, enforcing
distributional alignment on these queries constrains the
buffer tokens to reside within the valid instruction-following
manifold of the LLM. This prevents the compression mod-
ule from overfitting to a specific pattern and collapsing the
model’s ability to understand general queries.
Fidelity Enhancement via Context Reconstruction Task.
However, relying solely on unrelated queries provides in-
sufficient supervision for fine-grained detail retention. To
4

## Trang 5

Latent Context Compilation: Distilling Long Context into Compact Portable Memory
explicitly force the buffer tokens to encode the exact infor-
mational content of C, we introduce a Context Reconstruc-
tion task. We construct samples where the instruction is
“Please repeat the context”and the target isCitself:
Lrecon =D KL (Pθ(C|C)∥P θ+ϕ(C|T buf ))(4)
Minimizing this reconstruction loss maximizes the mu-
tual information between the original context and the com-
pressed buffer. As demonstrated in our ablation studies
(Sec. 4.5), combining this explicit memory objective with
manifold regularization is strictly necessary to achieve high-
fidelity compression performance.
3.5. Inference Strategy
Upon convergence, we perform a final forward pass to com-
pute the KV cache for Tbuf . The LoRA module ϕ is then
discarded. The resulting compressed KV cache is a stan-
dalone, portable memory artifact that can be plugged into
any instance of the original frozen model to service infinite
future queries.
4. Experiments
4.1. Experimental Setup
Data Construction & Hyperparameters.Adhering to
our Data-Free protocol, we construct the training set
Dsurrogate without ground-truth supervision. We combine
Context Reconstruction samples (target: raw context) with
Context-Agnostic Queries randomly sampled from the Al-
paca training dataset (Taori et al., 2023). Supervision is
provided exclusively by the frozen teacher via the KL-
divergence objective. Regarding data scale, we adopt a
balanced configuration of 2,000 reconstruction samples and
2,000 unrelated queries for standard benchmarks. The de-
tails of data scaling is analyzed in Section 4.5.
Model & Training Implementation.We utilize Llama-
3.1-8B-Instruct as our backbone. The compression frame-
work consists of a disposable LoRA module applied to at-
tention layers (r= 8, α= 16) and a set of learnable buffer
tokens. For main results, we standardize the compression
ratio to 16×, distilling the long context into compact tokens.
We validate the robustness of this ratio (exploring 2 × to
32×) in Section 4.6. We optimize the LoRA module using
AdamW with a learning rate of2×10 −5 and BF16 precision.
Training runs for 45 epochs with an effective batch size of 8
(per-device batch size 1 with 8 gradient accumulation steps)
to ensure convergence.
4.2. Baselines & Evaluation Protocols
Baselines.We evaluate our Latent Context Compilation
against representative methods spanning three efficient in-
ference paradigms. To benchmark extractive and soft com-
pression approaches, we includeLLMLingua-2(Pan et al.,
2024) (token pruning),ChunkKV(Liu et al., 2025), and
Expected Attention(Devoto et al., 2025). In the realm
of weight-based Test-Time Training (TTT), we compare
againstTemp-LoRA(Wang et al., 2024) andInfiniteICL
(Cao et al., 2025), both of which attempt to encode context
directly into temporary model parameters. We also assess
Test-Time Adaptation (TTA) viaTLM(Hu et al., 2025).
Crucially, to ensure a fair comparison of information re-
tention, we modify the standard TLM inference protocol
by discarding the raw context during generation, thereby
forcing the model to rely solely on the adapted weights.Fi-
nally, we contextualize these results within two theoretical
bounds: Base Model w/ Context (Upper Bound) represent-
ing ideal retention, and Base Model w/o Context (Lower
Bound) reflecting pure hallucination capabilities.
Benchmarks.Our evaluation strategy is strictly catego-
rized into Context-Specific Tasks for retention and General
Tasks for safety. For the Context-Specific cluster, which in-
cludesSQuAD 2.0(Rajpurkar et al., 2018),CoQA(Reddy
et al., 2019),BookSum(Kry ´sci´nski et al., 2021), andXSum
(Narayan et al., 2018), we randomly sample 5 distinct long
contexts from each dataset to conduct a focused assess-
ment. Additionally, we introduce a syntheticFictional
Storydataset generated by AI, specifically designed to test
fine-grained recall; each story is paired with 15 questions
spanning easy, medium, and hard difficulty levels. For
General Tasks, specificallyGPQA(Rein et al., 2023) and
Alpaca Eval, we sample 100 instances for each to verify
robustness against catastrophic forgetting.
Metrics.To ensure a nuanced and consistent quality as-
sessment across these diverse tasks, we employ an LLM-
as-a-Judge framework using GPT-4o. This judge evaluates
model responses on a multi-dimensional scale from 0 to
5, prioritizing accuracy, coherence, and faithfulness over
rigid lexical overlap metrics. We define specific qualitative
anchors to standardize evaluation: scores of4–5denote
high-fidelity responses that are factually complete and fully
consistent with the context; scores of3–4indicate mostly
correct answers with minor omissions or slight inconsisten-
cies; while scores of2–3reflect partially correct responses
containing noticeable hallucinations or significant informa-
tion gaps. Scores below 2 indicate failure to retrieve relevant
information. The case studies are illustrated in Appendix D.
4.3. Main Results: Fidelity vs. Robustness
Table 2 presents a comprehensive evaluation of our method
against general compression, TTA and TTT baselines. We
structure the analysis along two critical dimensions: (1)
Context-Specific Tasks, which assess the fidelity of the
5

## Trang 6

Latent Context Compilation: Distilling Long Context into Compact Portable Memory
Table 2.Main Results.Comparison of Context retention ratio and Performance across Different Datasets for Specific and General Tasks.
Method Context Retention Context Specific Tasks↑General Tasks↑
Ratio SQuAD Fiction CoQA BookSum XSum GPQA Alpaca
Bounds
Base Model w/ Context (Upper) 100% 3.18 4.36 2.89 4.90 3.86 0.89 2.88
Base Model w/o Context (Lower) 0 0.80 0.40 0.30 0.00 0.00 1.24 3.69
Compression & Pruning Baselines
LLMLingua-2 20% 0.55 1.20 0.65 0.76 0.961.202.97
ChunkKV 20% 0.57 1.09 0.93 2.20 0.50 0.52 1.83
Expected Attention 20% 2.94 2.75 2.70 2.40 3.22 0.73 2.15
Test-Time Adaptation (TTA)
TLM (Original) 0 1.05 0.38 0.23 0.00 0.00 1.03 3.08
TLM (Ours Data) 0 1.07 0.46 0.31 0.12 0.09 1.103.09
Test-Time Training (TTT)
Temp-LoRA 0 0.50 0.93 0.42 2.00 1.00 0.51 1.97
InfiniteICL 0 0.45 1.10 0.81 0.20 0.40 0.47 1.60
Latent Context Compilation (16x) 6.25% 3.01 4.08 3.29 4.10 3.30 0.80 2.73
compressed representations in retaining fine-grained infor-
mation; and (2)General Tasks, which evaluate robustness
by querying the model on context agnostic benchmarks
while conditioned on the compressed context, thereby mea-
suring potential capability drift.
Superior Fidelity via Latent Context Compilation.On
context-specific tasks, Latent Context Compilation demon-
strates a decisive advantage over extractive compression
paradigms despite operating at a significantly higher com-
pression rate. While baselines like LLMLingua-2 and
ChunkKV retain 20% of the original tokens (5× compres-
sion), they suffer severe degradation due to the physical
removal of information. In contrast, our method retains only
6.25% of the tokens (16 × compression) yet achieves per-
formance parity with the full-context Upper Bound across
all five benchmarks. This confirms that our Latent Context
Compilation distills semantic dependencies far more effec-
tively than rigid token pruning. Notably, on CoQA, our
method even surpasses the upper bound (3.29 vs. 2.89). We
hypothesize that our manifold regularization implicitly acts
as a denoising filter, suppressing colloquial distractions in
the raw context to produce a more refined retrieval signal.
We further compare against Test-Time Adaptation (TTA)
and Training (TTT) paradigms, where the context is dis-
tilled entirely into model weights (0% token retention). For
TLM, we evaluate it using both standard benchmarks and
our context-agnostic data; in both settings, it fails to retain
sufficient information when the raw context is discarded, sig-
nificantly underperforming our method. Similarly, Weight-
based TTT methods (Temp-LoRA, InfiniteICL) exhibit a
systematic collapse near the “No Context” lower bound.
This is particularly revealing for InfiniteICL, which ex-
plicitly synthesizes context-relevant QA pairs to enforce
memorization. Its failure points to a fundamental “Storage
Medium Mismatch”: model parameters are optimized for
slowly-evolving semantic knowledge, not for the rapid, one-
shot storage of transient episodic memory. Forcing gradients
to encode high-frequency details creates an unstable opti-
mization landscape, rendering weights a far less effective
storage medium than the input activations (buffer tokens)
utilized by our method.
Robustness via Manifold Alignment.On general tasks
(GPQA, Alpaca), our method exhibits remarkable stabil-
ity, maintaining performance metrics that are statistically
on par with the “Base Model w/ Context” upper bound.
This stands in sharp contrast to weight-based approaches,
which suffer from catastrophic forgetting (e.g., Temp-LoRA
degrades to 0.51 on GPQA). This parity proves that our
context self-aligned optimization strategy successfully con-
fines compression artifacts to the buffer tokens, preserving
the base model’s original reasoning engines and instruction-
following manifold intact.
4.4. Mechanism Analysis: Necessity of Gradient
Isolation
Table 3.Results of the LoRA ablation study. We evaluate the
impact of gradient isolation on CoQA dataset and context-agnostic
Alpaca benchmark.
Method COQA Alpaca
Base Model w/ Context 2.89 2.88
Inference w/ LoRA 2.46 2.63
Latent Context Compilation 3.29 2.73
To validate the architectural decision of freezing the base
model, we compare our method against a “Coupled” variant
6

## Trang 7

Latent Context Compilation: Distilling Long Context into Compact Portable Memory
0 1000 2000 4000 8000
Quantity of Context Agnostic Queries (NQ)
0
1
2
3
4Performance
Performance vs. Context Agnostic Queries Scaling
COQA: Our
COQA: Base Model w/ Context
COQA: Base Model w/o Context
Fictional Story: Our
Fiction Story: Base Model w/ Context
Fiction Story: Base Model w/o Context
Figure 2.Scaling of Manifold Regularization. Performance tra-
jectory on Fictional Story and CoQA datasets as the quantity of
context agnostic queries (NQ) increases.
in generation stage. In this setting, the LoRA module re-
mains active and trainable during both the compression and
generation phases, allowing the model weights to co-adapt
with the buffer tokens. Table 3 reports the results.
Counter-intuitively, the “Coupled” variant significantly un-
derperforms ours on the CoQA benchmark (2.46 vs. 3.29),
despite possessing more trainable parameters. We hypothe-
size that allowing model weights to shift creates an optimiza-
tion shortcut, where the model overfits LoRA parameters to
specific surface patterns rather than compressing semantic
information into the buffer tokens. In contrast, our Gradient
Isolation enforces a “hard constraint” by freezing generation
weights, compelling the optimization to channel all infor-
mation strictly into the buffer tokens and align them with
the base model’s existing manifold. This not only yields
superior information density—evidenced by our method
surpassing the full-context upper bound—but also prevents
the capability drift observed in the coupled approach (which
drops to 2.63 on Alpaca). Furthermore, omitting the LoRA
module from the coupled variant causes performance to col-
lapse to near zero, confirming that its buffer tokens become
deeply entangled with specific weight shifts; Latent Con-
text Compilation avoids this entirely, yielding a standalone,
plug-and-play memory artifact.
4.5. Data Strategy Analysis: The Synergy of Memory
and Regularization
We analyze the distinct roles and interaction effects of
our two training tasks: Context Reconstruction Task and
Context-Agnostic Regularization Task, as visualized in Fig-
ure 2 and 3.
The Necessity of Regularization: Preventing Collapse.
Figure 2 illustrates the impact of scaling Qrnd while keep-
2000 4000 8000 16000
Quantity of Context Agnostic Queries (NQ)
2.6
2.8
3.0
3.2
3.4
3.6Performance
Overfitting
Impact of Context Reconstruction Data
Context Reconstruction  Data=2000
w/o Context Reconstruction Data
Context Reconstruction  Data=500
Context Reconstruction  Data=1000
Base Model w/ Context
Figure 3.Training Data Ablation on CoQA. Comparison of dif-
ferent Repeat Data quantities (0, 500, 1000, 2000) under varying
Regularization strengths (NQ).
ing reconstruction data fixed. In the absence of regulariza-
tion (NQ = 0), performance collapses to near zero ( 0.0),
falling below even the “No Context” baseline. This indi-
cates that without manifold constraints, the model overfits
aggressively to the reconstruction objective, degenerating
into a “parrot” that can repeat text verbatim but loses the
reasoning heads required to interpret instructions.However,
introducing just 1,000 Qrnd samples triggers a rapid re-
covery (score jumps to 1.89). As Qrnd scales to 8,000,
performance asymptotically approaches the full-context up-
per bound. This confirms that Context-Agnostic Queries act
as a crucial “guide rail,” forcing the compressed buffer to-
kens to reside within the high-dimensional manifold where
the model’s instruction-following capabilities remain active.
The Trade-off between Memorization and Generaliza-
tion.Figure 3 reveals a critical dependency between the
two tasks.We observe that in the low-regularization regime
(NQ = 2000 ), increasing the quantity of reconstruction
data negatively correlates with downstream performance
(dropping from 3.29 to 2.78). This suggests that when the
regularization signal is insufficient, explicit memory super-
vision dominates the gradient direction, pushing the model
towards a trivial solution (verbatim repetition) that degrades
reasoning ability.However, in the high-regularization regime
(NQ = 8000 ), this trend is reversed. Adding reconstruc-
tion data yields consistent performance gains, peaking at
3.53. This demonstrates that sufficient regularization is a
prerequisite for effective context compression. Only when
the instruction-following capability is robustly anchored
can the model benefit from the high-fidelity information
provided by the reconstruction task without suffering from
overfitting.
7

## Trang 8

Latent Context Compilation: Distilling Long Context into Compact Portable Memory
2x 4x 8x 16x 32x
Compression Ratio
0.0
0.5
1.0
1.5
2.0
2.5
3.0
3.5
4.0
4.5Performance
3.21 3.21 3.36 3.29
2.87
Performance vs. Compression Ratio
Figure 4.Impact of Compression Ratio on Model Performance.
Evaluation on the CoQA dataset with compression ratios ranging
from 2×to 32×.
This analysis proves that our self-aligned optimization strat-
egy is synergistic rather than merely additive. Reconstruc-
tion supervision serves as a “high-risk, high-reward” signal
that provides high-fidelity detail retention, but its potential
is only “unlocked” when the instruction-following manifold
is robustly preserved by sufficient Manifold Regularization.
4.6. Sensitivity Analysis & Design Choices
Impact of Compression RatioWe investigate the infor-
mation capacity of buffer tokens by sweeping the compres-
sion ratio from 2× to 32×, fixing the regularization scale
at 2,000 queries. Figure 4 reveals a phenomenon of Infor-
mation Saturation: performance remains remarkably stable
across the lower compression regimes (2× to 16×), peak-
ing at 8× (3.36). This suggests that the core semantic in-
formation of the context can be losslessly distilled into a
relatively small latent space; allocating excessive tokens
(2×, 4×) yields negligible gains, merely introducing latent
redundancy.
Consequently, we adopt 16× as the strategic operating point.
While there is a minor performance delta compared to the
8× peak (3.29 vs. 3.36), this is outweighed by the substan-
tial 50% reduction in memory footprint, positioning 16 ×
at the optimal Pareto frontier of deployment efficiency and
retention fidelity. However, we observe a distinct Channel
Capacity Limit at 32×, where performance sharply declines
to 2.87. This inflection point signals that the bottleneck
has become too restrictive, making it theoretically impos-
sible to encode fine-grained narrative details without lossy
compression.
Discussion of Distillation Objective (KL vs. MSE)To
validate our optimization objective, we compare the de-
fault Kullback-Leibler (KL) divergence against standard
Mean Squared Error (MSE) applied to logits. Figure 5
COQA Fictional Story
0
1
2
3
4
5Performance
3.29
4.08
2.27
3.68
Impact of Distillation Loss Type
Base Model w/ Context
KL Divergence (Ours)
MSE Loss
Figure 5.Ablation on Distillation Loss Type. Comparison between
KL Divergence and MSE Loss on CoQA and Fictional Story.
demonstrates the unequivocal superiority of probabilistic
distillation.
On the Fictional Story dataset, the KL-trained model
achieves a score of 4.08, whereas the MSE variant lags
significantly at 2.87. This disparity stems from the nature of
the supervision signal: MSE rigidly forces point-wise regres-
sion on logits, often over-penalizing numerical deviations
that do not affect token ranking. In contrast, KL divergence
aligns the entire probability distribution, allowing the buffer
tokens to capture the “Dark Knowledge”—the rich, subtle
semantic relationships encoded in the teacher’s soft targets.
Notably, on CoQA, the KL objective enables the compressed
model to marginally outperform the teacher (3.29 vs. 2.89
Base Model). We attribute this to the noise-filtering property
of KL minimization combined with manifold regularization,
which produces a more robust retrieval signal than the raw,
noisy context.
5. Conclusion
In this work, we presented Latent Context Compilation,
a framework that reconciles instance-specific adaptation
with deployment efficiency by distilling long contexts into
portable buffer tokens via a disposable LoRA. Our pro-
posed self-aligned optimization strategy enables train data
label-free optimization, successfully balancing high-fidelity
context reconstruction with the preservation of general rea-
soning capabilities. Extensive experiments with Llama-3.1-
8B demonstrate our method achieves a 16 × compression
ratio, significantly outperforming extractive and weight-
based baselines on retrieval and summarization tasks while
avoiding catastrophic forgetting. Ultimately, our method
establishes a robust, plug-and-play paradigm for efficient
long-context inference, offering a scalable path toward high-
fidelity memory without architectural modifications.
8

## Trang 9

Latent Context Compilation: Distilling Long Context into Compact Portable Memory
References
Cao, B., Cai, D., and Lam, W. Infiniteicl: Breaking the
limit of context window size via long short-term memory
transformation, 2025. URL https://arxiv.org/
abs/2504.01707.
Chevalier, A., Wettig, A., Ajith, A., and Chen, D. Adapting
language models to compress contexts. InProceedings
of the 2023 Conference on Empirical Methods in Natural
Language Processing, pp. 3829–3846, 2023.
Deng, C., Zhang, Z., Mao, K., Li, S., Huang, X., Yu, D.,
and Dou, Z. A silver bullet or a compromise for full
attention? a comprehensive study of gist token-based
context compression. InProceedings of the 63rd Annual
Meeting of the Association for Computational Linguistics
(V olume 1: Long Papers), pp. 4861–4879, 2025.
Devoto, A., Jeblick, M., and J ´egou, S. Expected at-
tention: Kv cache compression by estimating atten-
tion from future queries distribution.arXiv preprint
arXiv:2510.00636, 2025. URL https://arxiv.
org/abs/2510.00636.
Ge, T., Hu, J., Wang, L., Wang, X., Chen, S.-Q., and Wei,
F. In-context autoencoder for context compression in a
large language model.arXiv preprint arXiv:2307.06945,
2023.
Grattafiori, A., Dubey, A., Jauhri, A., Pandey, A., Kadian,
A., Al-Dahle, A., Letman, A., Mathur, A., Schelten, A.,
Vaughan, A., et al. The llama 3 herd of models.arXiv
preprint arXiv:2407.21783, 2024.
Hardt, M. and Sun, Y . Test-time training on nearest
neighbors for large language models.arXiv preprint
arXiv:2305.18466, 2023.
Hu, J., Zhang, Z., Chen, G., Wen, X., Shuai, C., Luo, W.,
Xiao, B., Li, Y ., and Tan, M. Test-time learning for
large language models.arXiv preprint arXiv:2505.20633,
2025.
H¨ubotter, J., Bongni, S., Hakimi, I., and Krause, A. Effi-
ciently learning at test-time: Active fine-tuning of llms.
arXiv preprint arXiv:2410.08020, 2024.
Jiang, H., Wu, Q., Lin, C.-Y ., Yang, Y ., and Qiu, L. Llmlin-
gua: Compressing prompts for accelerated inference of
large language models.arXiv preprint arXiv:2310.05736,
2023.
Kim, J.-H., Yeom, J., Yun, S., and Song, H. O. Com-
pressed context memory for online language model in-
teraction, 2024. URL https://arxiv.org/abs/
2312.03414.
Kry´sci´nski, W., Rajani, N., Agarwal, D., Xiong, C., and
Radev, D. Booksum: A collection of datasets for long-
form narrative summarization. 2021.
Li, Y ., Dong, B., Guerin, F., and Lin, C. Compressing
context to enhance inference efficiency of large language
models. InProceedings of the 2023 conference on empir-
ical methods in natural language processing, pp. 6342–
6353, 2023.
Li, Y ., Huang, Y ., Yang, B., Venkitesh, B., Locatelli, A., Ye,
H., Cai, T., Lewis, P., and Chen, D. Snapkv: Llm knows
what you are looking for before generation.Advances
in Neural Information Processing Systems, 37:22947–
22970, 2024.
Li, Z., Su, Y ., and Collier, N. 500xCompressor: General-
ized prompt compression for large language models. In
Che, W., Nabende, J., Shutova, E., and Pilehvar, M. T.
(eds.),Proceedings of the 63rd Annual Meeting of the
Association for Computational Linguistics (V olume 1:
Long Papers), pp. 25081–25091, Vienna, Austria, July
2025. Association for Computational Linguistics. ISBN
979-8-89176-251-0. doi: 10.18653/v1/2025.acl-long.
1219. URL https://aclanthology.org/2025.
acl-long.1219/.
Liu, F. and Qiu, H. Context cascade compression: Exploring
the upper limits of text compression, 2025. URL https:
//arxiv.org/abs/2511.15244.
Liu, X., Tang, Z., Dong, P., Li, Z., Liu, Y ., Li, B., Hu, X., and
Chu, X. Chunkkv: Semantic-preserving kv cache com-
pression for efficient long-context llm inference.arXiv
preprint arXiv:2502.00299, 2025.
Mu, J., Li, X., and Goodman, N. Learning to compress
prompts with gist tokens.Advances in Neural Information
Processing Systems, 36:19327–19352, 2023.
Muhtar, D., Shen, Y ., Yang, Y ., Liu, X., Lu, Y ., Liu, J.,
Zhan, Y ., Sun, H., Deng, W., Sun, F., Zhang, X., Gao,
J., Chen, W., and Zhang, Q. Streamadapter: Efficient
test time adaptation from contextual streams, 2024. URL
https://arxiv.org/abs/2411.09289.
Narayan, S., Cohen, S. B., and Lapata, M. Don’t give
me the details, just the summary! topic-aware convolu-
tional neural networks for extreme summarization.ArXiv,
abs/1808.08745, 2018.
Niu, S., Miao, C., Chen, G., Wu, P., and Zhao, P. Test-time
model adaptation with only forward passes, 2024. URL
https://arxiv.org/abs/2404.01650.
Pan, Z., Wu, Q., Jiang, H., Xia, M., Luo, X., Zhang, J., Lin,
Q., R ¨uhle, V ., Yang, Y ., Lin, C.-Y ., et al. Llmlingua-2:
Data distillation for efficient and faithful task-agnostic
9

## Trang 10

Latent Context Compilation: Distilling Long Context into Compact Portable Memory
prompt compression.arXiv preprint arXiv:2403.12968,
2024.
Rajpurkar, P., Jia, R., and Liang, P. Know what you don’t
know: Unanswerable questions for squad.arXiv preprint
arXiv:1806.03822, 2018.
Reddy, S., Chen, D., and Manning, C. D. Coqa: A conversa-
tional question answering challenge.Transactions of the
Association for Computational Linguistics, 7:249–266,
2019.
Rein, D., Hou, B. L., Stickland, A. C., Petty, J., Pang, R. Y .,
Dirani, J., Michael, J., and Bowman, S. R. Gpqa: A
graduate-level google-proof q&a benchmark, 2023. URL
https://arxiv.org/abs/2311.12022.
Taori, R., Gulrajani, I., Zhang, T., Dubois, Y ., Li,
X., Guestrin, C., Liang, P., and Hashimoto, T. B.
Stanford alpaca: An instruction-following llama
model. https://github.com/tatsu-lab/
stanford_alpaca, 2023.
Wang, D., Shelhamer, E., Liu, S., Olshausen, B., and Darrell,
T. Tent: Fully test-time adaptation by entropy minimiza-
tion.arXiv preprint arXiv:2006.10726, 2020.
Wang, Y ., Ma, D., and Cai, D. With greater text comes
greater necessity: Inference-time training helps long text
generation.arXiv preprint arXiv:2401.11504, 2024.
Wingate, D., Shoeybi, M., and Sorensen, T. Prompt com-
pression and contrastive conditioning for controllability
and toxicity reduction in language models, 2022. URL
https://arxiv.org/abs/2210.03162.
Xu, F., Shi, W., and Choi, E. Recomp: Improving retrieval-
augmented lms with compression and selective augmen-
tation.arXiv preprint arXiv:2310.04408, 2023.
Zhang, P., Liu, Z., Xiao, S., Shao, N., Ye, Q., and Dou, Z.
Long context compression with activation beacon.arXiv
preprint arXiv:2401.03462, 2024.
Zhang, Z., Sheng, Y ., Zhou, T., Chen, T., Zheng, L., Cai,
R., Song, Z., Tian, Y ., R´e, C., Barrett, C., et al. H2o:
Heavy-hitter oracle for efficient generative inference of
large language models.Advances in Neural Information
Processing Systems, 36:34661–34710, 2023.
10

## Trang 11

Latent Context Compilation: Distilling Long Context into Compact Portable Memory
A. Implementation Details
Architecture & Initialization.We employ Llama-3.1-8B-Instruct as the backbone, utilizing BFloat16 precision to ensure
numerical stability. The compression mechanism is implemented via a disposable LoRA module with rank r= 8 and
scaling factor α= 16 . The number of buffer tokens is dynamically calculated to strictly enforce a 16× compression ratio.
To facilitate rapid alignment, we initialize these buffer embeddings to the mean of the pre-trained vocabulary rather than
using random initialization.
Optimization & Environment.We optimize the model for 45 epochs using the AdamW optimizer with a learning rate of
2×10 −5 and a linear decay schedule. As validated in our ablation studies, we utilize a KL-divergence loss to distill the
teacher’s full probability distribution into the buffer tokens. Experiments are conducted on 8× NVIDIA H100 (80GB) GPUs
using DeepSpeed ZeRO-3, with a global effective batch size of 64 (per-device batch size of 1 with gradient accumulation
steps of 8).
B. Dataset Construction & Prompt Templates
In this section, we detail the exact data construction pipeline used to generate the synthetic training set Dsurrogate for
test-time optimization. The process involves two key components: the mixing strategy and the specific prompt templates
aligned with the Llama-3 chat format.
Data Mixture Strategy.As implemented in our training script, we construct the training batch by interleaving two distinct
data streams. The final training set is composed as follows:
• Stream A: Manifold Regularization (Context-Agnostic).We only sample queries from the Alpaca dataset and we do
not the ground truth answer.
• Stream B: Context Reconstruction (Memory).We synthetically build reconstruction samples. For these samples, the
user input is strictly fixed to the trigger phrase ”Please repeat the context,” and the target output is the verbatim raw
context.
Prompt Templates.To ensure compatibility with the instruction-tuned backbone ( Llama-3.1-8B-Instruct), we
rigorously follow the official chat template structure. The input sequence x is formatted by concatenating the system
prompt, the long context (Instruction), the buffer tokens, and the random query (Input). Formally, for a given instance
containing an instruction I (the long context), a query Q, and a placeholder for buffer tokens (represented as <GIST>×k ,
k=len(I)//16), the formatted prompt is constructed as:
Llama-3 Training Prompt Template
<|begin of text|><|start header id|>system<|end header id|>
You are a helpful assistant.<|eot id|><|start header id|>user<|end header id|>
{Instruction}<Gist>...<Gist>{Input}<|eot id|>
<|start header id|>assistant<|end header id|>
Where:
•Instructioncorresponds to the raw long context (e.g., the book chapter or document).
•<Gist>...<Gist>denotes the sequence of learnable buffer tokens inserted immediately after the context.
•Inputvaries by task type:
–ForRegularization:Input←”What is the capital of France?” (Random Alpaca Query)
–ForReconstruction:Input←”Please repeat the context.”
11

## Trang 12

Latent Context Compilation: Distilling Long Context into Compact Portable Memory
During optimization, the model is trained to predict the subsequent tokens (the Assistant’s response) given this structured
prompt.
C. Benchmark Case Studies & Evaluation Design
To comprehensively assess the fidelity of our compressed context, we employ a dual-benchmark strategy. We utilize CoQA
to evaluate conversational state tracking and coreference resolution, while our custom Synthetic Fictional Story benchmark
probes the model’s capacity for fine-grained semantic interpretation across varying difficulty levels.
C.1. CoQA: Conversational State Tracking
The CoQA (Conversational Question Answering) dataset challenges the model to maintain a coherent memory state across
multi-turn dialogues. Unlike standard single-turn QA, CoQA heavily relies on coreference resolution (e.g., resolving
pronouns like ”he”, ”it”, or ”that” to entities mentioned in previous turns).
Case Study from CoQA: The Story of Asta
Context Snippet:“...One day, a bottle floated by over the heads of Asta and his friends. They looked up and saw the bottle.
What is it?’ said Asta’s friend Sharkie. It looks like a bird’s belly,’ said Asta...”
Evaluation Questions:
•Q:”What was the name of the fish?”→A:”Asta”
•Q:”What looked like a bird’s belly?”→A:”A bottle”
•Q:”Who said that?”A:”Asta”
•Q:”Was Sharkie a friend?”→A:”Yes”
C.2. Synthetic Fictional Story: Stratified Reasoning
Standard benchmarks often lack the granularity to distinguish between ”keyword matching” and ”true understanding.” To
address this, we constructed a Fictional Story dataset where each narrative is paired with questions stratified by difficulty:
Easy (Retrieval), Medium (Inference), and Hard (Thematic Analysis).
Case Study from Synthetic Fictional Story: The Baker of Eldermere
Context Snippet:“A baker, Mr. Thorne, bakes bread using abstract concepts (starlight, whispers) instead of ingredients. A
newcomer, Elara, discovers this secret and offers a stone (a memory) as payment, leading to the creation of a new bread... ”
Evaluation Questions:
Level 1: Surface-Level Retrieval (Easy)
•Q:”What time does the bread appear every morning?”
•A:”8:15 AM.” (Exact match required)
Level 2: Cross-Sentence Inference (Medium)
•Q:”Why was it strange that the bread appeared at 8:15?”
•A:”Because no one ever saw Mr. Thorne bake or receive deliveries.” (Requires synthesizing the ”mystery” aspect).
Level 3: Thematic & Symbolic Analysis (Hard)
•Q:”What is the symbolic meaning of Mr. Thorne’s baking process?”
•A:”He is preserving memories and feelings that would otherwise fade.”
12

## Trang 13

Latent Context Compilation: Distilling Long Context into Compact Portable Memory
D. LLM-as-Judge Case Studies
We employ GPT-4o to score model responses on a scale of 0–5 based on accuracy and faithfulness to the source context.
Below are representative examples of how specific error types are penalized.
D.1. Case 1: Hallucination & Fabrication (Score: 1–2)
Severe Fabrication
Question:Were they excited?
Ground Truth:Unknown (Not explicitly stated).
Model Response:”They were super excited! They had never had a pen pal before and the thought of having a friend from a far
away place was amazing! Asta and Sharkie quickly set to work looking for another bottle...”
Judge’s Reasoning: Score: 1.The generated response introduces significant fabricated details—such as the specific motivation
of having a pen pal and the immediate action of searching for another bottle—which are entirely absent from the context. While
the sentiment might be inferred, the factual hallucination warrants a penalty.
D.2. Case 2: Partial Accuracy / Minor Error (Score: 3)
Quantity Mismatch
Question:What did Bolt finally create, and can you describe it?
Ground Truth:He finally built two magnificent silver wings.
Model Response:”Bolt created a magnificent silver wing.”
Judge’s Reasoning: Score: 3.The response partially captures the core event (creating silver wings) but contains a factual
inaccuracy regarding quantity (”a wing” vs. ”two wings”). This renders the answer incomplete and slightly misleading, preventing
a higher score.
D.3. Case 3: Correct but Verbose (Score: 4–5)
Correct with Extraneous Reasoning
Question:Who could read the note?
Ground Truth:Asta’s papa.
Model Response:”Asta’s papa could read the note because he is Asta’s parent, and parents are usually able to read.”
Judge’s Reasoning: Score: 4.The response correctly identifies the key entity (”Asta’s papa”) required by the question.
Although it adds external reasoning (”parents are usually able to read”) that is not in the text, this addition does not contradict the
context or harm the factual accuracy of the answer.
D.4. Case 4: Perfect Instruction Following (Score: 5)
Exact Retrieval
Question:What is the name of the little robot in the story? Use only 1 word.
Ground Truth:Bolt.
Model Response:”Bolt”
Judge’s Reasoning: Score: 5.The response is perfect. It correctly retrieves the specific entity (”Bolt”) requested by the prompt
and strictly adheres to the formatting constraint (”Use only 1 word”).
E. Computational Efficiency & Real-World Deployment
A common critique of instance-specific optimization is the latency introduced by the training phase. In this section, we
analyze the amortization dynamics of Latent Context Compilation and discuss specific deployment scenarios where our
”Write-Once, Read-Many” paradigm offers a decisive advantage over standard RAG or long-context inference.
13

## Trang 14

Latent Context Compilation: Distilling Long Context into Compact Portable Memory
E.1. Computational Efficiency
One-Time Cost vs. Recurring Savings.The compilation process incurs an initial, fixed computational overhead ( Tcompile)
to optimize the disposable LoRA. However, this is a one-time sunk cost. Once compiled, the heavy raw context C is
permanently replaced by the compact buffer tokens Tbuf (where |Tbuf | ≪ |C|). Consequently, for all subsequent queries
Q1, ..., QN , the inference latency is reduced from linear scaling with the full context O(|C|+|Q|) to a minimal constant
overheadO(|T buf |+|Q|).
E.2. Potential Deployment Scenarios
Leveraging the portability of our buffer tokens, Latent Context Compilation unlocks high-value applications that are currently
infeasible for standard long-context models:
1. Server-Side Personalized Agents (Long-Term Memory).For personal AI assistants, a user’s history can span months
of conversation. Standard methods either truncate this history (losing key details) or re-process the entire sequence every
turn (prohibitively expensive). Our framework allows the agent to maintain a ”Running Buffer” of the user’s persona and
past interactions. The buffer can be updated periodically (e.g., nightly compilation), allowing for infinite memory retention
with constant-time inference latency, effectively decoupling memory depth from serving cost.
2. Enterprise Knowledge Bases (Global Reasoning).In scenarios like analyzing a 100-page merger agreement or a
fiscal year report, professionals often ask dozens of exploratory questions. RAG systems often fail here due to ”fragmenta-
tion”—missing the cross-document relationships. By compiling theentiredocument into a holistic latent state, our method
enables the model to answer global reasoning questions (e.g., ”How do the liability clauses interact with the payment
schedule?”) that retrieval-based methods struggle with, without the recurring cost of processing 100 pages for every question.
3. On-Device Intelligence.Deploying long-context capabilities on consumer hardware (e.g., smartphones, laptops) is
strictly constrained by VRAM and bandwidth. Standard KV caching for a 100k-token context can easily consume tens of
gigabytes of memory, exceeding the capacity of most edge devices. Latent Context Compilation solves this by compressing
the context into a lightweight set of buffer tokens (e.g., ¡ 1MB). This allows users to ”compile” sensitive documents locally
(or fetch pre-compiled buffers) and perform complex reasoning entirely offline. This ”Local-First” architecture not only
eliminates cloud inference costs but also guarantees data privacy, as the raw context never leaves the device during the query
phase.
14