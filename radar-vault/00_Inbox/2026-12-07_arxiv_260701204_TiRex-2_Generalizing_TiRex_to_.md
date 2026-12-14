---
type: paper
created: 2026-12-07
tags:
- type/paper
- type/web-capture
status: draft
confidence: low
source: https://arxiv.org/abs/2607.01204
arxiv: '2607.01204'
authors:
- Patrick Podest
- Marco Pichler
- Elias Bürger
- Levente Zólyomi
- Bernhard Voggenberger
- Wilhelm Berghammer
- Daniel Klotz
- Sebastian Böck
- Günter Klambauer
- Sepp Hochreiter
fulltext: true
wiki_status: ingested
ingested_at: '2026-12-07'
ingested_hash: 488c628eb27d6dcc6a29ea842246e3b3a691c65d
---

# TiRex-2: Generalizing TiRex to Multivariate Data and Streaming

> Nguồn: https://arxiv.org/abs/2607.01204 · arXiv:2607.01204
> Patrick Podest, Marco Pichler, Elias Bürger, Levente Zólyomi, Bernhard Voggenberger, Wilhelm Berghammer, Daniel Klotz, Sebastian Böck, Günter Klambauer, Sepp Hochreiter · 2026-07-01 · Accepted as an oral at the 40th Conference on Neural Information Processing Systems (NeurIPS 2026)

## Abstract

We introduce TiRex-2, a recurrent xLSTM-based time series foundation model that generalizes the univariate TiRex to multivariate forecasting with both past and future covariates. Real-world forecasting is inherently sequential: observations arrive continuously, variables evolve jointly, and a subset of covariates is known ahead of time. Existing Transformer-based time series foundation models capture cross-variate dependencies, but the cost of ingesting each new observation grows at least linearly with context length, even with KV caching. TiRex-2 addresses these limitations with a memory-centric recurrent design built around an asymmetric group-attention variate mixer: paired with a bidirectional time mixer, it integrates future-known covariates while keeping target variables strictly causal. To our knowledge no other time series foundation model does both, and it is what makes streaming at constant per-patch cost possible. For scalable multivariate pretraining, we propose a synthetic coupling pipeline that composes multivariate samples on the fly from large univariate corpora. On GIFT-Eval, TiRex-2 improves on the zero-shot Chronos-2-Synth on all four statistics, and on Chronos-2 under a matched corpus. On fev-bench Chronos-2 stays ahead on skill score at $2.2\times$ the mean active parameters. TiRex-2 uses 38.4M active parameters in univariate mode, plus 44.1M for multivariate forecasting. Code is available at https://github.com/NX-AI/tirex-2 .

## Toàn văn (arXiv HTML)

TiRex-2: Generalizing TiRex to Multivariate Data and Streaming 
Patrick Podest *,1,2,3 Marco Pichler *,1,2,3 Elias Bürger 1,2 Levente Zólyomi 1,3 Bernhard Voggenberger 3 Wilhelm Berghammer 1,2 Daniel Klotz 4 Sebastian Böck 3 Günter Klambauer 1,2,3 Sepp Hochreiter 1,2,3 
## 1  Introduction 
Figure 1 : Comparison of TiRex-2, Chronos-2, and TiRex.
Chronos-2 supports multivariate forecasting with covariates, but is neither target-causal nor constant-memory. TiRex-2 adds these properties while preserving native multivariate covariate support (for more details see Table 10 ). Time series arise across diverse domains, including cloud
operations ( Joosen et al., 2023 ) , macroeconomics ( Sims, 1980 ) , earth
sciences ( Kratzert et al., 2018 ) , healthcare ( Johnson et al., 2023 ) , and industrial
monitoring ( V E et al., 2021 ) , where the goal is to extrapolate observed dynamics into the future. Reliable forecasts underpin high-stakes decisions such as flood mitigation ( Nearing et al., 2024 ) and predictive maintenance ( Yan et al., 2024 ) . In practice, systems are rarely described by a single signal, rather multiple interacting variates jointly determine the system state. Effective forecasting therefore requires models that capture both temporal structure within each variate and dependencies across variates. 

Classical approaches, including autoregressive
models ( Hyndman and Khandakar, 2008 ) and exponential
smoothing ( Gardner, 1985 ) , are typically fit to a single
time series and applied to that same series. Vector autoregressive
models ( Sims, 1980 ) extend this paradigm to multiple
variates but remain instance-specific, requiring re-estimation for each
multivariate system. Neural approaches shifted the paradigm toward learning
across collections of related time series, with
LSTMs ( Hochreiter, 1991 ; Hochreiter and Schmidhuber, 1997 ) enabling explicit state tracking and
the integration of multiple input variates ( Nearing et al., 2024 ) . More
recently, time series foundation models (TSFMs) aim to generalize across datasets and domains, with Chronos-2 ( Ansari et al., 2025 ) , TimesFM ( Das et al., 2024 ) , Moirai ( Woo et al., 2024 ) , and TiRex ( Auer et al., 2025b ) as representative examples. 

Despite this progress, a gap remains between univariate scalability and multivariate modelling. Strong univariate foundation models, such as TiRex, Reverso ( Fu et al., 2026 ) , and FlowState ( Graf et al., 2025 ) , often rely on a channel-independence assumption when applied to multivariate data, thereby neglecting cross-variate dependencies. Multivariate foundation models, including Chronos-2, Moirai , and GTT ( Feng et al., 2024 ) , address this limitation but are predominantly based on Transformer architectures. While effective at modeling joint dependencies, these models incur inference costs that grow with context length and require repeated processing of the full history as new observations arrive. This scaling behavior is fundamentally misaligned with streaming forecasting, where predictions must be updated continuously and efficiently. 

In this work, we introduce TiRex-2, a recurrent time series foundation model that extends TiRex to multivariate forecasting with both past and future covariates while enabling true streaming inference. The model adopts a memory-centric design based on xLSTM, allowing constant-cost state updates as new data arrive. Architecturally, TiRex-2 combines a bidirectional time mixer with an asymmetric group-attention variate mixer, enabling the integration of future-known covariates without violating causality over target variables. 

{nxaiHtmlCallout} {nxaiHtmlCalloutTitle} Our contributions are as follows (see also Figure 1 ): 
• Asymmetric group attention. Asymmetric group attention allows future covariates to be used non-causally while keeping targets strictly causal, a first among TSFMs. This extends TiRex to jointly model multiple target variates with observed (past) and future covariates.
Additionally, the model bypasses the variate mixer in univariate mode, activating only 38.4M parameters, and it activates the additional 44.1M only in multivariate mode. 

• Streaming inference at constant cost. The recurrent state allows incremental forecast updates with constant computation and memory per patch, whereas attention-based models incur costs growing with context length and, if non-causal, require full-context re-computation. Even after 32M streamed time steps, forecast quality shows no sign of drift. 

• Synthetic multivariate coupling for pretraining. We introduce a data generation pipeline that constructs diverse multivariate training instances on the fly from univariate corpora, including indirect, causal, and direct cross-variate dependencies, thereby expanding the effective training distribution. Each mechanism contributes measurably. 

Section 2 reviews related work, Section 3 presents the
setting, architecture, and coupling pipeline, and Section 4 reports the evaluation. 

## 2  Related work 
#### Univariate TSFMs. 
Early transformer-based TSFMs are either
pretrained LLMs ( Xue and Salim, 2022 ; Gruver et al., 2023 ) or trained on time-series data directly ( Ansari et al., 2024 ) .
These approaches commonly pass each time step individually to the model.
However, splitting time series into non-overlapping patches ( Nie et al., 2023 ) has become the dominant architectural choice for TSFMs ( Liu et al., 2025d ; Das et al., 2024 ; Wang et al., 2025 ; Liu et al., 2025a ) .
Recent work has explored large mixture of experts models ( Liu et al., 2026 ; Wu et al., 2026 ) with billions of parameters, Liu et al. (2025b) suggesting that the different experts specialize based on the shape of patches.
In contrast, smaller recurrent neural network (RNN) approaches remain
competitive, both without ( Fu et al., 2026 ; Graf et al., 2025 ) and with ( Auer et al., 2025b ) patching.
In this work, we adapt the recurrent TiRex architecture proposed by Auer et al. (2025b) and extend it via the
variate-mixing attention layers to learn cross-correlation patterns. 

#### Multivariate TSFMs. 
Two architectural strands dominate joint
multivariate forecasting. The first flattens all variates into one sequence with
any-variate attention: Moirai ( Woo et al., 2024 ) and Moirai-MoE ( Liu et al., 2025b ) concatenate all variates into a single
sequence, while MORPHEUS ( Patil et al., 2025 ) interleaves individual
timesteps with separation tokens in between. As single-target variants,
COSMIC ( Auer et al., 2025a ) and TimesFM-ICF ( Faw et al., 2025 ) use the other variates to enhance the
prediction (the covariate setting). Flattening, however, inflates sequence length and limits per-variate
context. The second strand factorizes time and variate attention into separate layers,
introduced by Crossformer ( Zhang and Yan, 2023 ) and adopted for TSFMs
by Feng et al. (2024) and Chronos-2 ( Ansari et al., 2025 ) to
scale to $8{\rm k}$ time steps and many variates; Liu et al. (2024) push
this further by embedding entire time series into single tokens. 

Models differ further in whether they accept past-only or future-known covariates (whose future values are available at inference),
and those handling both alongside multivariate targets remain
rare ( Table 10 ). A complementary line instead adapts
univariate TSFMs through covariate-aware projections, decomposition, trainable
variate-mixing layers, or in-context regression on
covariates ( Benechehab et al., 2025 ; Arango et al., 2025 ; Cheng et al., 2026 ; Ekambaram et al., 2024 ; Chen et al., 2023 ; Auer et al., 2025a ; Bürger et al., 2026 ) . We adopt
factorized time/variate
attention ( Gao et al., 2024 ; Cohen et al., 2025 ; Zhang and Yan, 2023 ) on top of
the recurrent TiRex backbone, yielding memory linear in sequence
length while supporting both covariate types with multivariate targets, allowing
the model to leverage, e.g., historical sensor readings alongside future-known
calendar or promotion features, and adaptively disable variate-mixing for
univariate inputs to preserve the efficiency of TiRex. 

#### Synthetic data generation. 
In data-scarce settings, synthetic data is a viable option for training
TSFMs ( Ansari et al., 2025 ; Oreshkin et al., 2026 ; Moroshan et al., 2025 ) .
Existing generators mostly target univariate time series, using adapted
seasonal ARIMA processes ( Oreshkin et al., 2026 ) , Gaussian
processes ( Ansari et al., 2024 ) , or temporal causal models
(TCMs) ( Xie et al., 2025 ; Runge et al., 2023 ) . For multivariate
time series, Ansari et al. (2025) mention unspecified
“multivariatizers” that couple independently sampled univariate series. We
make this step explicit with a concrete, largely TCM-based framework of coupling
mechanisms for generating diverse synthetic multivariate dependencies. 

## 3  A TiRex architecture for multivariate forecasting with covariates 
### 3.1  Problem setup 
In multivariate time series forecasting,
we want to forecast $F_{x}$ target series $\bm{X}=[\bm{x}_{1},\ldots,\bm{x}_{F_{x}}]^{\top}$ , each
spanning $T$ time steps of historical context and a prediction horizon of $O$ 
time steps, i.e. $\bm{x}_{i,1:T}\in\mathbb{R}^{T}$ and $\bm{x}_{i,T+1:T+O}\in\mathbb{R}^{O}$ .
If available, the model is additionally conditioned on $F_{y}$ 
past covariates $\bm{Y}\in\mathbb{R}^{F_{y}\times T}$ and $F_{z}$ future-known covariates $\bm{Z}\in\mathbb{R}^{F_{z}\times(T+O)}$ , known across the entire prediction horizon (e.g., calendar features or scheduled interventions). Then the goal is to model the conditional distribution 

$\mathcal{P}\bigl(\bm{X}_{T+1:T+O}\bigm|\bm{X}_{1:T},\bm{Y}_{1:T},\bm{Z}_{1:T+O}\bigr).$ 

To this end, the model approximates the distribution above using $Q$ evenly
spaced quantiles, conditioned on the available context: $\hat{\bm{X}}_{T+1:T+O}=[\hat{\bm{X}}_{k,T+1:T+O}]_{k=1}^{Q}$ , where $\hat{\bm{X}}_{k,T+1:T+O}\in\mathbb{R}^{F_{x}\times O}$ denotes the $k^{\text{th}}$ quantile prediction. 

### 3.2  Architecture 

(a) Time mixer 
(b) Overall
architecture 
(c) Variate
mixer 

Figure 2 : TiRex-2 alternates time- and variate-mixing blocks. The variate mixer’s
asymmetric group attention is what allows future-known covariates to be
exploited bidirectionally without leaking future-known targets into earlier
positions. ( 2(b) ) Each multivariate time series is
split into non-overlapping patches before being embedded into tokens. The
stack mixes information across time (time mixer), across variates (variate
mixer) and inside each token (MLP). The output-projection produces $Q$ quantile
forecasts per time step in each output patch. ( 2(a) )
The time mixer applies a forward xLSTM to all variates, plus a weight-tied
reverse pass for future-known covariates, fused linearly.
( 2(c) ) The variate mixer applies group attention
along the variate axis with an asymmetric mask preventing target-to-covariate flow.
Note: we omitted the layer super-scripts of the token
representations $\bm{H}$ inside the blocks
for clarity. #### Block signature. 
Figure 2(b) shows the high-level architecture of TiRex-2. The model first pads targets and past covariates to
length $T+O$ , then splits every variate independently into $L=\lceil(T+O)/P\rceil$ non-overlapping patches of size $P$ 
and embeds each patch into a token, yielding a token tensor $\bm{H}\in\mathbb{R}^{F\times L\times D}$ , with $F=F_{x}+F_{y}+F_{z}$ 
the total number of variates and $D$ the token embedding dimension.
TiRex-2 then alternates a time mixer, which mixes information across the $L$ axis independently per variate, with a
variate mixer, which mixes across the $F$ axis independently per patch. 

#### Input layer. 
The input layer maps each raw variate $\bm{u}\in\mathbb{R}^{T+O}$ , which is a row of either $\bm{X}_{1:T}$ , $\bm{Y}_{1:T}$ or
$\bm{Z}_{1:T+O}$ padded to length $T+O$ , to a sequence of $L$ tokens in three
steps: scaling, patching, and embedding.
Scaling builds on reversible instance normalization ( Kim et al., 2022 ) to mitigate distribution
shift across variates, and adds the inverse hyperbolic sine transform
from econometrics ( Burbidge et al., 1988 ) and energy price forecasting ( Uniejewski and Weron, 2018 ) . This prevents
heavy-tailed variates from dominating the loss.
Concretely, we standardize $\bm{u}$ with its empirical mean $\hat{\mu}$ and standard deviation
$\hat{\sigma}$ computed over the observed context ( $t 
$\tilde{u}_{t}\;=\;(1-b)\operatorname{arcsinh}\!{{\left(\frac{u_{t}-\hat{\mu}}{\hat{\sigma}}\right)}}+b\,u_{t},$ 
which behaves linearly near the origin and logarithmically in the tails. The binary gate
$b$ handles a separate pathology: sparse binary covariates are degenerate under naive standardization,
since the gap between the two standardized levels is $1/\sqrt{p(1-p)}$ , which
scales as $1/\sqrt{p}$ for rare positive classes ( $p\to 0$ ) and
diverges symmetrically as $p\to 1$ . We therefore detect binary variates
with the indicator $b=\bm{1}[\forall\,0\!\leqslant\!t\! < \!T:x_{t}\in\{0,1\}]$ and
bypass the affine transform when $b=1$ , preserving the canonical $\{0,1\}$ 
encoding regardless of context-window sparsity. We defer the full specification to Appendix D .
After scaling, each variate is split into $L=\lceil(T+O)/P\rceil$ non-overlapping patches of length $P$ ;
unobserved positions (future targets, future past-covariate values, and missing entries) are padded.
A two-layer residual MLP shared across variates and patches $\mathbb{R}^{P}\!\to\!\mathbb{R}^{D}$ then embeds each patch into a token of dimension $D$ , yielding the
input tensor $\bm{H}$ consumed by the first block. 

#### Time mixer. 
The time mixer acts along the patch axis $L$ independently for every variate, with directionality determined by
the variate’s type. Target and past-covariate tokens are processed by a strictly forward
xLSTM ( Beck et al., 2024 ) . Future-known covariate tokens are additionally processed in reverse by the same weight-tied xLSTM ( Schmidinger et al., 2025 ) , and the two directions are combined by a linear fusion layer, so that each
future-known covariate token encodes information from both before and after its position. Concretely, the time mixer maps
the input tensor $\bm{H}$ to $\bm{H}^{\prime}$ . Writing
$\bar{\bm{H}}=\mathrm{RMSNorm}(\bm{H})$ for the pre-normalized input, $1\leqslant l\leqslant L$ indexing the patches, $\theta$ the
(weight-tied) parameters of the xLSTM, and
$[\,\cdot\,,\cdot\,]$ and $[\,\cdot\,;\cdot\,]$ for concatenation along the sequence and variate axes, respectively, 

$\displaystyle\tilde{\bm{h}}_{x,l}$ $\displaystyle=\text{xLSTM{}}\!{{\left(\bar{\bm{H}}_{x,1:l};\theta\right)}},$ $\displaystyle\qquad\overrightarrow{\bm{h}}_{z,l}$ $\displaystyle=\text{xLSTM{}}\!{{\left(\bar{\bm{H}}_{z,1:l};\theta\right)}},$ $\displaystyle\tilde{\bm{h}}_{y,l}$ $\displaystyle=\text{xLSTM{}}\!{{\left(\bar{\bm{H}}_{y,1:l};\theta\right)}},$ $\displaystyle\qquad\overleftarrow{\bm{h}}_{z,l}$ $\displaystyle=\text{xLSTM{}}\!{{\left(\bar{\bm{H}}_{z,L:l};\theta\right)}},$ $\displaystyle\tilde{\bm{h}}_{z,l}$ $\displaystyle=\mathrm{Linear}\!{{\left({{\left[\overleftarrow{\bm{h}}_{z,l},\overrightarrow{\bm{h}}_{z,l}\right]}}\right)}},$ $\displaystyle\qquad\tilde{\bm{h}}_{l}\hphantom{{}_{z,}}$ $\displaystyle={{\left[\,\tilde{\bm{h}}_{x,l}\,;\,\tilde{\bm{h}}_{y,l}\,;\,\tilde{\bm{h}}_{z,l}\,\right]}}\in\mathbb{R}^{F\times D}.$ 
The time-mixed output $\bm{H}^{\prime}=\bm{H}+\tilde{\bm{H}}$ , where
$\tilde{\bm{H}}=[\tilde{\bm{h}}_{l}]_{l=1}^{L}$ further passes through a residually connected MLP creating the final block
output.
The time mixer processes just the future known covariates twice (forward and reverse) while targets and past covariates remain strictly forward, making streaming forecasts well-defined (Sec. 3.3 ). 

Following Beck et al. (2024) , who report benefits from mLSTM blocks on
long-context tasks, we instantiate the time mixer as an xLSTM stack that
alternates mLSTM and sLSTM blocks, rather than using the sLSTM-only backbone of
the original TiRex ( Auer et al., 2025b ) . 

#### Variate mixer. 
The number of variates $F$ varies from series to series and there is no
canonical ordering. We therefore implement the variate mixer as multi-head
self-attention, which natively handles arbitrary $F$ and is
permutation-equivariant within each variate type.
We use block-diagonal group attention ( Feng et al., 2024 ; Cohen et al., 2025 ; Ansari et al., 2025 ) , which
prevents interactions across concatenated series and avoids padding to the
largest $F$ in a batch.
Within each group we further apply an asymmetric mask $M$ : target queries may read covariate keys, but covariate
queries cannot read target keys. With $1\leqslant i,j\leqslant F$ indexing (query, key) within the group and $\mathcal{X},\mathcal{Y},\mathcal{Z}$ the target, past- and future-covariate index sets, we have: 

$m_{ij}=\begin{cases}0&\text{ $\neg(i\!\in\!\mathcal{Y}\cup\mathcal{Z}\wedge j\!\in\!\mathcal{X})$,}\\ -\infty&\text{otherwise.}\end{cases}$ (1) 

Entries $m_{ij}=-\infty$ pull the attention weight to 0 in the
$\mathrm{softmax}$ operation preventing information flowing from token
$j\rightarrow i$ (target to covariate) while entries $m_{ij}=0$ allow it (covariate to
target). 

Lemma 1 (One-block target dependence) Let $\bm{h}^{n}_{x,l}$ denote the $l^{th}$ target token after the first $n$ blocks.
Then $\bm{h}^{n+1}_{x,l}$ is a function only of
$\bm{H}^{n}_{x,1:l}$ , $\bm{H}^{n}_{y,1:l}$ , and
$\bm{H}^{n}_{z,1:L}$ . 

The forward-only xLSTM restricts target and past-covariate tokens at patch
$l$ to indices $\leqslant l$ , while the asymmetric mask in Equation 1 blocks every covariate query from reading a target key, so the variate mixer
cannot reintroduce a future-known target dependency through the covariate channel. 

Proposition 1 (Target-causality) By induction on the block depth using Lemma 1 , for every $n\leqslant N$ 
and patch index $l$ the target token $\bm{h}^{n}_{x,l}$ does
not depend on $\bm{h}^{0}_{x,l^{\prime}}$ for any $l^{\prime}>l$ . 

Intuitively, future-known covariates may carry information backward along the patch
axis, but the mask prevents those tokens from ever reading target tokens.
Combined with the output head, the next-patch prediction emitted from
position $l$ therefore cannot read the target patch it is trained to predict.
A full proof is given in Section C.2 . 

To our knowledge, this makes TiRex-2 the first TSFM that exploits
future-known
covariates bidirectionally while keeping target streams strictly causal in a
single forward pass. The closest prior designs are TimeXer ( Wang et al., 2024 ) ,
Timer XL ( Liu et al., 2025c ) and CITRAS ( Yamaguchi et al., 2025 ) . All of them
impose related but weaker asymmetries and are task-specific or fully causal
along time. Section C.4 provides a detailed comparison. 

#### Output layer and loss. 
A residual, two-layer MLP maps the target
hidden representations
$\bm{H}_{x}\in\mathbb{R}^{F_{x}\times L\times D}$ produced by
the final time and variate mixers to patch-wise next-patch quantile forecasts ( Auer et al., 2025b , following) ,
$\hat{\bm{X}}\in\mathbb{R}^{F_{x}\times Q\times(L-1)\times P}$ , i.e., $Q$ quantiles for each of the $P$ time steps of every output patch.
Predictions are returned to the original data domain by applying the inverse of the input scaler, which clips its argument to a conservative bound before applying $\sinh$ to suppress implausibly large outlier predictions and prevent overflow in the output datatype (see Appendix D ).
The model is trained with the pinball loss ( Koenker and Bassett, 1978 ) applied at every output time step (not only on the horizon), giving up to an $(L{-}1)$ -fold denser gradient signal than supervising on the horizon alone: 

$\mathcal{L}=\frac{1}{F_{x}\,Q\,|\mathcal{T}_{\text{obs}}|}\sum_{t\in\mathcal{T}_{\text{obs}}}\sum_{f=1}^{F_{x}}\sum_{k=1}^{Q}\big[\,q_{k}\,\max(x_{f,t}-\hat{x}_{f,k,t},\,0)+(1-q_{k})\,\max(\hat{x}_{f,k,t}-x_{f,t},\,0)\,\big],$ 

where $\mathcal{T}_{\text{obs}}$ is the set of observed (non-missing) target time steps and $q_{k}$ denotes the
$k^{\text{th}}$ quantile level. Missing values are excluded from both sum and normalisation. 

### 3.3  Long-context efficiency and streaming forecasts 
The recurrent xLSTM time mixer keeps the per-block forward time complexity at
$\mathcal{O}(L)$ rather than the $\mathcal{O}(L^{2})$ of attention, the variate dimension $F$ stays constant and therefore does not affect scaling in $L$ . The maintained hidden state of xLSTM additionally enables constant-time updates. Streaming
workloads predominantly involve target and past-covariate streams observed up to
the current time step, both routed through the forward-only xLSTM. In an
online forecasting setting, which we refer to as streaming, each newly arrived
patch can be ingested and a forecast emitted in constant time. In contrast, a
transformer-based time mixer using KV-caching would pay $\mathcal{O}(L)$ per new
patch, its latency growing linearly with the number of patches $L$ .
TiRex-2 can therefore be fed continuously and emit forecasts in time
proportional to the length of the increment, not to the full lookback horizon. 

### 3.4  Synthetic multivariate coupling 
Figure 3 : Synthetic multivariate coupling pipeline. A batch of univariate series is first independently augmented (amplitude trends, censoring, spike injection). A coupling mechanism $c_{i}\sim\mathrm{Uniform}(C)$ is then sampled from $C=\{$ identity, univariate, linear mixing, linear structural causal model (SCM), nonlinear SCM, cointegration, functional $\}$ and, except for the identity and univariate pass-through cases, transforms the augmented series into jointly dependent variates. Post-processing adds realistic structure via covariate enrichment and applies smooth time warping, discretization, and future masking, producing the final multivariate training sample. A model that natively consumes multivariate inputs with covariates only learns to use them if the training distribution actually contains diverse cross-variate dependencies. Existing curated multivariate corpora are too narrow to enforce this learning process, while large univariate corpora are abundant. We bridge this gap with a synthetic coupling pipeline that, at training time, draws a batch of univariate series from a shared pool and couples them on the fly into multivariate samples with controllable cross-variate dependencies (Fig. 3 ): 

Each series is first independently perturbed with piecewise-linear amplitude trends, quantile censoring, and synthetic spikes (Gaussian, triangular, or rectangular kernels), then cropped or NaN-padded to
length  $T$ . Given $F$ such augmented series $\bm{u}_{1},\dots,\bm{u}_{F}\!\in\!\mathbb{R}^{T}$ , one of the following mechanisms is sampled to produce $F$ output variates $\bm{x}_{1},\dots,\bm{x}_{F}\!\in\!\mathbb{R}^{T}$ , written entrywise as $x_{f,t}$ , with a known dependency structure: 

1. Identity / pass-through: $x_{f,t}=u_{f,t}$ or a single univariate output, preserving univariate forecasting ability as a no-coupling control. 

2. Functional coupling: $x_{f,t}=\phi_{f}(u_{0,t})+\varepsilon_{f,t}$ with monotone, compressive, discretizing, or piecewise-linear $\phi_{f}$ , yielding direct pointwise dependence as in sensor redundancies. 

3. Linear mixing: $x_{f,t}=\sum_{i=1}^{F}a_{fi}\,u_{i,t}$ , with the singular-value spectrum of the mixing matrix $A=(a_{fi})$ sampled from dominant, uniform, or power-law regimes, mimicking shared latent drivers as in factor models. 

4. Cointegration: $x_{f,t}=\sum_{k}\Lambda_{fk}\,s_{k,t}+\xi_{f,t}$ with shared random-walk trends $s_{k,t}$ and stationary AR(1) residuals $\xi_{f,t}$ , reproducing long-run equilibria between nonstationary variates. 

5. Linear structural causal model: a random directed acyclic graph with lagged edges, $x_{f,t}=\sum_{i\in\mathrm{pa}(f)}\alpha_{if}\,u_{i,\,t-\tau_{if}}+\varepsilon_{f,t}$ , introducing directed lead–lag structure. 

6. Nonlinear structural causal model: using nonlinearities $g_{if}$ and an optional multiplicative gate $h$ , $x_{f,t}=h(u_{k,\,t-\tau_{k}})\sum_{i\in\mathrm{pa}(f)}g_{if}(u_{i,\,t-\tau_{if}})$ , adding state-dependent coupling. 

The resulting samples are finally enriched with realistic covariate structure: variate permutation, smooth
per-variate time warping via Brownian-bridge lags, patch masking with contiguous NaN blocks ( Auer et al., 2025b ) per-variate, partial future observability by
truncating future portions of random covariates, and discretization in
value (uniform, quantile, power-law) and time (freezes, staircases,
duty cycles). See Appendix G for details. 

## 4  Experiments 
We evaluate TiRex-2 along two axes. First, we compare against other zero-shot time series foundation models on two separate benchmarks, fev-bench ( Shchur et al., 2025 ) and GIFT-Eval ( Aksu et al., 2024 ) . Second, we use synthetic data to isolate streaming behavior, long-horizon forecasting, and covariate-shift sensitivity. We conclude with architectural ablations that quantify the contribution of the main components of TiRex-2. 

#### Training setup. 
We pretrain TiRex-2 for $700{,}000$ steps on $2$ NVIDIA H100 GPUs, followed by a short long-context post-training phase at context length of $8{,}192$ and prediction horizon $512$ time steps to adapt the model to longer sequences. The backbone consists of $N=12$ alternating mLSTM /sLSTM xLSTM blocks. Full hyperparameters and training details for both phases are given in Appendix E . 

#### Evaluation models. 
In the following experiments, we compare TiRex-2 to publicly available
time series foundation models on fev-bench ( Shchur et al., 2025 ) and
GIFT-Eval ( Aksu et al., 2024 ) , restricting to models for which
zero-shot evaluations and inference code were published on the respective
leaderboard. This yields two benchmark-specific comparison sets: on fev-bench,
Chronos-Bolt, Moirai -2, Toto-1.0 ( Cohen et al., 2024 ) ,
TiRex ( Auer et al., 2025b ) , TimesFM-2.5 ( Das et al., 2024 ) , and
Chronos-2 ( Ansari et al., 2025 ) ; Figure 5 additionally
includes TabPFN-TS ( Hoo et al., 2024 ) , Sundial-Base ( Liu et al., 2025d ) and the statistical baselines of the benchmark itself. On GIFT-Eval, Chronos-2-Synth, PatchTST-FM-r1 (Granite and
base) ( Wen et al., 2026 ) ,
TiRex, TimesFM-2.5, and
FlowState-r1.1 ( Graf et al., 2025 ) .
On the other experiments we compare TiRex-2 against purely multivariate TSFMs
on synthetic data, and therefore relax the zero-shot constraint. We include
Moirai (1.0 and MoE) ( Woo et al., 2024 ; Liu et al., 2025b ) ,
GTT ( Feng et al., 2024 ) , Toto, and Chronos-2. 

### 4.1  Zero Shot 
Figure 4 : Zero-shot performance of TiRex-2 against the best
time series foundation models on each metric: the fev-bench SQL skill
score against Seasonal Naive, where higher is better, and GIFT-Eval MASE and
CRPS, where lower is better. Panels are sorted with the best model at the top,
so the leaderboard position is read the same way in all three. Figure 5 : Zero-shot performance of TiRex-2 against time series models on fev-bench (SQL) using both Pairwise Win Rate and Pairwise Skill Score with 95% confidence intervals. We evaluate zero-shot forecasting on two complementary benchmarks. fev-bench ( Shchur et al., 2025 ) probes the ability to exploit past and future-known covariates, whereas GIFT-Eval ( Aksu et al., 2024 ) probes generalization across diverse domains, sampling frequencies, and horizons. To rule out training-test leakage, we pretrain a
separate checkpoint per benchmark, with overlapping datasets removed from the respective
training corpus (see Appendix F ). Chronos-2 includes train-splits of GIFT-Eval during pretraining, so the zero-shot comparison there is against Chronos-2-Synth, which
TiRex-2 improves on across all four statistics. Under a corpus matched to Chronos-2,
TiRex-2 improves on Chronos-2 on all four as well ( Section B.2 ).
On fev-bench Chronos-2 remains ahead ( Figure 4 , Section B.1 ). Figure 5 gives the pairwise picture against every other model on the
leaderboard: TiRex-2 wins 65–100% of tasks against all of them but Chronos-2, with
which it splits tasks evenly ( $51.0$ , CI $41.0$ – $60.0$ ) while trailing by $1.8$ SQL
skill points. 

### 4.2  Sensitivity to streaming, covariates and forecast horizon 
Figure 6 : Left: streaming. MAE is stable far beyond the $2{\rm k}$ pretraining and
$8{\rm k}$ post-training context boundaries (dashed).
Middle: long-horizon forecasting on dysts (log $y$ -axis), averaged
over temporal granularities. TiRex-2 attains lower MAE than Chronos-2 at
all horizons, with the gap widening as the horizon grows (per-granularity
results in Figure 9 ).
Right: covariate shift sensitivity. TiRex-2 retains useful covariate signal
over a wider lag range than Chronos-2.
Setup in Sections 4.2 and B.7 . #### Streaming. 
The causal, recurrent design of TiRex-2
(Sec. 3.3 ) lets the model ingest arbitrarily long contexts
patch by patch at constant per-patch cost for target and past-covariate
streams and emit a forecast after every update. We stream up to $32$ M time
steps of a first-order autoregressive target driven by a noisy, lagged
covariate registered as future-known, and report MAE per emitted patch
(Fig. 6 , left). Forecast quality remains
stable far past the $8{\rm k}$ post-training context: the recurrent state
extrapolates cleanly to context lengths $4000\times$ beyond training, without
any sign of saturation or drift. On real data, Pichler et al. (2026) confirm
that TiRex-2 retains its accuracy on the full history of the ten fev-bench
tasks exceeding $50{\rm k}$ steps, while all other evaluated TSFMs degrade
beyond their trained context. Section B.3 presents additional
results on retained forecast quality as well as latency and memory
measurements. 

#### Long-horizon forecasting. 
Long-horizon forecasting on chaotic systems is effectively a
covariate-utilisation stress test: models must extract signal from the remaining state variables to maintain accuracy at long horizons. The dysts benchmark ( Gilpin, 2021 ) provides 135
chaotic trajectories at three temporal granularities. We forecast one
channel as target with the rest as future-known covariates, evaluating TiRex-2
and Chronos-2 at $h\!\in\!\{32,64,\ldots,1056\}$ . 

#### Covariate shift sensitivity. 
Since real-world covariates are rarely perfectly aligned with the target ( Podobnik et al., 2010 ; Zhao et al., 2023 , e.g.) , we probe
shift tolerance by pairing synthetic random-walk targets with a
shifted, noisy covariate, $z_{t}^{\tau}=x_{t-\tau}+\varepsilon_{t}$ , $\varepsilon_{t}\!\sim\!\mathcal{N}(0,\,0.1^{2})$ , where $x$ is the target and $\tau$ the shift in
time steps, and tracking
the MAE against $\tau$ 
(Fig. 6 ). TiRex-2 remains informative
well beyond the range where Chronos-2 has fallen back to its no-covariate
baseline.
For Toto-1.0, GTT and Moirai-MOE the covariate was provided as a past covariate
since this is the setting which the models support, one can therefore see that
the models only make gains for negative shifts, where the future is shifted into the past. 

### 4.3  Ablations 
We ablate the core design choices of TiRex-2 on fev-bench,
which contains enough genuinely multivariate tasks to produce
meaningful signal. Moreover, we investigate the impact of each mechanism of the synthetic multivariate coupling on fev-bench and compare those impacts on GIFT-Eval. Each configuration is trained with up to six seeds.
We report mean and standard deviation of the SQL and MASE skill score metrics for fev-bench, and the MASE and CRPS metrics for GIFT-Eval. 

For the architecture ablations, relative to the full model, we remove or
replace group attention, asymmetric attention masking, binary-aware scaling, bidirectional context
mixing, and the mixed sLSTM/mLSTM backbone. We further test the
pre-processor and future-known covariates. Providing future-known covariates
yields a consistent gain, indicating that forecast-window signal
outweighs extended autoregressive history ( Table 1 ). 

In the coupling mechanism ablation, we disable each coupler separately and show
the results in Table 2 . In the multivariate evaluation
(fev-bench), removing any single coupler lowers both skill scores by roughly
2–3 points, so each mechanism contributes; the nonlinear SCM causes the largest
drop in SQL, while identity and functional coupling matter most for MASE.
As expected, on the largely univariate GIFT-Eval the effects are an order of
magnitude smaller and mostly within seed variance, with functional coupling
the only coupler whose removal measurably hurts CRPS. 

Table 1 : Ablation study on fev-bench and the subset with future-known covariates.
The baseline row reports mean SQL skill score $\pm$ std.; other rows report mean deltas
with original std. over six seeds. Rows below the baseline remove or replace a
single component of TiRex-2 (higher is better). 
| Configuration | All fev-bench SQL skill / $\Delta$ | Future-known cov. subset SQL skill / $\Delta$ |
|---|---|---|
| TiRex-2 (full) | 45.5 $\pm$ 0.15 | 45.19 $\pm$ 0.38 |
| No group attention | $-$ 9.67 $\pm$ 2.22 | $-$ 18.73 $\pm$ 3.44 |
| No asymm. mask | $-$ 4.35 $\pm$ 0.24 | $-$ 8.05 $\pm$ 0.37 |
| No future-known covariates | $-$ 1.87 $\pm$ 0.15 | $-$ 6.59 $\pm$ 0.43 |
| Forward only | $-$ 1.37 $\pm$ 0.12 | $-$ 4.62 $\pm$ 0.37 |
| sLSTM only | $-$ 0.26 $\pm$ 0.17 | $-$ 0.16 $\pm$ 0.28 |
| No binary-aware scaler | $-$ 0.13 $\pm$ 0.12 | +0.07 $\pm$ 0.27 |
| 8k $\to$ 2k context | $-$ 0.12 $\pm$ 0.13 | $-$ 0.09 $\pm$ 0.15 | 
Table 2 : Leave-one-out ablation of the coupling mechanisms. fev-bench:
skill score against Seasonal Naive over 100 tasks, higher is better, so a
negative delta means the ablation hurt. GIFT-Eval: raw MASE and CRPS, lower
is better, so a positive delta means the ablation hurt. Three seeds. 
| | fev-bench skill $\uparrow$ | fev-bench skill $\uparrow$ | GIFT-Eval $\downarrow$ | GIFT-Eval $\downarrow$ |
|---|---|---|---|---|
| Coupler removed | SQL | MASE | MASE | CRPS |
| none (TiRex-2) | $45.50\pm 0.15$ | $33.74\pm 0.23$ | $0.6970\pm 0.0006$ | $0.4780\pm 0.0009$ |
| Identity/passthrough | $-2.21\pm 0.23$ | $-2.62\pm 0.28$ | $-0.0006\pm 0.0015$ | $-0.0009\pm 0.0000$ |
| Functional | $-2.09\pm 0.07$ | $-2.60\pm 0.04$ | $+0.0066\pm 0.0040$ | $+0.0016\pm 0.0006$ |
| Linear mixing | $-2.05\pm 0.08$ | $-2.41\pm 0.10$ | $+0.0018\pm 0.0025$ | $+0.0003\pm 0.0000$ |
| Cointegration | $-2.12\pm 0.05$ | $-2.45\pm 0.10$ | $+0.0009\pm 0.0019$ | $+0.0007\pm 0.0006$ |
| Linear SCM | $-2.12\pm 0.02$ | $-2.48\pm 0.07$ | $+0.0014\pm 0.0023$ | $-0.0001\pm 0.0006$ |
| Nonlinear SCM | $-2.97\pm 0.11$ | $-2.36\pm 0.20$ | $+0.0000\pm 0.0007$ | $-0.0002\pm 0.0006$ | 

## 5  Conclusion 
We presented TiRex-2, a recurrent xLSTM-based foundation model for
multivariate time series forecasting with past and future-known covariates. By pairing a
bidirectional time mixer with an asymmetric group-attention variate mixer, TiRex-2
exploits future-known covariates while keeping target and past-covariate states strictly
causal, which in turn enables constant-cost streaming inference at arbitrary context lengths.
Together with a synthetic coupling pipeline that supplies the cross-variate diversity missing
from curated multivariate corpora, this yields competitive zero-shot accuracy at a modest
parameter budget: on GIFT-Eval TiRex-2 improves on the zero-shot Chronos-2-Synth on all
four statistics and on Chronos-2 under a matched corpus, and it wins 65–100% of fev-bench
tasks against every baseline but Chronos-2, with which it splits tasks evenly on SQL
( $51.0$ , CI $41.0$ – $60.0$ ) while trailing on aggregate skill score. A natural direction for future work is dynamic
covariate selection.
Just as TiRex-2 bypasses the variate mixer entirely in univariate
mode, an in-context estimate of covariate-target correlation could
prune individual covariates from the group attention whenever
their contribution is negligible, saving FLOPs at inference. 

#### Limitations. 
Streaming at constant per-patch cost covers targets,
past covariates, and future-known covariates whose values are available in
advance: since covariate queries never attend to target keys
( Equation 1 ), the bidirectional covariate representations depend on
covariate inputs alone and are computed once before the stream starts. Only
revisions of already-provided future-known values, e.g. an updated weather
forecast, require recomputing their representations and the target states that
read them. This is rarely binding: such covariates (calendars, scheduled
events) are typically fixed, and revisable ones can be shifted into the causal
region as past covariates, which restores full streaming
( Figure 6 ). Streaming also operates at patch
granularity (32 steps). Our long-context comparisons run baselines past their
trained context; a sliding window at their native length would narrow the gap,
though the per-patch cost advantage holds. 

## Acknowledgments and Disclosure of Funding 
We thank Sebastian Lehner for extensive discussions throughout the development of the model, and Michael List and Andreas Mayr for their valuable feedback.
We further thank Christian Ganhör, Daniil Yefimov, and Martin Loretz for their contributions to the open-source code repository, and Suad Demiri for porting TiRex-2 to Apple devices.
The LIT AI Lab, and the Institute for Machine Learning are supported by the Federal State Upper Austria.
We acknowledge the EuroHPC Joint Undertaking for awarding us access to Leonardo at CINECA (Italy) and MareNostrum 5 at BSC (Spain). 

## Appendix 

## Appendix A Extended results 
Figure 7 : fev-bench SQL skill score against Seasonal Naive versus mean active
parameters across nine zero-shot time series foundation models (TSFMs).
Higher is better, so Pareto-optimal models (TabPFN-TS, TiRex,
TiRex-2, Chronos-2) form the upper-left frontier (dashed staircase,
black outlines); the shaded area marks the dominated subset of the
parameter–skill plane. Chronos-2 attains the highest skill score, at
$\sim\!2.2\times$ the mean active parameters of TiRex-2 and
$\sim\!3\times$ its median runtime ( $0.838$ against $0.273$  s per 100
tasks); TiRex-2 is the strongest model below 100M active parameters. For
TiRex-2 the variate mixer is skipped on purely univariate inputs
(Sec. 3 ), so we report the task-weighted expectation
$\mathbb{E}_{t}[P_{\text{active}}]=P_{\text{base}}+p_{\text{cov}}\,P_{\text{var-mix}}=38.4+0.35\cdot 44.1\approx 53.84$ M over the $65/100$ univariate and
$35/100$ multivariate tasks of fev-bench; in a fully multivariate
deployment the count is $82.5$ M. All other models are dense, so total and
active parameter counts coincide. Figure 8 : Streaming evaluation: MAE of TiRex-2 as a function of cumulative
streamed steps. Univariate and multivariate variants are shown separately.
Shaded regions indicate $\pm 1$ standard deviation of the MAE across
$8$ runs.
Vertical dashed lines mark the pre-training context length ( $2$ k) and
post-training context length ( $8$ k). Figure 9 : Long-horizon forecasting on dysts , MAE vs. forecast horizon
on a log- $y$ axis. Subplots show fine, medium, and coarse temporal granularity.
Shaded bands indicate $\pm 1$  SEM ( $\sigma/\sqrt{N}$ , $N{=}135$ tasks).
TiRex-2 attains lower MAE than Chronos-2 at nearly all horizons. The gap is
largest at fine resolution, where it widens with the horizon; at coarse
resolution the two models are close, with overlapping SEM bands. 

## Appendix B Additional experiments and analyses 
### B.1  Reporting under the fev-bench protocol 
Table 3 reports fev-bench under the benchmark’s own
protocol ( Shchur et al., 2025 ) . SQL denotes its scaled quantile loss,
skill scores are relative to Seasonal Naive. 

Table 3 : fev-bench (100 tasks) under the benchmark protocol. Win rates are
pairwise against the other column, with 95% confidence intervals; skill
scores are relative to Seasonal Naive. Higher is better throughout. 
| Statistic | TiRex-2 | Chronos-2 |
|---|---|---|
| Pairwise win rate, SQL | $51.0$ (CI $41.0$ – $60.0$ ) | $49.0$ |
| Pairwise win rate, MASE | $44.0$ (CI $34.0$ – $54.0$ ) | $\mathbf{56.0}$ |
| Skill score, SQL | $45.5$ | $\mathbf{47.3}$ |
| Skill score, MASE | $33.7$ | $\mathbf{35.5}$ | 
Against the remaining baselines TiRex-2 wins $65$ – $100\%$ of tasks on SQL
and $63$ – $99\%$ on MASE, at roughly $2.2\times$ fewer active parameters and
roughly $3\times$ lower median runtime ( $0.273$ against $0.838$  s per 100
tasks). 

Broken down by covariate type ( Table 4 ), TiRex-2 leads
Chronos-2 on tasks with past-only covariates on both metrics, while Chronos-2
is ahead when future-known covariates are present. On tasks carrying both
types, the three models supporting future-known covariates stay above $37$ 
SQL and $24$ MASE skill, while all others fall below $31$ and $17$ . 

Table 4 : fev-bench skill scores against Seasonal Naive by covariate type,
under the benchmark protocol; higher is better, best per column in bold,
second best underlined. Subsets: all tasks ( $n=100$ ), known covariates only
( $18$ ), past covariates only ( $12$ ), both types ( $12$ ), and any dynamic
covariate ( $42$ ); the middle three partition the last. 
| | Skill score, SQL | Skill score, SQL | Skill score, SQL | Skill score, SQL | Skill score, SQL | | Skill score, MASE | Skill score, MASE | Skill score, MASE | Skill score, MASE | Skill score, MASE |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Model | all | known | past | both | any | | all | known | past | both | any |
| Chronos-2 | $\mathbf{47.3}$ | $\mathbf{52.6}$ | $\underline{42.4}$ | $\mathbf{42.5}$ | $\mathbf{47.0}$ | | $\mathbf{35.5}$ | $\mathbf{43.2}$ | $36.6$ | $\mathbf{30.3}$ | $\mathbf{37.9}$ |
| TiRex-2 | $\underline{45.5}$ | $\underline{49.7}$ | $\mathbf{43.9}$ | $37.7$ | $\underline{44.8}$ | | $\underline{33.7}$ | $\underline{39.8}$ | $\mathbf{39.7}$ | $24.6$ | $\underline{35.8}$ |
| TabPFN-TS | $41.5$ | $47.1$ | $36.8$ | $\underline{40.6}$ | $42.5$ | | $29.8$ | $37.7$ | $32.7$ | $\underline{28.1}$ | $33.6$ |
| TiRex | $42.6$ | $42.7$ | $40.6$ | $29.9$ | $38.7$ | | $30.0$ | $31.2$ | $\underline{36.8}$ | $14.1$ | $28.5$ |
| TimesFM-2.5 | $42.2$ | $41.4$ | $37.4$ | $30.7$ | $37.4$ | | $30.2$ | $31.0$ | $33.4$ | $16.1$ | $27.8$ |
| Toto-1.0 | $40.8$ | $37.7$ | $39.0$ | $26.9$ | $35.2$ | | $28.2$ | $26.2$ | $34.0$ | $12.8$ | $25.1$ |
| FlowState | $39.9$ | $40.3$ | $36.8$ | $30.5$ | $36.7$ | | $27.8$ | $30.5$ | $32.4$ | $15.9$ | $27.2$ |
| Chronos-Bolt | $38.9$ | $40.9$ | $34.9$ | $28.6$ | $35.9$ | | $26.5$ | $30.3$ | $29.5$ | $13.5$ | $25.6$ | 

### B.2  GIFT-Eval under a matched training corpus 
Two TiRex-2 checkpoints are evaluated: one strictly zero-shot, with all
overlapping datasets removed ( Appendix F ), and one trained on a
corpus matched to Chronos-2. Neither configuration touches the test split. 

Table 5 : GIFT-Eval. Lower is better throughout; ranks are averaged over
tasks. Chronos-2 trains on the GIFT-Eval pre-train splits, so its zero-shot
counterpart is Chronos-2-Synth; comparisons are meaningful only within a
block. No configuration touches the test split. 
| Model | MASE | MASE rank | CRPS | CRPS rank |
|---|---|---|---|---|
| Zero-shot: GIFT-Eval pre-train splits unseen | Zero-shot: GIFT-Eval pre-train splits unseen | Zero-shot: GIFT-Eval pre-train splits unseen | Zero-shot: GIFT-Eval pre-train splits unseen | Zero-shot: GIFT-Eval pre-train splits unseen |
| TiRex-2 (zero-shot) | $\mathbf{0.697}$ | $\mathbf{43.18}$ | $\mathbf{0.478}$ | $\mathbf{38.28}$ |
| Chronos-2-Synth | $0.720$ | $60.47$ | $0.496$ | $59.28$ |
| Trained on the GIFT-Eval pre-train splits | Trained on the GIFT-Eval pre-train splits | Trained on the GIFT-Eval pre-train splits | Trained on the GIFT-Eval pre-train splits | Trained on the GIFT-Eval pre-train splits |
| TiRex-2 (matched corpus) | $\mathbf{0.678}$ | $\mathbf{36.20}$ | $\mathbf{0.467}$ | $\mathbf{34.68}$ |
| Chronos-2 | $0.698$ | $38.96$ | $0.485$ | $39.50$ | 

### B.3  Streaming: per-patch latency and memory 
At batch size 1, Chronos-2 costs $17.8$  ms up to 2k, $107$  ms at
$2.6\times 10^{4}$ steps, $1.67$  s at $2.1\times 10^{5}$ and $28.4$  s at
$1.05$ M; TiRex-2 recompute costs $206$  ms at $9.7\times 10^{4}$ ,
$956$  ms at $4.7\times 10^{5}$ and $2.07$  s at $1.05$ M. Streaming costs
$15.48$ – $15.60$  ms throughout, i.e. at $1.05$ M steps $133\times$ less than recomputation and $1830\times$ 
less than Chronos-2, which has no incremental path.
Streamed memory is $0.318$  GB at batch size 1 and $0.42$  GB at batch
size 64 at all contexts. At batch size 64 recompute reaches $28.8$  GB
(Chronos-2, $2.0\times 10^{5}$ steps) and $36.9$  GB (TiRex-2,
$4.7\times 10^{5}$ steps). 

### B.4  Streaming: covariate contribution 
Chronos-2 is evaluated under the same streaming regime with its 8k truncation
removed, so that it sees the full stream. 

Table 6 : Streaming to extrapolated context lengths on the AR(1) stream of Section B.7 , mean MAE $\pm$ 1 standard deviation across eight runs. UV is univariate, MV adds one informative
covariate; lower is better. A value is bold only where the two models’
$\pm 1$ SD intervals do not overlap. 
| | Chronos-2 | Chronos-2 | TiRex-2 | TiRex-2 |
|---|---|---|---|---|
| Context | UV | MV | UV | MV |
| 2k | $2.110\pm 0.981$ | $0.766\pm 0.192$ | $2.114\pm 0.322$ | $0.959\pm 0.121$ |
| 8k | $2.857\pm 1.336$ | $1.214\pm 0.490$ | $2.092\pm 0.452$ | $0.952\pm 0.084$ |
| 32k | $2.614\pm 1.570$ | $2.588\pm 1.446$ | $2.088\pm 0.485$ | $\mathbf{0.952\pm 0.071}$ |
| 128k | $2.453\pm 0.792$ | $2.456\pm 0.806$ | $2.090\pm 0.456$ | $\mathbf{0.952\pm 0.101}$ | 
The UV – MV gap of TiRex-2 runs from $1.155$ at 2k to $1.139$ at 128k;
that of Chronos-2 from $1.344$ at 2k to $0.026$ at 32k and $-0.003$ at 128k. 

### B.5  Architectural ablations on GIFT-Eval 
Table 7 : Architectural ablations on GIFT-Eval. First row absolute, others
deltas against it; lower is better, so a positive delta means the ablation
hurt. Three seeds ( Table 1 : six). GIFT-Eval contains far
fewer tasks with informative cross-variate structure than fev-bench, so the
group-attention delta is diluted and not comparable to Table 1 . 
| Variant | MASE | CRPS |
|---|---|---|
| TiRex-2 (full) | $\mathbf{0.697}\pm 0.0006$ | $\mathbf{0.478}\pm 0.0009$ |
| w/o group attention | $+0.0018\pm 0.0027$ | $+0.0032\pm 0.0028$ |
| w/o binary-aware scaler | $-0.0013\pm 0.0011$ | $+0.0000\pm 0.0012$ |
| sLSTM only | $+0.0019\pm 0.0020$ | $+0.0022\pm 0.0007$ |
| Context length 2k | $+0.0156\pm 0.0011$ | $+0.0111\pm 0.0012$ | 
Table 7 shows architecture ablations evaluated on GIFT-Eval.
Relative to the pure sLSTM backbone, the mixed backbone gives a median
inference speed-up of $5$ to $7\%$ , up to roughly $20\%$ on the smallest
datasets, and trains $25\%$ faster. Removing the binary-aware bypass costs
$0.4\pm 0.1$ SQL skill points on the 43 short-context fev-bench tasks,
against $0.1\pm 0.1$ overall. 

### B.6  Scaling the number of covariates 
In we contrast TiRex-2’s and
Chronos-2’s ability of extracting progressively more information from future
known covariates.
We use $M$ independent AR(1) series whose scaled sum, perturbed by Gaussian noise,
forms the target, with $k$ of them revealed as known past and future
covariates ( Section B.7 ). 

Table 8 : Covariate scaling at $M=128$ , construction in Section B.7 . MSE of the median forecast over 128 repetitions
(SEM $\approx 0.02$ ) and per-call latency in milliseconds; lower is better
for both. 
| $k$ | TiRex-2 MSE | Chronos-2 MSE | TiRex-2 ms | Chronos-2 ms |
|---|---|---|---|---|
| $0$ | $1.080$ | $1.080$ | $\mathbf{0.78}$ | $1.15$ |
| $16$ | $1.056$ | $\mathbf{1.031}$ | $\mathbf{9.71}$ | $17.36$ |
| $64$ | $\mathbf{0.913}$ | $0.998$ | $\mathbf{44.50}$ | $63.35$ |
| $128$ | $\mathbf{0.819}$ | $0.996$ | $\mathbf{66.20}$ | $135.97$ | 
Table 9 : Covariate scaling at $M=256$ , MSE of the median forecast
(mean $\pm$ 1 SEM). Larger $M$ lowers each covariate’s individual
contribution, so the two sweeps are not directly comparable at equal $k$ . 
| $k$ | TiRex-2 MSE | Chronos-2 MSE |
|---|---|---|
| $0$ | $1.093\pm 0.021$ | $1.095\pm 0.021$ |
| $16$ | $1.104\pm 0.023$ | $1.114\pm 0.020$ |
| $32$ | $1.079\pm 0.022$ | $1.073\pm 0.020$ |
| $96$ | $\mathbf{0.991\pm 0.020}$ | $1.059\pm 0.019$ |
| $256$ | $\mathbf{0.932\pm 0.018}$ | $1.057\pm 0.019$ | 
At $M=256$ the $96\to 256$ step still yields a gain for TiRex-2;
Chronos-2 is flat from $k\approx 32$ at $M=128$ and $k\approx 96$ at
$M=256$ . In units of covariates’ worth of information ( $\Delta\cdot M$ ),
TiRex-2 extracts 33 to 41 against Chronos-2’s roughly 10. At $M=1024$ the
per-covariate correlation with the target is $0.030$ ( $0.085\to 0.060\to 0.030$ across the three sweeps) and neither model improves over $k=0$ ; a
$k=1024$ forward pass costs TiRex-2 $0.52$  s and $4.0$  GB against
Chronos-2’s $2.28$  s and $21.9$  GB. 

### B.7  Experimental setup for the streaming, ablation and covariate-scaling results 
This section collects the experimental setups behind the results reported in Sections B.3 to B.6 , one paragraph per
subsection and in the same order. Every trained arm in this appendix uses three
seeds and we report mean $\pm$ std across them; Table 1 in the main
text uses up to six for some arms, and each caption states its own count. 

#### Latency and memory ( Section B.3 ). 
Single NVIDIA A40 with 48 GB, one process on one GPU. Both models run in
float32 with torch.set_float32_matmul_precision("highest") . One
series, context from 192 steps to $1.05\times 10^{6}$ , at batch size 64 and 1;
a random-walk series with a fixed seed, so that context length is exactly
controllable. We perform 200 timed calls per configuration after 32 untimed
warmups, each call bracketed by torch.cuda.synchronize() and timed
with time.perf_counter() , and report the mean end-to-end predict
latency; run-to-run standard deviation is at most $0.45$  ms throughout. A
configuration is dropped once it exhausts the device. Chronos-2 uses patch
size 16; TiRex-2 uses patch size 32, so one streamed step
ingests one new patch. Latency is reported per call, not per forecast step. 

#### Streaming covariate contribution ( Section B.4 ; Table 6 and Figure 6 ). 
A first-order autoregressive target driven by a noisy, lagged covariate: the
target responds to the covariate with a delay, so the covariate’s relevant
information always lies in the target’s relative past. The covariate is
registered as future-known. Both are ingested patch by patch with a forecast
emitted after every update; eight runs per configuration. 

#### Architectural ablations ( Section B.5 ; ). 
Each arm is trained for 700k steps on three seeds, with architecture and
evaluation configuration held fixed across arms. fev-bench results follow
the benchmark protocol ( Shchur et al., 2025 ) with skill scores against
Seasonal Naive over 100 tasks; GIFT-Eval results are raw MASE and CRPS under
that benchmark’s protocol ( Aksu et al., 2024 ) . 

#### Covariate scaling ( Section B.6 ; ). 
We generate $M$ independent AR(1) series $x_{i,t}$ with $\rho=0.9$ , each
standardized to unit marginal variance via innovation variance $1-\rho^{2}$ .
Their sum scaled by $1/\sqrt{M}$ is a unit-variance signal, which we perturb
with Gaussian noise of $\sigma=0.3$ to form the target $y$ ; $\sigma^{2}=0.09$ 
is an irreducible error floor. Revealing $k$ of the $M$ series leaves a
Bayes-optimal error of $\sigma^{2}+(M-k)/M$ . We supply $k$ series as known past
and future covariates, nested across $k$ , with context 2048 and horizon 320,
and score the median forecast by MSE over 128 repetitions, reporting mean
$\pm$ 1 SEM. Both models see identical realizations, so the comparison is
paired. 

## Appendix C Asymmetric group attention: leakage derivation and details 
This appendix expands on the variate-mixer paragraph of Section 3 and gives (i) the full specification of the asymmetric group attention, (ii) a proof that the
asymmetric mask together with the forward-only xLSTM on targets and past covariates is sufficient for
target-causality ( Proposition 1 ), and (iii) a counterexample showing that the asymmetric mask is necessary : dropping the $\mathcal{Y}\cup\mathcal{Z}\!\to\!\mathcal{X}$ block opens a concrete two-block leakage path
from future targets into earlier target representations. 

### C.1  Notation and group structure 
As in the main paper, a mixer is a map $\bm{H}\mapsto\bm{H}^{\prime}$ between token tensors in $\mathbb{R}^{F\times L\times D}$ , and one
TiRex-2 block applies a time mixer followed by a variate mixer. We write $\bm{h}_{f,l}$ for the token of variate $f$ at
patch $1\leqslant l\leqslant L$ , and $\mathcal{X},\mathcal{Y},\mathcal{Z}\subseteq\{1,\dots,F\}$ for the index sets of the target,
past-covariate and future-covariate variates. Depth enters only through block outputs: as in Lemma 1 ,
$\bm{H}^{n}$ is the output of the $n$ -th block and $\bm{H}^{0}$ the output of the input layer; representations inside a
block carry no index.
The variates are partitioned into groups. Inside the variate mixer we transpose to
shape $L\times F\times D$ and apply attention along the $F$ axis independently per patch position $l$ .
The additive mask $M\in\{0,-\infty\}^{F\times F}$ is shared across all patch positions and block-diagonal in
this group structure: every entry linking variates of different groups is set to $-\infty$ , while within a group 

$m_{ij}\;=\;\begin{cases}0&\text{if }\neg\!\bigl(i\!\in\!\mathcal{Y}\cup\mathcal{Z}\,\wedge\,j\!\in\!\mathcal{X}\bigr),\\ -\infty&\text{otherwise,}\end{cases}$ (2) 
where $i,j\in\{1,\dots,F\}$ index (query, key). Equivalently, within a group the mask sends each query to its set of admissible keys via 

$i\;\longmapsto\;\begin{cases}\mathcal{X}\cup\mathcal{Y}\cup\mathcal{Z}&\text{if }i\in\mathcal{X},\\ \mathcal{Y}\cup\mathcal{Z}&\text{if }i\in\mathcal{Y}\cup\mathcal{Z},\end{cases}$ 
so target queries attend to target and covariate keys, whereas covariate queries attend to covariate keys only. 

### C.2  Proof of proposition 1 (sufficiency) 
This subsection establishes that the asymmetric mask ( 1 ) together with the forward-only
xLSTM on targets and past covariates is sufficient to keep target tokens free of future-target dependencies
at every depth; necessity of the mask is treated separately in Section C.3 . 

#### Dependency sets. 
For a token $\bm{h}_{f,l}$ of any representation in the stack, let
$\mathrm{Dep}(\bm{h}_{f,l})\subseteq\{1,\dots,F\}\times\{1,\dots,L\}$ 
be the set of pairs $(f^{\prime},l^{\prime})$ such that $\bm{h}_{f,l}$ is a non-trivial function of the input token $\bm{h}^{0}_{f^{\prime},l^{\prime}}$ .
Define the temporal receptive field $I_{f}(l)=\{1,\dots,L\}$ if $f\in\mathcal{Z}$ and $I_{f}(l)=\{1,\dots,l\}$ otherwise,
and the variate receptive set $S_{f}=\mathcal{X}\cup\mathcal{Y}\cup\mathcal{Z}$ for $f\in\mathcal{X}$ and $S_{f}=\mathcal{Y}\cup\mathcal{Z}$ for $f\in\mathcal{Y}\cup\mathcal{Z}$ .
$I_{f}$ encodes the directionality of the time mixer (forward-only on targets and past covariates, bidirectional on
future covariates), and $S_{f}$ encodes the asymmetric mask ( 1 ) (covariate queries cannot read
target keys). For a mixer $\bm{H}\mapsto\bm{H}^{\prime}$ this gives 

$\displaystyle\mathrm{Dep}\bigl(\bm{h}^{\prime}_{f,l}\bigr)$ $\displaystyle\subseteq\!\!\bigcup_{l^{\prime}\in I_{f}(l)}\!\!\mathrm{Dep}\bigl(\bm{h}_{f,l^{\prime}}\bigr)$ (time mixer), $\displaystyle\mathrm{Dep}\bigl(\bm{h}^{\prime}_{f,l}\bigr)$ $\displaystyle\subseteq\bigcup_{f^{\prime}\in S_{f}}\mathrm{Dep}\bigl(\bm{h}_{f^{\prime},l}\bigr)$ (variate mixer), 
where the variate-mixer union is at fixed patch $l$ since the mixer acts independently per patch. Normalization,
the token-wise MLPs and the residual connections act on each token separately and add nothing: the residual term
contributes $\mathrm{Dep}(\bm{h}_{f,l})$ , which both unions already contain since $l\in I_{f}(l)$ and $f\in S_{f}$ . 

#### Invariant. 
Call a representation admissible if its tokens satisfy 

$\displaystyle\mathbf{(C)}\;\;$ $\displaystyle f\in\mathcal{X},\;(f^{\prime},l^{\prime})\in\mathrm{Dep}\bigl(\bm{h}_{f,l}\bigr)\;\text{ and }\;f^{\prime}\in\mathcal{X}\;\Longrightarrow\;l^{\prime}\leqslant l,$ $\displaystyle\mathbf{(I)}\;\;$ $\displaystyle f\in\mathcal{Y}\cup\mathcal{Z}\;\Longrightarrow\;\mathrm{Dep}\bigl(\bm{h}_{f,l}\bigr)\cap(\mathcal{X}\times\{1,\dots,L\})=\emptyset,$ 
i.e. target tokens depend on no later target input, and covariate tokens depend on no target input at all.
We show that the input is admissible and that every mixer maps an admissible representation $\bm{H}$ to an admissible $\bm{H}^{\prime}$ . 

Input layer : $\mathrm{Dep}(\bm{h}^{0}_{f,l})=\{(f,l)\}$ satisfies both. Time mixer : for $f\in\mathcal{X}$ , $I_{f}(l)\subseteq\{1,\dots,l\}$ ,
so every target-index pair inherited from $\bm{H}$ has $l^{\prime}\leqslant l$ , preserving $\mathbf{(C)}$ . For $f\in\mathcal{Y}\cup\mathcal{Z}$ ,
the union runs over tokens of the same covariate, and $\mathbf{(I)}$ carries over unchanged. Variate mixer : for $f\in\mathcal{X}$ , the union runs over $f^{\prime}\in S_{f}=\mathcal{X}\cup\mathcal{Y}\cup\mathcal{Z}$ at fixed patch $l$ ;
contributions from keys $f^{\prime}\in\mathcal{X}$ satisfy $\mathbf{(C)}$ in $\bm{H}$ (so any target-index pair has $l^{\prime}\leqslant l$ ),
while contributions from $f^{\prime}\in\mathcal{Y}\cup\mathcal{Z}$ contain no target-index pair by $\mathbf{(I)}$ , preserving $\mathbf{(C)}$ .
For $f\in\mathcal{Y}\cup\mathcal{Z}$ , $S_{f}=\mathcal{Y}\cup\mathcal{Z}$ excludes $\mathcal{X}$ , and $\mathbf{(I)}$ holds in $\bm{H}$ for every $f^{\prime}\in S_{f}$ , so $\mathbf{(I)}$ is preserved. 

Applying this to the $2N$ mixers of the stack in order, every representation in the stack is admissible, in
particular every block output $\bm{H}^{n}$ , $n\leqslant N$ . Property $\mathbf{(C)}$ for $\bm{H}^{n}$ is Proposition 1 . $\square$ 

Intuitively, $\mathbf{(I)}$ is what makes the bidirectional time mixer on future covariates safe: covariate tokens never accumulate target information,
so the reverse pass cannot transport target content from a later patch back to an earlier one. 

### C.3  Necessity of the asymmetric mask: two-block leakage counterexample 
The sufficiency proof in Section C.2 leaves open whether the $\mathcal{Y}\cup\mathcal{Z}\!\to\!\mathcal{X}$ 
block in Equation 2 is actually needed, or whether a symmetric variate mixer would already preserve
target-causality. We resolve this by exhibiting an explicit leakage path: without the
$\mathcal{Y}\cup\mathcal{Z}\!\to\!\mathcal{X}$ block, a target representation at patch $l$ depends on target inputs at
positions $l^{\prime}>l$ , even within a single forward pass and without any autoregressive sampling. The leakage path uses one symmetric variate mixer, the bidirectional time
mixer of the next block, and a second variate mixer; three components that are individually well-defined but, in
combination, route information backwards along the time axis. 

Assume the series contains at least one future-covariate variate (index $z\in\mathcal{Z}$ ) and one
target variate (index $x\in\mathcal{X}$ ) in the same group, and follow three consecutive mixers, the primes counting the
mixers applied so far: 

$\bm{H}\;\xrightarrow{\text{variate mixer}}\;\bm{H}^{\prime}\;\xrightarrow{\text{time mixer}}\;\bm{H}^{\prime\prime}\;\xrightarrow{\text{variate mixer}}\;\bm{H}^{\prime\prime\prime}.$ 

#### Step 1 (symmetric variate mixer). 
With a symmetric mask, the future-covariate token at position $l$ aggregates over all variates in the
group, including the target variate $x$ : 

$\bm{h}^{\prime}_{z,l}\;=\;\bm{h}_{z,l}+\sum_{v\in\mathcal{X}\cup\mathcal{Y}\cup\mathcal{Z}}\alpha_{z,v,l}\,\bm{h}_{v,l}\quad\text{with }\alpha_{z,x,l}\neq 0\text{ in general.}$ 
Hence $\bm{h}^{\prime}_{z,l}$ carries information about $\bm{h}_{x,l}$ . 

#### Step 2 (bidirectional time mixer, next block). 
The future-covariate stream is processed by both a forward and a reverse xLSTM. The reverse pass
writes into future-covariate tokens at positions $l^{\prime} 
$\bm{h}^{\prime\prime}_{z,l^{\prime}}\;=\;\phi\!{{\left(\bm{h}^{\prime}_{z,l^{\prime}},\,\bm{h}^{\prime}_{z,l^{\prime}+1},\,\ldots,\,\bm{h}^{\prime}_{z,L}\right)}},$ 
where $\phi$ collects the forward output, the reverse output, and their linear fusion. By Step 1, $\phi$ is a
function of $\bm{h}_{x,l}$ , the target token at the later position $l$ . 

#### Step 3 (variate mixer, next block). 
With a symmetric variate mixer, the target token at position $l^{\prime} 
$\bm{h}^{\prime\prime\prime}_{x,l^{\prime}}\;=\;\bm{h}^{\prime\prime}_{x,l^{\prime}}+\alpha^{\prime}_{x,z,l^{\prime}}\,\bm{h}^{\prime\prime}_{z,l^{\prime}}+\sum_{v\neq z}\alpha^{\prime}_{x,v,l^{\prime}}\,\bm{h}^{\prime\prime}_{v,l^{\prime}},$ 
and by Step 2 the middle term is a function of $\bm{h}_{x,l}$ with $l>l^{\prime}$ .
Composing the three steps, the target representation at the earlier patch $l^{\prime}$ is a non-trivial function of the
target input at the later patch $l$ . During training this leak corrupts the supervision signal: the loss at position $l^{\prime}$ can be reduced by copying from
position $l>l^{\prime}$ , and at inference (where future targets are absent) the resulting representation distribution is
shifted away from training. Single-pass streaming forecasts are then no longer well-defined either. 

#### How the asymmetric mask breaks the chain. 
The mask in Eq. ( 2 ) forbids exactly the
$\mathcal{Y}\cup\mathcal{Z}\!\to\!\mathcal{X}$ direction by setting $\alpha_{z,x,l}=0$ for
all $l$ , thus $\bm{h}^{\prime}_{z,l}$ is independent of any target token, and steps 2–3
cannot inject target information at later positions back into earlier target tokens. 

### C.4  Comparison to prior cross-variate asymmetric attention designs 
Several recent models also impose an asymmetric target $\leftrightarrow$ covariate information flow, but
in different regimes. TimeXer ( Wang et al., 2024 ) compresses
each covariate series into a single learnable token and lets target queries
cross-attend to those tokens. TiRex-2, instead, attends at every patch position,
preserving the temporal alignment between target and covariate features. TimeXer
is moreover a task-specific model and is not evaluated as a zero-shot foundation
model. Timer-XL ( Liu et al., 2025c ) flattens variates and time
into a single token sequence and combines causal intra-variate attention with
covariate-asymmetric attention inside one block. Because it is fully causal
along time, it cannot exploit future covariates. Our design avoids this
limitation by treating future covariates bidirectionally in the time mixer.
CITRAS ( Yamaguchi et al., 2025 ) likewise factorises time and
variate attention and forms variate attention with the target as query and
covariates as keys/values. For future covariates it pairs key at patch $l$ with
value at patch $l{+}1$ to look one step ahead. CITRAS is again task-specific
and its one-step shift is a heuristic substitute
for the proper bidirectional treatment of future covariates that we adopt. 

### C.5  Comparison to multivariate and covariate-aware TSFMs 
Table 10 positions TiRex-2 against existing
multivariate time series foundation models and covariate-aware single-target
models along three axes: (i) whether the model can ingest past- and (ii) future covariates, and
(iii) whether its architecture preserves target causality , i.e., whether
target representations at patch $l$ are guaranteed to be independent of target
inputs at patches $l^{\prime}>l$ . To our knowledge TiRex-2 is the first TSFM to provide support for future covariates and stay causal on the target variate(s). This is a prerequisite for the streaming inference of
Sec. 3.3 since otherwise target states at earlier patches
would change as new time steps arrive. 

Table 10: Past and future-covariate support and target-causality preservation across
multivariate and covariate-aware time series foundation models.
$\checkmark$  = supported/preserved, $\times$  = not supported/not preserved. 
| Model | Past covariates | Future covariates | Target causality |
|---|---|---|---|
| TiRex-2 (ours) | $\checkmark$ | $\checkmark$ | $\checkmark$ |
| Multivariate TSFMs | Multivariate TSFMs | Multivariate TSFMs | Multivariate TSFMs |
| Moirai ( Woo et al., 2024 ) | $\checkmark$ | $\checkmark$ | $\times$ |
| Moirai-MoE ( Liu et al., 2025b ) | $\checkmark$ | $\times$ | $\times$ |
| Toto ( Cohen et al., 2025 ) | $\checkmark$ | $\times$ | $\checkmark$ |
| Chronos-2 ( Ansari et al., 2025 ) | $\checkmark$ | $\checkmark$ | $\times$ |
| TabPFN-TS ( Hoo et al., 2024 ) | $\times$ | $\checkmark$ | $\times$ |
| GTT ( Feng et al., 2024 ) | $\checkmark$ | $\times$ | $\times$ |
| MORPHEUS ( Patil et al., 2025 ) | $\checkmark$ | $\checkmark$ | $\times$ |
| Covariate-aware single-target TSFMs | Covariate-aware single-target TSFMs | Covariate-aware single-target TSFMs | Covariate-aware single-target TSFMs |
| COSMIC ( Auer et al., 2025a ) | $\checkmark$ | $\checkmark$ | $\times$ |
| TimesFM-ICF ( Faw et al., 2025 ) | $\checkmark$ | $\times$ | $\checkmark$ | 

## Appendix D Binary-aware tail-compressing scaler 
This appendix expands on the input-layer paragraph in Sec. 3 and gives (i) the motivation for the
binary-aware bypass, (ii) the full forward and inverse transforms with numerical clipping, and (iii) the per-variate
statistics used by the scaler. 

Given a single variate $\bm{x}\in\mathbb{R}^{T}$ with index set of observed entries
$\mathcal{V}\subseteq\{1,\dots,T\}$ , we compute per-variate statistics over the full context window: 

$\hat{\mu}=\frac{1}{|\mathcal{V}|}\sum_{t\in\mathcal{V}}x_{t},\qquad\hat{\sigma}=\max\!\Bigg(\sqrt{\frac{1}{|\mathcal{V}|}\sum_{t\in\mathcal{V}}(x_{t}-\hat{\mu})^{2}},\;\epsilon\Bigg),$ (3) 
where $\epsilon>0$ is a small constant that prevents division by zero for near-constant or sparse variates. 

#### Why binary signals need a bypass. 
Naive standardization is problematic for sparse binary signals. Consider the
rare-positive case $\bar{p}\ll 1$ (the rare-negative case $\bar{p}\to 1$ is
symmetric by exchanging the roles of the two levels): for $X\in\{0,1\}$ with
$\mathbb{P}(X=1)=\bar{p}$ , the empirical statistics become $\hat{\mu}\approx\bar{p}$ and $\hat{\sigma}\approx\sqrt{\bar{p}(1-\bar{p})}\approx\sqrt{\bar{p}}$ . The two standardized levels are then 

$z_{0}\;=\;\frac{0-\hat{\mu}}{\hat{\sigma}}\;\approx\;\frac{-\bar{p}}{\sqrt{\bar{p}}}\;=\;-\sqrt{\bar{p}},\qquad z_{1}\;=\;\frac{1-\hat{\mu}}{\hat{\sigma}}\;\approx\;\frac{1-\bar{p}}{\sqrt{\bar{p}}}\;=\;\frac{1}{\sqrt{\bar{p}}}-\sqrt{\bar{p}},$ (4) 
yielding a gap 

$z_{1}-z_{0}\;\approx\;\frac{1}{\sqrt{\bar{p}}}-\sqrt{\bar{p}}-{{\left(-\sqrt{\bar{p}}\right)}}\;=\;\frac{1}{\sqrt{\bar{p}}}$ (5) 
that grows without bound as $\bar{p}\to 0$ . The representation of both levels
therefore depends on the context-window sparsity rather than the binary
semantics of the signal. To avoid this, the affine transformation is bypassed
for detected binary variates: 

$\mu=(1-b)\,\hat{\mu},\qquad\sigma=(1-b)\,\hat{\sigma}+b,\qquad b=\bm{1}\!\Big[\,\forall\,t\in\mathcal{V}:\;x_{t}\in\{0,1\}\Big].$ (6) 
This gated parameterization replaces $(\hat{\mu},\hat{\sigma})$ with $(0,1)$ 
when $b=1$ , so the affine transform reduces to the identity without branching.
The construction preserves the canonical $\{0,1\}$ encoding and yields a stable,
sparsity-invariant input regardless of the class balance observed in the context. 

#### Forward and inverse transforms. 
The forward transformation standardizes and applies an $\operatorname{arcsinh}$ 
tail compression to non-binary variates while leaving binary ones unchanged;
the inverse undoes the compression and rescales back to the original domain: 

$\tilde{x}_{t}=(1-b)\,\operatorname{arcsinh}\!\!{{\left(\tfrac{x_{t}-\mu}{\sigma}\right)}}+b\,x_{t},\qquad\hat{x}_{t}=(1-b)\,\Big(\sigma\,\operatorname{sinh}\!\big(\operatorname{clip}_{c}(\tilde{x}_{t})\big)+\mu\Big)+b\,\tilde{x}_{t},$ (7) 
where $\operatorname{clip}_{c}(z)=\max(-c,\min(c,z))$ bounds the input to
$\sinh$ to prevent its exponential growth from exceeding the representable
range of the output datatype and to suppress implausibly large outlier
predictions. We use a fixed bound $c=20$ in training and at inference. Since
the outputs of the model in the normalized domain typically stay well below
this bound, the clip is only very rarely active in practice and acts mainly as
a safeguard against overflow, as $\sinh(20)\approx 2.4\times 10^{8}$ is far
below the range of the output datatype.
A drop-in alternative is to compute $c$ per sample from the per-variate statistics $(\mu,\sigma)$ as 

$c\;=\;\alpha\cdot\operatorname{arcsinh}\!{{\left(\frac{x_{\max}^{(\mathrm{dtype})}-\mu}{\sigma}\right)}},$ (8) 
with safety factor $\alpha\in(0,1]$ , which guarantees $\sigma\sinh(c)+\mu\leqslant x_{\max}^{(\mathrm{dtype})}$ and, for $\alpha < 1$ , additionally suppresses
implausibly large outlier predictions. In our experiments this alternative
yields virtually identical results, since model outputs typically stay well
below either bound and the clip is only very rarely active. 

## Appendix E Training setup 
We pretrain TiRex-2 for $700{,}000$ optimizer steps on $2$ NVIDIA H100 GPUs in
bf16-mixed precision. Training takes approximately $50$ hours wall-clock time at
an effective batch size of $64$ (per-GPU batch size of $32$ , no gradient
accumulation). Optimization uses AdamW ( Loshchilov and Hutter, 2019 ) with a
weight decay of $0.01$ and gradients are value-clipped at $1.0$ to stabilize the
update magnitude in the presence of the heavy-tailed sample-loss distribution
typical of large-scale time-series corpora. 

#### Learning-rate schedule. 
The learning rate follows the OneCycle schedule ( Smith and Topin, 2019 ) as
implemented by torch.optim.lr_scheduler.OneCycleLR with cosine
annealing in both phases ( anneal_strategy=’cos’ ). The schedule is
parameterized by a peak learning rate $\eta_{\max}=1.2\cdot 10^{-3}$ , an
initial divisor $d_{0}=50$ and a final divisor $d_{f}=10^{4}$ , which fix the
boundary values 

$\eta_{0}\;=\;\frac{\eta_{\max}}{d_{0}}\;=\;2.4\cdot 10^{-5},\qquad\eta_{f}\;=\;\frac{\eta_{0}}{d_{f}}\;=\;\frac{\eta_{\max}}{d_{0}\,d_{f}}\;=\;2.4\cdot 10^{-9}.$ (9) 
With total training steps $T=700{,}000$ and warmup fraction
$\rho=0.05$ ( pct_start ), the warmup phase ends at step
$T_{w}=\rho T=35{,}000$ . Letting $t$ denote the current optimizer step and
defining the normalized phase progress 

$s_{w}(t)\;=\;\frac{t}{T_{w}},\qquad s_{a}(t)\;=\;\frac{t-T_{w}}{T-T_{w}},$ (10) 
the schedule is given by 

$\eta(t)\;=\;\begin{cases}\eta_{\max}+\tfrac{1}{2}\big(\eta_{0}-\eta_{\max}\big)\big(1+\cos(\pi\,s_{w}(t))\big),&0\leqslant t\leqslant T_{w}\quad\text{(cosine warmup)},\\[6.0pt] \eta_{f}+\tfrac{1}{2}\big(\eta_{\max}-\eta_{f}\big)\big(1+\cos(\pi\,s_{a}(t))\big),&T_{w} (11) 
Hence $\eta$ ramps cosine-smoothly from $\eta_{0}$ to $\eta_{\max}$ over the
first $5\%$ of training and is then cosine-annealed back to
$\eta_{f}\approx 0$ over the remaining $95\%$ . The cosine-shaped warmup is
particularly well suited when continuing from a pretrained checkpoint: the
gradually increasing step size lifts the parameters out of the local optimum
they occupy without disrupting the geometry of the learned representations,
enabling stable continued training before the main annealing phase takes over. 

#### Model configuration. 
The backbone consists of $N=12$ residual blocks alternating mLSTM and sLSTM, with embedding dimension $d_{\text{model}}=512$ , $h=4$ heads per layer, a feed-forward
expansion to dimension $d_{\text{ff}}=2{,}048$ , QK-normalization, and
dropout $p=0.1$ applied within each block. The model operates on a context of
$L_{\text{ctx}}=2{,}048$ time steps and produces forecasts over a horizon of
$L_{\text{pred}}=320$ steps, with both input and output patch sizes set to
$P_{\text{in}}=P_{\text{out}}=32$ . This yields $L_{\text{ctx}}/P_{\text{in}}=64$ input tokens and
$L_{\text{pred}}/P_{\text{out}}=10$ output tokens per sample. 

#### Training objective. 
We minimize the quantile loss over $K=99$ equidistant quantile levels
$\{\tau_{k}=k/100\}_{k=1}^{99}$ , augmented with soft sample-impact capping to
limit the influence of individual high-loss samples on the gradient. This
prevents pathological tail samples (e.g. rare regime shifts or outliers in the
synthetic mixtures) from dominating the update direction without discarding
their information content entirely. 

### E.1  Long-context posttraining 
To adapt TiRex-2 to longer sequences, we follow pretraining with a short
posttraining phase that extends the context length to
$L_{\text{ctx}}^{\text{pt}}=8{,}192$ and the prediction horizon to
$L_{\text{pred}}^{\text{pt}}=512$ , while keeping the input/output patch size
fixed at $P_{\text{in}}=P_{\text{out}}=32$ .
All architectural hyperparameters
( $N$ , $d_{\text{model}}$ , $h$ , $d_{\text{ff}}$ , dropout, normalization) are
inherited unchanged from pretraining. 

Posttraining is initialized from the pretraining checkpoint and runs for
$T^{\text{pt}}=100{,}000$ optimizer steps, retaining the optimizer
configuration of the pretraining phase (AdamW with weight decay $0.01$ ,
gradient value-clipping at $1.0$ , bf16-mixed precision) and the same training
objective (quantile loss over $K=99$ levels with soft sample-impact capping).
The learning-rate schedule is again OneCycle but with a peak value reduced by
an order of magnitude to
$\eta_{\max}^{\text{pt}}=1.2\cdot 10^{-4}$ , reflecting the fine-tuning
character of this phase and preventing the model from drifting away from the
pretrained solution. 

While trained with a fixed prediction horizon of
$L_{\text{pred}}^{\text{pt}}=512$ , the model is not limited to it at
deployment: on dysts we forecast horizons of up to $1{,}056$ steps
( Figure 6 ). Likewise, the recurrent state of the
xLSTM backbone is not limited to the trained context length: via streaming,
we evaluate contexts of up to $32{,}000{,}000$ steps, i.e. $4{,}000\times$ 
longer than the $8{,}192$ seen in posttraining. 

Table 11 : Training hyperparameters of TiRex-2 for the pretraining and
long-context posttraining phases. 
| | Pretraining | Posttraining |
|---|---|---|
| Optimization | Optimization | Optimization |
| Optimizer | AdamW ( Loshchilov and Hutter, 2019 ) | AdamW ( Loshchilov and Hutter, 2019 ) |
| Weight decay | $0.01$ | $0.01$ |
| Gradient clipping (value) | $1.0$ | $1.0$ |
| Precision | bf16-mixed | bf16-mixed |
| Hardware | $2\times$ NVIDIA H100 | $2\times$ NVIDIA H100 |
| Total steps | $700{,}000$ | $100{,}000$ |
| Effective batch size | $64$ (per-GPU $32$ , no grad. accumulation) | $64$ (per-GPU $32$ , no grad. accumulation) |
| Wall-clock time | $\approx 50$ h | |
| Initialization | random | |
| Learning-rate schedule (OneCycle) | Learning-rate schedule (OneCycle) | Learning-rate schedule (OneCycle) |
| Peak LR $\eta_{\max}$ | $1.2\cdot 10^{-3}$ | $1.2\cdot 10^{-4}$ |
| Warmup fraction | $5\%$ | $5\%$ |
| Initial divisor | $50$ | $50$ |
| Final divisor | $10^{4}$ | $10^{4}$ |
| Architecture | Architecture | Architecture |
| Blocks $N$ | $12$ (alternating mLSTM / sLSTM) | $12$ (alternating mLSTM / sLSTM) |
| Embedding dim $d_{\text{model}}$ | $512$ | $512$ |
| Heads $h$ | $4$ | $4$ |
| FFN dim $d_{\text{ff}}$ | $2{,}048$ | $2{,}048$ |
| Normalization | QK-norm | QK-norm |
| Dropout | $0.1$ | $0.1$ |
| Output clamp | Clamp of $\mathrm{sinh}$ input to $\pm 20$ during re-scaling | Clamp of $\mathrm{sinh}$ input to $\pm 20$ during re-scaling |
| Quantile levels $K$ | $99$ | $99$ |
| Sequence layout | Sequence layout | Sequence layout |
| Context length $L_{\text{ctx}}$ | $2{,}048$ | $8{,}192$ |
| Prediction horizon $L_{\text{pred}}$ | $320$ | $512$ |
| Input / output patch size | $32$ / $32$ | $32$ / $32$ |
| Input / output tokens | $64$ / $10$ | $256$ / $16$ |
| Streamed context length (tested) | $32$ M steps | $32$ M steps |
| Objective | Objective | Objective |
| Loss | Quantile loss with soft sample-impact capping | Quantile loss with soft sample-impact capping |
| Quantile levels $K$ | $99$ (equidistant in $(0,1)$ ) | $99$ (equidistant in $(0,1)$ ) | 

## Appendix F Pre-training corpus 
The univariate data sources of our pre-training corpora are inherited from
TiRex and TiRex-1.1 ( Auer et al., 2025b ) . We reproduce the description here for
self-containedness and to make the boundary between the inherited univariate
sources and the multivariate extension introduced in Section 3.4 explicit. In contrast to TiRex, we do not apply the TSMixup
augmentation of Ansari et al. (2024) : its role as a univariate mixing
prior is subsumed by our coupling mechanism ( Section 3.4 ), which both
generates and mixes series under a richer set of cross-variate structures. 

The univariate corpus comprises three components: 

1. Chronos training data ( $\sim\!30$  M series). We use the
public training collection assembled by Ansari et al. (2024) as
a source of real-world univariate time series drawn from heterogeneous
domains. Series are $z$ -score normalized per sample and used directly,
without TSMixup-style convex combination at this stage. 

2. Synthetic Gaussian-process series ( $\sim\!15$  M). We adopt the GP-based synthetic data pipeline of TiRex ( Auer et al., 2025b ) verbatim, which itself is an extension of
KernelSynth ( Ansari et al., 2024 ) : each series is drawn from a
zero-mean Gaussian process whose kernel is randomly composed from a fixed
bank under $\{+,\times\}$ . We refer to Auer et al. (2025b) for the
full specification. 

3. GIFT-Eval pre-training subset ( $\sim\!2.5$  M). A subset of the pre-training corpus released alongside
GIFT-Eval ( Aksu et al., 2024 ) ; concrete dataset filtering is
handled per evaluation benchmark as described below. 

#### Sampling protocol. 
At each training step a sample is drawn from this pool such that the Chronos component and the synthetic GP component are sampled with equal per-series probability, following the original TiRex pipeline.
We additionally mix in, at a fixed rate of $1\%$ , synthetic trajectories generated from dysts ( Gilpin, 2021 ) to
expose the model to deterministic chaotic dynamics. The corresponding dysts evaluation split used in Section 4 is strictly
held out and not used for training.
To form a multivariate training instance,
we draw $V\sim\mathcal{U}\{1,\dots,12\}$ univariate series from this pool
and pass them through the coupling mechanism of Section 3.4 , which
imposes cross-variate dependencies on the otherwise independently sampled
series; dysts trajectories are exempt from this stage and enter the
batch as standalone univariate samples. The coupling mechanism thereby
both lifts the univariate marginal to a multivariate distribution and
replaces the role of TSMixup as a univariate mixing prior. 

#### Per-benchmark zero-leakage corpora. 
To ensure a strictly zero-shot evaluation, we pre-train two separate model checkpoints, one for each benchmark used in Section 4 : for the GIFT-Eval ( Aksu et al., 2024 ) and fev-bench ( Shchur et al., 2025 ) evaluations, we remove from the training corpus any dataset overlapping with the corresponding evaluation benchmark, following each benchmark’s own leakage rules. Two datasets requiring particular attention are chronos_datasets/solar and chronos_datasets/solar_1h . Following the approach of TiRex 1.0, these solar datasets do not constitute leakage for fev-bench, as we train at 5-minute and 1-hour resolutions while the benchmark evaluates at weekly and daily frequencies. For the GIFT-Eval checkpoint, we remove the leaking Alabama subsets of the solar datasets from the training data. The two training corpora therefore differ in their concrete dataset composition, while the sampling protocol described above is applied identically in both cases. Reported scores for each benchmark are produced by the checkpoint trained on the corpus from which that benchmark’s data has been excluded. For the matched-corpus comparison in Section B.2 , we additionally train a third checkpoint whose corpus extends the GIFT-Eval zero-shot corpus with the GIFT-Eval train splits while the test splits remain excluded. 

Table 12 : Training datasets — Salesforce/lotsa_data . 
| Dataset | TiRex-2-fev | TiRex-2-GIFT-Eval |
|---|---|---|
| lotsa_data/BEIJING_SUBWAY_30MIN | ✓ | ✓ |
| lotsa_data/HZMETRO | ✓ | ✓ |
| lotsa_data/LOS_LOOP | ✓ | ✓ |
| lotsa_data/PEMS03 | ✓ | ✓ |
| lotsa_data/PEMS04 | ✓ | ✓ |
| lotsa_data/PEMS07 | ✓ | ✓ |
| lotsa_data/PEMS08 | ✓ | ✓ |
| lotsa_data/PEMS_BAY | ✓ | ✓ |
| lotsa_data/Q-TRAFFIC | ✓ | ✓ |
| lotsa_data/SHMETRO | ✓ | ✓ |
| lotsa_data/azure_vm_traces_2017 | ✓ | — |
| lotsa_data/bdg-2_bear | ✓ | — |
| lotsa_data/bdg-2_fox | ✓ | — |
| lotsa_data/bdg-2_panther | ✓ | — |
| lotsa_data/bdg-2_rat | ✓ | — |
| lotsa_data/beijing_air_quality | ✓ | ✓ |
| lotsa_data/borealis | ✓ | ✓ |
| lotsa_data/borg_cluster_data_2011 | ✓ | — |
| lotsa_data/buildings_900k | ✓ | ✓ |
| lotsa_data/bull | — | ✓ |
| lotsa_data/cdc_fluview_ilinet | ✓ | ✓ |
| lotsa_data/cdc_fluview_who_nrevss | ✓ | ✓ |
| lotsa_data/china_air_quality | ✓ | ✓ |
| lotsa_data/cockatoo | — | ✓ |
| lotsa_data/covid19_energy | — | ✓ |
| lotsa_data/covid_mobility | — | ✓ |
| lotsa_data/elf | — | ✓ |
| lotsa_data/extended_web_traffic_with_missing | — | ✓ |
| lotsa_data/favorita_sales | ✓ | ✓ |
| lotsa_data/favorita_transactions | — | ✓ |
| lotsa_data/gfc12_load | — | ✓ |
| lotsa_data/gfc14_load | — | ✓ |
| lotsa_data/gfc17_load | — | ✓ |
| lotsa_data/godaddy | ✓ | ✓ |
| lotsa_data/hog | — | ✓ |
| lotsa_data/ideal | ✓ | ✓ |
| lotsa_data/kaggle_web_traffic_weekly | ✓ | ✓ |
| lotsa_data/kdd2022 | — | ✓ |
| lotsa_data/largest_2017 | ✓ | ✓ |
| lotsa_data/largest_2018 | ✓ | ✓ |
| lotsa_data/largest_2019 | ✓ | ✓ |
| lotsa_data/largest_2020 | ✓ | ✓ |
| lotsa_data/largest_2021 | ✓ | ✓ |
| lotsa_data/lcl | ✓ | — |
| lotsa_data/london_smart_meters_with_missing | — | ✓ |
| lotsa_data/monash_m3_other | — | ✓ |
| lotsa_data/oikolab_weather | — | ✓ |
| lotsa_data/pdb | — | ✓ |
| lotsa_data/pedestrian_counts | — | ✓ |
| lotsa_data/project_tycho | — | ✓ |
| lotsa_data/residential_load_power | ✓ | ✓ |
| lotsa_data/residential_pv_power | ✓ | ✓ |
| lotsa_data/sceaux | ✓ | ✓ |
| lotsa_data/smart | ✓ | ✓ |
| lotsa_data/solar_power | ✓ | ✓ |
| lotsa_data/spain | — | ✓ |
| lotsa_data/subseasonal | ✓ | ✓ |
| lotsa_data/subseasonal_precip | ✓ | ✓ |
| lotsa_data/sunspot_with_missing | — | ✓ |
| lotsa_data/tourism_monthly | — | ✓ |
| lotsa_data/vehicle_trips_with_missing | — | ✓ |
| lotsa_data/wiki-rolling_nips | — | ✓ |
| lotsa_data/wind_power | ✓ | ✓ | 
Table 13 : Training datasets — autogluon/chronos_datasets . 
| Dataset | TiRex-2-fev | TiRex-2-GIFT-Eval |
|---|---|---|
| chronos_datasets_extra/brazilian_cities_temperature | ✓ | ✓ |
| chronos_datasets/dominick | — | ✓ |
| chronos_datasets/electricity_15min | ✓ | — |
| chronos_datasets/exchange_rate | — | ✓ |
| chronos_datasets/m4_daily | ✓ | — |
| chronos_datasets/m4_hourly | ✓ | — |
| chronos_datasets/m4_monthly | ✓ | — |
| chronos_datasets/m4_weekly | ✓ | — |
| chronos_datasets/mexico_city_bikes | ✓ | ✓ |
| chronos_datasets/monash_australian_electricity | — | ✓ |
| chronos_datasets/monash_cif_2016 | — | ✓ |
| chronos_datasets/monash_electricity_hourly | ✓ | — |
| chronos_datasets/monash_electricity_weekly | ✓ | — |
| chronos_datasets/monash_fred_md | — | ✓ |
| chronos_datasets/monash_kdd_cup_2018 | ✓ | — |
| chronos_datasets/monash_london_smart_meters | ✓ | ✓ |
| chronos_datasets/monash_m1_monthly | — | ✓ |
| chronos_datasets/monash_m1_quarterly | — | ✓ |
| chronos_datasets/monash_m1_yearly | — | ✓ |
| chronos_datasets/monash_m3_monthly | — | ✓ |
| chronos_datasets/monash_m3_quarterly | — | ✓ |
| chronos_datasets/monash_m3_yearly | — | ✓ |
| chronos_datasets/monash_nn5_weekly | — | ✓ |
| chronos_datasets/monash_pedestrian_counts | ✓ | ✓ |
| chronos_datasets/monash_rideshare | ✓ | ✓ |
| chronos_datasets/monash_temperature_rain | ✓ | — |
| chronos_datasets/monash_tourism_quarterly | — | ✓ |
| chronos_datasets/monash_tourism_yearly | — | ✓ |
| chronos_datasets/monash_traffic | — | ✓ |
| chronos_datasets/monash_weather | — | ✓ |
| chronos_datasets/nn5 | — | ✓ |
| chronos_datasets/solar | ✓ | ✓ |
| chronos_datasets/solar_1h | ✓ | ✓ |
| chronos_datasets_extra/spanish_energy_and_weather | ✓ | ✓ |
| chronos_datasets/taxi_1h | ✓ | ✓ |
| chronos_datasets/taxi_30min | ✓ | ✓ |
| chronos_datasets/uber_tlc_daily | ✓ | ✓ |
| chronos_datasets/uber_tlc_hourly | ✓ | ✓ |
| chronos_datasets/ushcn_daily | ✓ | ✓ |
| chronos_datasets/weatherbench_daily | ✓ | ✓ |
| chronos_datasets/weatherbench_hourly_* (11 vars) | ✓ | ✓ |
| chronos_datasets/weatherbench_weekly | ✓ | ✓ |
| chronos_datasets/wiki_daily_100k | ✓ | ✓ |
| chronos_datasets/wind_farms_daily | ✓ | ✓ |
| chronos_datasets/wind_farms_hourly | ✓ | ✓ | 

## Appendix G Synthetic multivariate coupling: background and design 
This appendix provides the conceptual background for the synthetic
coupling pipeline introduced in Section 3.4 . We specify the
phenomena the pipeline is designed to cover during training of
TiRex-2, the rationale for their inclusion, and the design
principles underlying the construction. 

#### Motivation. 
Real multivariate time series rarely arise from a single generative
process. They typically combine several qualitatively distinct sources
of cross-variate structure: shared unobserved drivers, lagged
dependencies, deterministic functional relationships between variates,
and joint stochastic trends. Observational pipelines superimpose
further structure (irregular sampling, partial observability, sensor
dropouts, quantisation, and asynchronous updates) that is generally
inseparable from the underlying signal. A foundation model intended
for zero-shot generalisation across domains must therefore handle all
of these regimes simultaneously, since the dominant regime is
typically unknown a priori and may vary within a single dataset. 

Curated multivariate corpora are insufficient to enforce this breadth,
whereas large univariate corpora are abundant. We therefore construct
multivariate training examples on the fly from the univariate pool by
sampling from a broad menu of cross-variate dependency types, combined
with a rich set of observational artefacts. The pipeline is not
intended to replicate any specific real-world dataset; rather, it
ensures that no single inductive bias dominates, so that shared latent
factors, lagged causal influence, deterministic covariate
relationships, and common stochastic trends are each represented with
non-negligible probability in the training distribution. 

#### Design principles. 
The pipeline is governed by three principles. Coverage : the
training distribution spans qualitatively distinct dependency types,
including indirect (latent-factor) structure, directed lagged
causation, and direct pointwise functional relationships. Compositionality : each stage is independently randomised per
example, yielding a combinatorial enlargement of the effective
training distribution relative to any enumeration of fixed scenarios. Observational realism : the data presented to TiRex-2
reflects the structural artefacts encountered in applied forecasting,
which frequently account for the gap between benchmark and deployment
performance. 

#### Pipeline overview. 
The pipeline comprises three stages, each randomised per example. The
first stage diversifies the marginal behaviour of individual
univariate series (amplitude profile, dynamic range, and the
presence and shape of localised events) so that the joint structure
imposed in subsequent stages is not confounded with marginal
variability. The second stage introduces cross-variate dependencies
by sampling from a collection of coupling mechanisms, each targeting
a distinct region of dependency space. The third stage applies a
sequence of randomised observational transforms. The mechanism within
each stage is itself sampled, so that the joint distribution over
training examples is induced by a procedural prior rather than by a
single parametric model. 

#### Coverage of dependency phenomena. 
The coupling mechanisms in the second stage are selected to span
complementary forms of multivariate structure. Each constitutes a
stylised representative of a class of phenomena; the equations from Section 3.4 are restated below to fix notation. 

Indirect coupling through linear mixing, 

$\bm{x}_{t}\;=\;\bm{A}\,\bm{u}_{t},$ 
captures the case in which observed series arise as combinations of
a smaller number of underlying drivers. The induced correlation
structure varies continuously with the spectrum of $\bm{A}$ ,
ranging from near-independence to near-collinearity. We sample from
several qualitatively distinct spectral regimes to avoid implicit
specialisation to any particular effective rank or condition number. 

Directed, lagged influence is represented by structural causal
models over a randomly sampled directed acyclic graph. In the linear
case, 

$x_{f,t}\;=\;\sum_{i\in\mathrm{pa}(f)}\alpha_{if}\,u_{i,\,t-\tau_{if}}\;+\;\varepsilon_{f,t},$ 
this class introduces dependencies that instantaneous mixing cannot
produce, in particular a temporal asymmetry between cause and effect.
The nonlinear extension, 

$x_{f,t}\;=\;h\!\bigl(u_{k,\,t-\tau_{k}}\bigr)\,\sum_{i\in\mathrm{pa}(f)}g_{if}\!\bigl(u_{i,\,t-\tau_{if}}\bigr),$ 
adds a multiplicative modulation component, which serves as a
proxy for threshold-driven and regime-switching dynamics. Such
dynamics are characteristic of gated systems and of many physical and
economic processes in which one variable controls the activity of
another. The pipeline does not commit to a parametric form for the
modulating function $h$ or the edge-level nonlinearities $g_{if}$ . 

Common stochastic trends are represented by a cointegration
mechanism, 

$\bm{x}_{t}\;=\;\bm{\Lambda}\,\bm{s}_{t}\;+\;\bm{\xi}_{t},$ 
with non-stationary shared drivers $\bm{s}$ and stationary
deviations $\bm{\xi}$ . The relevant phenomenon is that
individual series may drift without bound while specific linear
combinations remain stationary, a regime that is poorly approximated
by either linear mixing or SCM-style coupling. 

Direct functional coupling, 

$x_{f,t}\;=\;\phi_{f}\!\bigl(u_{0,t}\bigr)+\varepsilon_{f,t},$ 
represents the opposite extreme: a covariate is a deterministic
transformation of the target up to additive noise. This regime
corresponds to calendar features, derived quantities, and sensors
that observe a common underlying signal through distinct
nonlinearities, and is the most informative for the forecasting
target. It complements the indirect dependency classes by exposing
the model to covariates carrying near-deterministic information,
which is the regime the asymmetric variate mixer is designed to
exploit. 

The identity and univariate pass-through case, 

$x_{f,t}\;=\;u_{f,t},$ 
is included explicitly to preserve univariate forecasting performance.
In its absence, exposure to coupled data biases the model toward
assuming cross-variate structure even when none is present, which is
particularly detrimental in univariate mode, where the variate mixer
is bypassed. 

#### Observational layer. 
The third stage addresses the empirical observation that the gap
between a well-specified generative process and the observed data is
frequently dominated by observational artefacts. Variates may be
reordered arbitrarily across datasets, sampled asynchronously, missing
in contiguous blocks (due to joint blackouts or independent sensor
faults), observed only up to the forecast origin rather than over the
full horizon $O$ , or discretised in value or time. Each of these
artefacts must be handled by a deployed forecasting model and is
absent from clean synthetic data. The observational layer is therefore
treated as a first-class component of the pipeline. The artefact
families it covers (variate permutation, smooth time warping, patch
masking generalising the contiguous-patch scheme of
TiRex ( Auer et al., 2025b ) , partial future observability for a
random subset of future covariates, and value- and
time-discretisation) were selected on the basis of artefact patterns
prevalent in applied forecasting. Partial future observability
prevents TiRex-2 from becoming dependent on the future-covariate
channel being fully populated, training it to exploit such
information when available without conditioning on its presence. 

## Appendix H Evaluation Metrics 
We assess both point and probabilistic forecast accuracy. Point accuracy is
measured with the Mean Absolute Scaled Error (MASE) on both fev-bench and
GIFT-Eval. Probabilistic accuracy is measured with the Continuous Ranked
Probability Score (CRPS) on GIFT-Eval and with the Scaled Quantile Loss (SQL)
on fev-bench, following the protocol of each
benchmark ( Aksu et al., 2024 ; Shchur et al., 2025 ) . All metrics are
computed per target series over the forecast horizon and then aggregated
according to the respective benchmark protocol. 

Throughout, let $y_{t}$ denote the observed value and $\hat{y}_{t}$ the point
forecast at time step $t$ , and let $\hat{y}^{(q)}_{t}$ denote the predicted
$q$ -quantile for $q\in\mathcal{Q}=\{0.1,0.2,\dots,0.9\}$ . Forecasts span the
horizon $t=T+1,\dots,T+O$ , and $s$ is the seasonal period implied by the data
frequency. We denote the historical seasonal-naive error by 

$a\;=\;\frac{1}{T-s}\sum_{t=s+1}^{T}\bigl|y_{t}-y_{t-s}\bigr|$ 

and the quantile (pinball) loss at level $q$ by 

$\rho_{q}\!\left(y_{t},\hat{y}^{(q)}_{t}\right)\;=\;q\,\bigl(y_{t}-\hat{y}^{(q)}_{t}\bigr)_{+}+(1-q)\,\bigl(\hat{y}^{(q)}_{t}-y_{t}\bigr)_{+},\qquad(z)_{+}=\max(z,0).$ 

#### Mean Absolute Scaled Error (MASE). 
MASE scales the mean absolute forecast error by the in-sample seasonal-naive
error $a$ , yielding a scale-free point metric: 

$\mathrm{MASE}\;=\;\frac{1}{O\,a}\sum_{t=T+1}^{T+O}\bigl|y_{t}-\hat{y}_{t}\bigr|.$ 

#### Continuous Ranked Probability Score (CRPS). 
CRPS measures the squared distance between the predictive CDF $F_{t}$ and the
observation, 

$\mathrm{CRPS}\;=\;\frac{1}{O}\sum_{t=T+1}^{T+O}\int_{-\infty}^{\infty}\bigl(F_{t}(u)-\mathbf{1}\{y_{t}\leq u\}\bigr)^{2}\,\mathrm{d}u,$ 
which we approximate by the mean weighted quantile loss over
$\mathcal{Q}$ ( Aksu et al., 2024 ) : 

$\mathrm{CRPS}\;\approx\;\frac{1}{|\mathcal{Q}|}\sum_{q\in\mathcal{Q}}\frac{2\sum_{t=T+1}^{T+O}\rho_{q}\!\left(y_{t},\hat{y}^{(q)}_{t}\right)}{\sum_{t=T+1}^{T+O}\bigl|y_{t}\bigr|}.$ 

#### Scaled Quantile Loss (SQL). 
SQL is the probabilistic analogue of MASE: it aggregates the quantile loss over
$\mathcal{Q}$ and normalizes by the seasonal-naive error $a$ rather than by
$\sum_{t}|y_{t}|$ , keeping the metric scale-free ( Shchur et al., 2025 ) : 

$\mathrm{SQL}\;=\;\frac{2}{O\,a}\sum_{t=T+1}^{T+O}\sum_{q\in\mathcal{Q}}\rho_{q}\!\left(y_{t},\hat{y}^{(q)}_{t}\right).$ 

#### Aggregation across tasks. 
On fev-bench we aggregate per-task performance into two complementary
marginal statistics, following Shchur et al. (2025) . Let $E_{rj}$ 
denote the error (SQL) of model $j$ on task $r$ , over $R$ tasks and $M$ models. 

The average win rate $W_{j}$ is the probability that model $j$ achieves a
lower error than another randomly chosen model $k\neq j$ on a randomly chosen
task, with ties counted as half a win: 

$W_{j}\;=\;\frac{1}{R\,(M-1)}\sum_{r=1}^{R}\sum_{\begin{subarray}{c}k=1\\ k\neq j\end{subarray}}^{M}\Bigl[\mathbf{1}(E_{rj} 
ranging from $0$ (worst) to $1$ (best). 

The skill score $S_{j}$ quantifies the average relative error reduction of
model $j$ against a fixed baseline $\beta$ (Seasonal Naive), aggregated as a
geometric mean of per-task error ratios: 

$S_{j}\;=\;1-\sqrt[R]{\prod_{r=1}^{R}\operatorname{clip}\!\left(\frac{E_{rj}}{E_{r\beta}};\,\ell,\,u\right)},\qquad\operatorname{clip}(x;\ell,u)=\max(\ell,\min(x,u)),$ 
with clipping bounds $\ell=10^{-2}$ , $u=10^{2}$ to bound the influence of
extreme ratios. Positive values indicate better-than-baseline performance. 

## Appendix I Code and model checkpoints 
The code repository for the model is hosted on GitHub: https://github.com/NX-AI/tirex-2 .
The pretrained checkpoints are available on Hugging Face
( https://huggingface.co/NX-AI/TiRex-2 ), one per training corpus of Appendix F : 

• GIFT-Eval, zero-shot ( NX-AI/TiRex-2-gifteval-zs ):
excludes any overlap with the GIFT-Eval pretraining and evaluation
datasets from pretraining. Used for the GIFT-Eval results of Section 4 . 

• GIFT-Eval, matched corpus ( NX-AI/TiRex-2-gifteval-pretrain ):
adds the GIFT-Eval pretraining collection to the zero-shot corpus. Used
for the comparison with Chronos-2 in Section B.2 . 

• fev-bench, zero-shot ( NX-AI/TiRex-2-fevbench ):
excludes all fev-bench evaluation datasets from pretraining, following
the same approach as for GIFT-Eval. Used for all fev-bench results.