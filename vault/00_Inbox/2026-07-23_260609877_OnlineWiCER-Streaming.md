---
confidence: low
created: 2026-07-23
ingested_at: '2026-07-24'
ingested_hash: 676c612833505afd65a2594ab4bfdeadb09ab2d9
source: file:2606.09877_OnlineWiCER-Streaming.pdf
status: draft
tags:
- type/file-capture
- type/pdf
type: file-capture
wiki_status: ingested
---

# 2606.09877_OnlineWiCER-Streaming

> Nguồn (file): 2606.09877_OnlineWiCER-Streaming.pdf

## Trang 1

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

## Trang 2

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

## Trang 3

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
2023] and financial instruction tuning [Zhang et al., 2023, Yang et al., 2023]. LLM embeddings from
the Llama family predict cross-sectional returns, outperforming word-embedding baselines [Chen
et al., 2022]; decoder LLMs with lightweight classification heads prove superior to encoder models for
large stock universes [Guo and Hauptmann, 2024]. Temporal validity is a growing concern: He et al.
[2025] demonstrate that standard pretrained LLMs encode future information, motivating our strict
temporal train/test split (§6). Li et al. [2024] score news along five axes—including event significance
and price-impact duration—via an LLM-based denoised encoder; Wang et al. [2024b] iteratively
filter and align news with time-series fluctuations via LLM reflection, a loop structurally analogous
to our streaming pinning cycle. Conversely, Tan et al. [2024] show that naive LLM substitution for
time-series forecasting does not improve performance—underscoring our design choice of using
the LLM only for text materiality scoring, not for price dynamics. We leverage NLP signal not for
trading but forknowledge curation—predicting which news items will cause abnormal volatility and
therefore warrant wiki inclusion. Rather than using a separate encoder model for classification, we
train a lightweight classification head on top of the same frozen LLM used for wiki compilation,
yielding a unified single-model architecture.
Formal quantitative models of volatility.V olatility has a foundational role in quantitative finance
that motivates using it as a materiality signal. Engle [1982] established that return variance is
time-varying and autoforecastable (ARCH models; Nobel Prize in Economics 2003); Bollerslev
[1986] generalized this to GARCH, now the standard engine for derivatives pricing and market-risk
management. Black and Scholes [1973] showed that volatility is the sole unobservable input in options
pricing—making its prediction directly monetizable—and stochastic volatility models [Heston, 1993]
extend this to a latent variance process, further amplifying demand for accurate forecasts. The realized
volatility framework [Andersen and Bollerslev, 1998, Barndorff-Nielsen and Shephard, 2002] grounds
volatility estimation in model-free measures computed from high-frequency OHLCV price data;
this is precisely how we compute 5-day forward realized volatility from Yahoo Finance data. Corsi
[2009] proposes the HAR model, capturing the multi-scale (daily, weekly, monthly) persistence of
realized volatility; ML models substantially outperform HAR for this task [Christensen et al., 2023],
motivating our classification head over autoregressive baselines. Our abnormal volatility ratio (A VR,
Eq. 1) inherits this realized-volatility foundation and applies cross-sectional normalization to isolate
firm-specific information events from market-wide moves, connecting the high-frequency estimation
literature [Boudoukh et al., 2019] to our knowledge-curation application.
News-driven volatility prediction.A growing literature establishes that news text predicts stock
volatilitymore reliably than price direction. Atkins et al. [2018] directly demonstrate 56% accuracy
for volatility prediction vs. 49% (chance) for price direction from financial news. Glasserman and
Mamaysky [2019] show thatunusualnews content—measured by information-theoretic divergence—
forecasts elevated firm-specific and aggregate volatility months ahead. Manela and Moreira [2017]
construct a text-based volatility index (NVIX) from Wall Street Journal front pages spanning 1890–
2009. Bodilsen and Lunde [2025] augment HAR models with news sentiment, achieving large
improvements at multi-day horizons. Xing et al. [2019] propose a sentiment-aware volatility model
using variational Bayes. At the macro level, Baker et al. [2016] build news-based policy uncertainty
indices that predict market volatility, and Bybee et al. [2024] analyze 800K WSJ articles via topic
modeling to forecast business cycles and market dynamics. Boudoukh et al. [2019] decompose
firm-specific news into fundamental vs. non-fundamental categories, finding that fundamental news
explains nearly half of overnight idiosyncratic realized volatility—directly motivating the materiality-
3

## Trang 4

filtering design we adopt. On the forecasting side, ML models significantly outperform the HAR
family for realized volatility [Christensen et al., 2023], and cross-sectional pooling of stock data
further improves neural forecasts [Zhang et al., 2024]; our cross-sectional abnormal volatility defini-
tion (Eq. 1) exploits the same cross-sectional structure. Our work nonetheless differs from volatility
forecasting: we use abnormal volatility as apinning signalfor knowledge curation, not as a trading
target.
Volatility as an information signal.The SEC defines information as “material” if a reasonable
investor would consider it important. Empirically, abnormal stock volatility is a robust proxy for
information relevance [Khan et al., 2016, Grewal et al., 2021]: events that cause a stock to move
significantly more than the market indicate the arrival of firm-specific information. Text-derived
risk indices also move markets at the macro level: Hassan et al. [2019] measure firm-level political
risk from earnings call transcripts, showing idiosyncratic text signals cause measurable investment
retrenchment; Caldara and Iacoviello [2022] causally link a newspaper-derived geopolitical risk index
to VIX spikes. Most closely related to our volatility scorer, Zhao et al. [2025] train a classification
head on frozen LLM representations of 10-K filings to predict firm-specific idiosyncratic volatility,
while Cao et al. [2024] jointly forecast volatility and Value-at-Risk from multimodal earnings call
signals (text, audio, and time series). We extend these ideas to thedaily news stream: our scorer
operates in real time at news arrival, targeting abnormal volatility relative to the cross-sectional
market average, and feeds this signal into a streaming knowledge-curation system rather than a
trading model. We adopt an abnormal volatility definition: a news item is a high-volatility event
for entity k if it is associated withabnormal realized volatilityrelative to the cross-sectional market
average over the subsequent 5 trading days. This direction-agnostic definition captures both positive
and negative surprises while filtering out broad market moves.
Online learning and caching.The experts problem [Cesa-Bianchi and Lugosi, 2006, Hazan,
2016] provides regret bounds for sequential decision-making. Competitive analysis of paging
algorithms [Fiat et al., 1991] and weighted paging with predictions [Bansal et al., 2012] inform our
pin eviction strategy. Online WiCER’s pin management reduces to a weighted paging problem with
learned predictions. In the LLM memory literature, Wang et al. [2024a] address lifelong knowledge
editing via a dual-memory scheme (main parametric memory + side memory for new edits, with a
learned router) that resolves the reliability–generalization–locality tension; our wiki plays the role of
the side memory, with volatility scoring acting as the router that decides what enters it.
CEGAR extensions.Lazy abstraction [Henzinger et al., 2002, McMillan, 2006] refines abstractions
incrementally rather than globally. Our predictive CEGAR extends this: rather than waiting for a
counterexample (failed QA probe), wepredictlikely counterexamples from the news stream and
preemptively refine.
Streaming QA and temporal knowledge.StreamingQA [Liska et al., 2022] and RealTimeQA [Ka-
sai et al., 2023] benchmark models on temporally evolving knowledge. Choi et al. [2025] introduce
FinAgentBench, a benchmark specifically for agentic retrieval in financial QA, which provides an
evaluation framework directly applicable to assessing our wiki’s downstream utility. These works
focus onevaluatingtemporal knowledge; we focus onmaintainingit proactively within a compiled
wiki.
3 Problem Formulation
We consider a discrete-time setting t= 1,2, . . . , Twith a universe of K entities (e.g., companies,
Wikipedia articles, or any other knowledge-bearing units). At each time step:
1. A batch of news articlesN t ={n 1, . . . , n|Nt|}arrives.
2. A set of queriesQ t ={q 1, . . . , q|Qt|}is posed against the wiki.
3. The wikiW t serves answers using its pre-filled KV cache.
Wiki budget.The wiki Wt has a total token budget B. Of this, a fraction Bpin is reserved for
dynamically pinned facts; the remainderB−B pin holds the base compiled wiki.
4

## Trang 5

Materiality signal.The framework requires amateriality signal ϕt(k, n)∈[0,1] that scores the
informational importance of news article n for entity k at time t. The theory holds for any bounded
signal; the algorithm instantiates ϕt as a trained predictor of this signal. Pinning decisions at step
t use the predicted ˆϕt rather than the true ϕt, and the regret bound absorbs the prediction error
ε=E[|ϕ t − ˆϕt|](Theorem 5.1).
Instantiation (this work).We instantiate ϕt as theabnormal volatility indicator: for entity k and
article n arriving at time t, define forward realized volatility RVk,t =std(r k,t+1, . . . , rk,t+5) and
cross-sectional average RVt = 1
K
PK
k=1 RVk,t. The abnormal volatility ratio and indicator are:
A VR(k, t) =RVk,t
RVt
,V(k, n) =1[A VR(k, t)>2](1)
This definition is direction-agnostic (capturing both positive and negative surprises) and market-
relative (filtering out broad moves that affect all stocks equally).
Other instantiations.The same framework accommodates any materiality signal, including earnings
surprise, credit-spread widening, sentiment shift, or regulatory-attention scores. Empirical validation
of alternative ϕt instantiations is left to future work; the regret bound and algorithmic structure are
signal-agnostic.
Pins.A pin is a tuple (f, k, t, s): a fact f extracted from news, associated with entityk, timestamped
att, with materiality scores= ˆϕt(k, n)∈[0,1]. Each pin consumes|f|tokens fromB pin.
Query set decomposition.At each step the query set Qt has two components with different origins
and evaluation roles:
Qt =Q bg
t|{z}
standing queries
∪Q vol
t|{z}
event-driven queries
(2)
Qbg
t containsstandinganalyst questions—slow-changing portfolio-level queries (e.g., credit-risk
profiles, sector comparisons) that are relevant regardless of today’s news. These are set at initialisation
and refreshed at coarse intervals; their gold answers come from the accumulated corpus up to time t.
Qvol
t containsevent-drivenquestions generated at time t from the newly pinned facts ∆Pt via the
QUERYGENsubroutine (§4.6): for each pinned fact (f, k), the LLM generates one specific question
whose gold answer is the fact f itself. Because Qvol
t is produced after pinning completes, pinning
decisions at steptstill cannot observeQ vol
t —the causal constraint of the online setting is preserved.
Quality metric.Let Q(Wt, q)∈[0,1] denote the quality of wiki Wt on query q. The specific
instantiation of Q is domain-dependent; the theory holds for any bounded quality function. Define
theoffline oraclewiki W ∗
t as the wiki compiled with perfect foresight of which documents are
high-materiality events (i.e., ϕt(k, n) = 1). The cumulative regret decomposes naturally over the two
query populations:
Regret(T) =
TX
t=1
X
q∈Qbg
t

Q(W ∗
t , q)− Q(Wt, q)

| {z }
standing-query regret
+
TX
t=1
X
q∈Qvol
t

Q(W ∗
t , q)− Q(Wt, q)

| {z }
event-query regret
(3)
Standing-query regret measures how well the base wiki answers persistent questions; event-query
regret measures how well the pin layer answers questions about the events it just pinned.
The role of queries.Queries play two distinct roles in Online WiCER that are important to separate.
First, they are themeasurement instrumentin the theoretical analysis: Q(Wt, q)defines what “wiki
quality” means, and the regret in Equation (3) is the sum of per-query quality gaps. Second, they are
thedownstream consumerof the compiled wiki at inference time (Algorithm 1, final step).
Crucially, queries donotdrive the pinning decisions. At step t, the news batch Nt arrives and
pinning decisions must be madebefore Qt is observed—this is the defining constraint of the online
setting. The algorithm therefore cannot condition on queries when deciding what to pin. Instead,
it uses a predictedmateriality signal ˆϕt as a proxy for query relevance, under the assumption that
5

## Trang 6

Algorithm 1Online WiCER
Require:Entity setE, initial corpusD 0, budgetB, thresholdτ, decayλ, recompile periodT r
1:W 0 ←BATCHWICER(D 0, B)
2:P 0 ← ∅{Active pin set}
3:queue←PriorityQueue()
4:fort= 1,2, . . . , Tdo
5:Receive news batchN t
6:forn∈ N t do
7:C n ←EXTRACTFACTS(n){Candidate facts 1}
8:forc∈C n do
9:s c ← ˆ∆Rθ(c| Pt−1){§4.2,4.3}
10:ifs c ≥τthen
11:queue.push(c, s c, t)
12:end if
13:end for
14:end for
15:P t ←PINSELECT(P t−1,queue, Bpin, λ, t){§4.4}
16:∆P t ← Pt \ Pt−1 {Newly pinned facts this step}
17:W t ←INCREMENTALCOMPILE(W t−1,∆P t)
18:iftmodT r = 0then
19:W t ←BATCHWICER(D 0 ∪ Drecent, B,pins=P t)
20:end if
21:Q vol
t ←QUERYGEN(∆P t){Event-driven queries (§4.6)}
22:Q t ←Q bg
t ∪Q vol
t {Standing queries merged with event-driven}
23:Serve eachq∈Q t againstW t
24:end for
high-materiality facts are the facts analysts will subsequently query about. This substitution is the
central modelling choice of Online WiCER: it converts an intractable query-conditioned pinning
problem into a tractable prediction problem, at the cost of a prediction error term ε=E[|ϕ t − ˆϕt|] in
the regret bound (Theorem 5.1). In this work ˆϕt is instantiated as an abnormal volatility predictor;
the framework is agnostic to this choice.
We partially close this gap by making Qvol
t endogenous: the same high-volatility facts that are pinned
generate specific questions about those events (§4.6). The full decomposition Qt =Q bg
t ∪Q vol
t is
defined in Equation (2).
Objective.Design an online algorithm that minimizes Regret(T) subject to the token budget
constraint |Wt| ≤Bfor all t, using only information available at the time each pinning decision is
made.
4 Algorithm: Online WiCER
4.1 Main Loop
Algorithm 1 presents the Online WiCER procedure. The algorithm maintains a wikiWt and a priority
queue of active pins Pt. At each time step, it processes incoming news, scores candidate facts for
volatility impact, selects pins under the budget, and incrementally updates the wiki. Periodically, a
full WiCER recompilation integrates pinned facts into the base wiki.
4.2 Materiality Scoring
The algorithm requires a predicted materiality score ˆϕt(k, n)∈[0,1] for each incoming document.
The framework is agnostic to how this score is produced; the only requirement is that it is bounded
1In our implementation, EXTRACTFACTScalls the LLM once per article to extract the key fact as a single sentence; raw
headlines may be substituted for speed.
6

## Trang 7

and observable at pinning time. We describe the architecture used in the finance instantiation (§6.1);
the Wikipedia instantiation (§6.2) uses the AER signal in place of the scoring network.
Finance instantiation: unified frozen-backbone architecture.We employ aunifiedscoring
architecture built on a single frozen Llama 3.1 8B model, with two inference paths that are fused into
a final materiality score.
LLM zero-shot scorer.Given a news article n and entity k, prompt the LLM generatively to
produce a probability estimate that the article will cause abnormal 5-day realized volatility (exceeding
2× the cross-sectional market average). The exact prompt is reproduced verbatim in Appendix B for
full reproducibility. This yields szs(k, n)∈[0,1] . The zero-shot path requires no training data and
generalizes to novel event types.
Classification head (linear probe).We attach a lightweight classification head (linear projection
+ sigmoid) to the last hidden state of the frozen Llama 3.1 8B backbone. The head is trained
on historical (news, volatility label) pairs with binary cross-entropy loss, producing probability
estimates shead(k, n)∈[0,1] . Only the head parameters are trained; the backbone weights are never
updated—not even a single gradient step propagates into the LLM. This is alinear probe[Alain
and Bengio, 2017]: the LLM is used purely as a feature extractor, and the classification head
learns a single hyperplane in the backbone’s representation space. The fact that this linear probe
achieves meaningful discrimination (AUROC = 0.728, §6) implies that abnormal volatility signal is
already linearly encodedin the pretrained representations, without any task-specific adaptation of the
backbone parameters.
Hybrid fusion.The final volatility score combines both inference paths from the same model:
s(k, n) =α·s zs(k, n) + (1−α)·s head(k, n)(4)
where α∈[0,1] is a mixing parameter tuned on validation data. The zero-shot path provides broad
generalization to novel events, while the classification head offers superior calibration on common
patterns. Crucially, both paths use the same frozen backbone weights, so the marginal cost of
the classification head is a single matrix multiply. This stateless scorer evaluates each candidate
independently; §4.3 extends it to a state-aware variant that conditions on the current pin set.
4.3 State-Aware Marginal Regret Scorer
The stateless volatility scorer s(c) (§4.2) evaluates each candidate fact independently of the current
pin set Pt. This creates redundancy: if the pin budget already contains a highly relevant article about
NVDA’s supply chain disruption, a second article covering the same event contributes little additional
wiki quality—yet both receive equal scores from the stateless scorer.
We address this by replacing s(c) with amarginal expected regret reduction: the gain in wiki quality
from pinning candidatecgiven what is already inP t. Define the analytical training target:
∆R(c| Pt) =A VR(c)×
 
1−max
p∈Pt
|ρ(rc, rp)|

(5)
where ρ(rc, rp) is the Pearson correlation between the 5-day forward return series of the candidate’s
and pin’s associated entities. The first factor rewards high-volatility candidates; the second penalises
candidates whose market impact is already captured by a pinned article (high |ρ| = correlated market
movements = redundant information). When Pt =∅ , ∆R(c| ∅) =A VR(c), recovering the stateless
scorer as a special case.
Architecture: frozen backbone + regression head.We estimate ˆ∆Rθ(c| Pt) using the same
frozen-backbone paradigm as the stateless scorer (§4.2): the same Llama 3.1 8B weights are used for
both heads, and no gradient ever flows into the LLM. The key difference is a richer input prompt
that jointly encodes the current pin set and the candidate fact, enabling the backbone’s last-token
representation to integrate redundancy information:
You are e v a l u a t i n g whether to add a news item to a
fi na nc ia l k no wl ed ge wiki .
7

## Trang 8

Current wiki pins ( highest priority first ) :
- { ticker_1 }: { h e a d l i n e _ 1 }
- { ticker_2 }: { h e a d l i n e _ 2 } ...
Ca nd id at e fact :
- { ticker_c }: { h e a d l i n e _ c }
Rate the MARGINAL VALUE (0 to 1) of adding this c an did at e
given the existing pins . A high score means : high v o l a t i l i t y
po te nt ia l AND covers entities / events not already pinned .
A low score means : the entity / event is already well -
r e p r e s e n t e d in the current pins .
[ SCORE ]
The frozen LLM produces a hidden state h[SCORE] ∈R d for the final [SCORE] token. A linear
regression head,
ˆ∆Rθ(c| Pt) =σ
 
w⊤h[SCORE] +b

, w∈R d, b∈R,(6)
is theonlycomponent trained; all backbone parameters remain frozen. This mirrors the stateless
classification head exactly, except (i) the input now encodes context from Pt, and (ii) the loss is
regression rather than classification. Training minimises MSE:
L(θ) = 1
|S|
X
(c,P t,∆R)∈S
 ˆ∆Rθ(c| Pt)−∆R(c| Pt)
2
(7)
where S is a set of (candidate, pin set, target) triples constructed analytically from the existing price
and materiality label data—no additional LLM inference is required beyond the single extraction
pass. The backbone’s last-token hidden states are extracted once per (prompt, pin set) pair and cached
to disk; all subsequent training epochs operate entirely on the cached d-dimensional vectors and
complete in seconds on CPU. In our experiments, 3,000 triples drawn from the 76K-article corpus
suffice for convergence with a single linear layer (d= 4096for Llama 3.1 8B).
Greedy pin selection.At each time step, instead of pushing all candidates above threshold τ into
the queue, we select greedily:
c∗ = arg max
c∈Ct
ˆ∆Rθ(c| Pt)(8)
and repeat until the token budget Bpin is exhausted. Proposition 5.4 (see §5) establishes that this
greedy rule achieves a(1−1/e) approximation to the optimal pin set when wiki quality is submodular.
4.4 Pin Eviction
Active pins compete for the limited budget Bpin. We manage eviction via a decay-weighted priority
queue. The priority of pinpat timetis:
priority(p, t) =ˆ∆Rθ(p| Pt \ {p})·exp(−λ·(t−t p))(9)
where ˆ∆Rθ(p| Pt \ {p})is the marginal regret score of pin p given all other currently pinned
articles, tp is the pin’s creation time, and λ >0 controls the staleness decay rate. Using the marginal
score rather than a stateless s(p) ensures that eviction preferentially removes whichever pin is most
redundantrelative to the remaining pin set, not merely which has the lowest individual score.
The PINSELECTprocedure (i) updates priorities for all active pins, (ii) inserts new candidates from
the queue, and (iii) evicts the lowest-priority pins until the budget constraint is satisfied. This reduces
to aweighted online pagingproblem [Fiat et al., 1991, Bansal et al., 2012] where page weights
correspond to materiality scores and the cache size corresponds to the pin budget.
4.5 Incremental vs. Full Recompilation
Incremental compile.At each time step, INCREMENTALCOMPILEpatches the existing wiki by (i)
appending pinned facts to the relevant entity sections and (ii) recompiling the full KV prefix cache
for each affected entity. This costs O(|P new
t | · |prefixk|) for KV cache recompilation of the affected
entitiesk, avoiding a full corpus recompilation.
8

## Trang 9

Full recompile.Every Tr steps, a full BATCHWICER recompilation runs on the accumulated
corpus. Pinned facts are treated as hard constraints (they must appear in the output), consistent with
the original WiCER pinning mechanism [Huerta, 2026]. This ensures that incrementally added facts
are properly integrated into the wiki’s narrative structure.
BatchWiCER subroutine (brief description).BATCHWICER [Huerta, 2026] takes a corpus of
articles D and token budget B and produces a compiled wiki W . Concretely: (1) an LLM extracts
named facts per entity via a single forward pass per article; (2) facts are ranked by TF-IDF relevance
to the entity; (3) facts are greedily added until the budget is exhausted, with pinned facts included first
as hard constraints; (4) a final LLM pass compiles selected facts into a coherent, encyclopedia-style
wiki section; (5) the resulting text is stored as a pre-filled KV-cache prefix for O(1) context injection
at query time. The compilation cost is O(|D| · |K|)LLM calls, dominated by fact extraction in
step (1).
4.6 Volatility-Driven Query Generation
Motivation.The formulation in §3 treats Qt as exogenous—queries arrive and are served against
the current wiki, but the wiki management decisions are made without observing them. In the
experiments of §7.1.8 we instantiated Qt as static quarterly templates, which creates a structural
mismatch: pinning is driven by a dynamic, event-specific signal (predicted abnormal volatility), while
evaluation is driven by generic category questions whose gold answers do not change with the news
stream.
The fix is to make part of Qt endogenous: the same high-volatility events that trigger pinning should
also trigger the generation of queries about those events. This creates a self-consistent evaluation
loop—the wiki is judged on exactly the questions that motivated building it.
Query set decomposition.We decompose Qt into two components: The decomposition Qt =
Qbg
t ∪Q vol
t is defined in Equation (2) (§3). Qbg
t contains standing analyst questions loaded at
initialisation and refreshed at coarse intervals. Qvol
t contains event-driven questions generated each
step from newly pinned facts:
Qvol
t =QUERYGEN(∆P t)(10)
QueryGen subroutine.For each newly pinned fact (f, k)∈∆P t, QUERYGENcalls the frozen
LLM once to produce a specific question and anchors its gold answer to the extracted fact:
You are a fi na nc ia l analyst . Given the f oll ow in g
ex tr ac te d fact about { ticker } , generate one specific
question that a p ort fo li o analyst would ask to
verify or el ab ora te on this d e v e l o p m e n t .
The question must be a n s w e r a b l e from the fact itself .
Be specific : name the event , not the category .
Fact : { fact }
Question :
The gold answer a∗ for the generated question is the extracted fact f itself (with optional LLM
paraphrase for fluency). This anchors evaluation to the information stream: a query about an NVDA
earnings surprise is generatedonlywhen such a surprise is pinned, and its gold answer is grounded in
the pinned fact rather than a generic headline list.
Self-consistency.With endogenous Qvol
t , the system achieves a closed loop between pinning and
evaluation: a perfect scorer (ε→0 ) pins exactly the high-volatility facts, generates queries about
those facts, and the wiki—which contains those facts—answers them correctly, driving regret to zero.
A random scorer (ε→0.5 ) generates uncorrelated queries and pins, yielding no systematic quality
improvement over a FIFO baseline. The prediction error ε thus governsbothsides of the regret bound
(Theorem 5.1): it bounds the fraction of material facts missed by the pinner, and equivalently, the
fraction of event-driven queries for which the wiki lacks the required context.
9

## Trang 10

Table 1: CEGAR↔WiCER↔Online WiCER correspondence.
CEGAR Concept Batch WiCER Online WiCER Shift
Abstract model Compiled wikiWCompiled wikiW t Time-indexed
Concrete model Source corpusDCorpusD 0 ∪ Dt Growing corpus
Counterexample Failed QA probe High-volatility news Reactive→proactive
Refinement Pin missing fact Pin predicted-volatile fact Diagnosis→prediction
Convergence≤2iterations RegretO( √TlogK)Finite→sublinear
Relation to standing queries. Qbg
t captures analyst needs that arenottriggered by any single
news event—portfolio-level questions, sector comparisons, long-horizon trend analyses. These are
best served by the base compiled wiki rather than the pin layer. Treating Qbg
t and Qvol
t as separate
components naturally decomposes wiki quality into two regimes: the pin layer is evaluated against
Qvol
t (did we capture the right events?), and the base wiki is evaluated against Qbg
t (is the background
knowledge current and comprehensive?).
4.7 Predictive CEGAR Formalization
Table 1 formalizes the correspondence between classical CEGAR, batch WiCER, and Online WiCER.
The key shift is fromreactivecounterexample discovery toproactiveprediction: in Online WiCER,
the “counterexample” is a high-volatility news item predicted to cause future knowledge gaps, rather
than an observed failure.
This predictive CEGAR paradigm generalizes beyond finance: in any domain where “counterex-
amples” (knowledge gaps) can bepredictedrather than merelyobserved, proactive refinement can
reduce the latency between a knowledge gap’s emergence and its resolution.
5 Theoretical Analysis
We analyze Online WiCER’s regret in terms of two sources of loss: (1) eviction regret from limited
pin budget, and (2) prediction error from imperfect volatility scoring.
Theorem 5.1(Regret decomposition).Let T be the time horizon, K the number of entities, Bpin the
pin budget (in tokens), andε= Pr[|ˆs(k, n)− V(k, n)|> δ]the volatility prediction error rate. Under
the multiplicative-weights pin selection policy, the cumulative regret of Online WiCER satisfies:
Regret(T)≤O
p
TlogK

| {z }
eviction regret
+O(B miss ·T·ε)| {z }
prediction error
(11)
whereB miss is the maximum quality loss from a single missing material fact.
Proof sketch. The eviction component follows from the weighted experts framework [Cesa-Bianchi
and Lugosi, 2006]: treating each potential pin as an “expert” and the quality loss from eviction as the
loss function, multiplicative weights achieves O(
p
TlogN pins) regret, where Npins ≤K· |Nt|max.
Since at mostKentities are relevant per step, this simplifies toO( √TlogK).
The prediction error component bounds the expected number of material facts that aremissed(scored
below threshold τ) orspuriously pinned(scored above τ but not material). Each missed material fact
incurs at most Bmiss quality loss. With prediction error rate ε, the expected number of misses per step
is at most|N t| ·ε, yielding theO(Bmiss ·T·ε)term. A full proof appears in Appendix A.
Theorem 5.2(Periodic recompilation convergence).If the fullBATCHWICERrecompilation runs
everyT r steps, then within each recompilation window[t, t+T r], the wiki quality satisfies:
Q(Wt+Tr , q)≥ Q(Wbatch
t , q)−O
 Tr · |Nt|avg ·ε
Bpin

(12)
where W batch
t is the quality achievable by a full batch WiCER recompile at timet. Moreover, each full
recompilation converges in at most 2 iterations, inheriting the convergence guarantee of the original
WiCER algorithm.
10

## Trang 11

Proposition 5.3(Vanishing quality gap).Under the Online WiCER algorithm with periodic recompi-
lation, the time-averaged quality gap between the online and oracle wikis vanishes:
1
T
TX
t=1
[Q(W ∗
t , qt)− Q(Wt, qt)]
T→∞
− − − − →0(13)
provided the volatility prediction errorεis bounded andT r =o(T).
Proposition 5.4(Submodular greedy approximation).Suppose wiki quality Q(Wt, q)is monotone
submodular in the pin setPt. Then the greedy pin selection rule (Equation(8)) achieves a (1−1/e)≥
0.632 approximation to the optimal pin set of size at most ⌊Bpin/ ¯f⌋ under the token budget Bpin,
where ¯fis the mean fact token length.
Proof sketch. Monotone submodularity of Q implies that the marginal gain ∆Q(c| Pt) =Q(P t ∪
{c}, q)− Q(Pt, q)is non-negative and non-increasing as Pt grows. The greedy algorithm that at
each step adds the element with largest marginal gain achieves a (1−1/e) factor of the optimal
solution for any monotone submodular maximisation under a cardinality constraint [Nemhauser et al.,
1978]. The regression-head estimate ˆ∆Rθ(c| Pt) from Equations (5)–(6) serves as a proxy for the
true marginal gain; the tightness of the (1−1/e) bound depends on how closely ˆ∆Rθ tracks the true
marginal gain∆Q(c| Pt).
The submodularity assumption holds approximately in practice: the marginal value of pinning a
second article covering the same entity event (high|ρ|) is demonstrably lower than the first, satisfying
the diminishing returns condition.
Complexity.Per time step, Online WiCER performs: (i) fact extraction in O(|Nt|) LLM calls,
(ii) backbone forward passes in O(|Nt|) to produce cached hidden states for all candidates, (iii)
marginal scoring via two dot products per candidate—one for the stateless head and one for the
state-aware regression head—in O(|Nt| ·d)where d is the hidden dimension, (iv) greedy pin selection
requiring O(|Nt| · |Pt|) priority queue updates as the pin set grows, and (v) incremental compilation
in O(|P new
t |) LLM calls. The state-aware scorer re-evaluates all candidates after each greedy insertion
step (to update marginal gains), but since each evaluation is a single dot product on cached vectors,
the total cost is O(|Nt|2 ·d/B pin) in the worst case—negligible compared to the LLM forward passes.
The full recompilation everyT r steps costsO(B)LLM calls, amortized toO(B/T r)per step.
6 Experiments
We present two instantiations of the Streaming Knowledge Compilation framework, each using a
different materiality signal and domain corpus. The finance instantiation (§6.1) uses abnormal stock
volatility as the signal; the Wikipedia instantiation (§6.2) uses the Abnormal Edit Ratio (AER). Both
share identical algorithm, regret analysis, and evaluation protocol; only the materiality signal and
corpus differ.
6.1 Finance Instantiation
6.1.1 Data and Setup
News corpus.We collect 76,130 financial news articles from Finnhub for the top 39 S&P 500
companies by market capitalization, covering the period March 2025 – May 2026. Articles are
tagged with referenced tickers via entity recognition and keyword matching. The corpus spans all
major sectors including technology (AAPL, MSFT, NVDA, GOOGL), healthcare (UNH, JNJ, LLY),
financials (JPM, V , MA), and energy (XOM, CVX).
Price data and volatility labels.Daily OHLCV data from Yahoo Finance for the same 39 entities
(March 2025 – May 2026). We compute daily returns, rolling 60-day volatility, and forward 5-day
realized volatility. V olatility labels are assigned per Equation(1): a stock-day is a high-volatility event
if its forward realized volatility exceeds 2× the cross-sectional market average. The overall volatility
event rate is 7.2% in the aligned dataset, with substantial sector variation: Technology (10.8%) and
11

## Trang 12

Consumer Cyclical (13.4%) exhibit the highest rates, while defensive sectors like Consumer Staples
(0.8%) and Energy (0.0%) rarely exhibit elevated relative volatility. This class imbalance ( ∼13:1
negative-to-positive ratio) makes volatility prediction a challenging classification task.
Train/validation/test split.We split the aligned dataset temporally: articles up to December 2025
for training (45,672 articles, ∼60%), January–March 2026 for validation (15,393, ∼20%), and after
March 18, 2026 for testing (15,020, ∼20%). This temporal split ensures no future information
leakage. The classification head is trained on the training set and all reported metrics are computed
on the held-out test set of 15,020 articles.
QA benchmark construction.The end-to-end wiki evaluation (§7.1.8) requires a time-stamped
QA benchmark that instantiates both query populations.Standing queries( Qbg
t ): for each of the 39
entities at each of 6 quarterly checkpoints (2025-Q1 through 2026-Q2) we generate one question
per category (earnings, strategy, risk, market, financial), yielding 980 standing-query pairs (a subset
of the theoretical maximum of 1,170, since some entities have sparse news at early checkpoints).
Question text is drawn from templates; gold answers are generated by the frozen Llama 3.1 8B
given the 90-day lookback news window for that entity and checkpoint—one LLM call per (entity,
checkpoint, category) triple, producing category-specific answers rather than the same headline list
for every question.Event-driven queries( Qvol
t ): from the 5,295 high-volatility articles in the aligned
dataset (A VR>2 , 7.0% event rate), we sample 500 uniformly at random and invoke QUERYGENto
produce one specific question per article, using the extracted fact as the gold answer. These pairs test
whether the pin layer—not the base wiki—contains the material information. The two benchmarks are
evaluated separately: standing-query score measures base-wiki quality; event-query score measures
pin-layer quality. The main QA experiment (§7.1.8) draws a 200-pair random sample from the
combined benchmark (approximate proportions: ∼132 standing, ∼68 event-driven, reflecting the
66%/34% split of the full benchmark).
Model and scoring configuration.We use Llama 3.1 8B Instruct (4-bit quantized via MLX) as the
frozen backbone, running locally on Apple M4 with 24GB unified memory. All heads (classification
and marginal regret regression) are trained on top of the same frozen backbone weights.
Stateless classification head.A single linear projection from the 4096-dimensional last hidden state
to a scalar logit, followed by sigmoid activation. Trained for 30 epochs with binary cross-entropy
loss, learning rate 10−3, batch size 8, on a per-article prompt of the form “Financial news about
{ticker}: {headline}”.
State-aware marginal regret regression head.A single linear projection from the same 4096-
dimensional last hidden state to a scalar output (no sigmoid), identical in structure to the classification
head. Input prompts encode both the candidate article and the current pin set (up to 20 pins) per the
template in §4.3. Fit via Ridge regression ( α= 1,000 , selected by validation MSE sweep) on the
MSE loss against the analytical target (Equation (5)). Training uses 3,000 (candidate, pin set, target)
triples sampled from the training split; hidden states are extracted once and cached, so head fitting
requires no further LLM forward passes and completes in under 5 seconds on CPU. For the hybrid
scorer, we setα= 0.4.
6.1.2 Scorer Baselines
We compare three volatility scoring approaches, all built on the same frozen Llama 3.1 8B backbone:
1. LLM zero-shot: Prompt the model generatively to assess volatility signal (no training data).
2.Classification head: Trained linear head on frozen last hidden states (supervised).
3.Hybrid(α= 0.4): Weighted combination of zero-shot and head scores per Equation (4).
Additionally, we compare against arandom baseline(uniform [0,1] scores) and amajority-class
baseline(always predict non-material).
6.1.3 Metrics
•Materiality F1: Harmonic mean of precision and recall at the optimal threshold.
•Precision: Fraction of predicted-material articles that are truly material.
12

## Trang 13

•Recall: Fraction of truly material articles that are detected.
•AUROC: Area under the ROC curve (threshold-independent).
We sweep classification thresholds τ∈ {0.1,0.2, . . . ,0.8}and report the threshold achieving the
best F1 for each scorer variant.
6.1.4 Ablations
We ablate five dimensions: (a) hybrid mixing parameter α∈ {0.0,0.2,0.4,0.6,0.8,1.0} (where
α= 0 is head-only and α= 1 is zero-shot-only), (b) A VR threshold∈ {1.5,2.0,2.5,3.0}controlling
the positive-class definition, (c) training set size (25%, 50%, 75%, 100% of training data), (d) volatility
window (3-day, 5-day, 10-day, 20-day forward returns), and (e)backbone architecture: Llama 3.1
8B, Gemma 3 4B, and Gemma 3 12B, testing whether the frozen-LLM + classification-head approach
generalises across model families and parameter scales.
6.2 Wikipedia Instantiation
The Wikipedia instantiation replaces the financial corpus and volatility signal with a publicly available,
continuously updated knowledge source. This tests whether Streaming Knowledge Compilation
generalizes beyond finance without any modification to the algorithm.
Corpus.We use the Wikimedia revision API to collect edit histories for 25 entities across five
categories: AI companies (OpenAI, DeepMind, Anthropic, Nvidia, Meta Platforms), AI topics (large
language models, AGI, ChatGPT, GPT-4, AlphaFold), science and technology (CRISPR, quantum
computing, the James Webb Space Telescope, nuclear fusion, mRNA vaccines), geopolitics (NATO,
EU, BRICS, G20, UN), and public figures (Elon Musk, Sam Altman, Demis Hassabis, Yoshua Bengio,
Geoffrey Hinton). We collect revision metadata over a two-year window (2024–2025), totalling
approximately 50,000–200,000 revisions depending on entity.
Materiality signal: Abnormal Edit Ratio (AER).The AER is the direct analog of the finance
A VR:
AER(k, t) =EditVelocity(k, t, w)
EditVelocity(t, w), ϕ t(k,·) =1[AER(k, t)>2](14)
where EditVelocity(k, t, w)is the edit count for entityk in the w-day trailing window (defaultw= 7 ),
and the denominator is the cross-sectional mean across all 25 entities. AER >2 indicates an entity is
being edited at more than twice the average rate—a reliable proxy for a breaking development.
Content extraction.For high-AER windows, we fetch the full wikitext of the triggering revision
and its parent, compute character-level diffs to extract newly added sentences (via difflib), and pass
additions to the LLM for fact extraction. The resulting (entity, fact, AER score, date) tuples serve as
the pin candidates, directly analogous to the (ticker, headline, A VR score, date) tuples in the finance
instantiation.
QA benchmark.Standing queries ( Qbg
t ) are generated from the earliest snapshot of each entity
(3 questions per entity, sampled from representative sentences). Event-driven queries ( Qvol
t ) are
generated by QUERYGENapplied to facts extracted from high-AER edit windows. The same LLM
judge (Llama 3.1 8B) is used as in the finance instantiation.
Oracle.The oracle uses ground-truth labels: an AER window is positive if and only if it produced
an event-driven QA pair. This mirrors the finance oracle (which uses ground-truth A VR labels) and
provides the same matched-pair regret comparison.
Results for the Wikipedia instantiation are presented in §7.2.
13

## Trang 14

Table 2: Finance instantiation: materiality prediction performance on held-out test set (abnormal
volatility, A VR>2). Thresholdτ ∗ is optimized on validation set by F1.
Scorerτ ∗ F1 Precision Recall AUROC Accuracy
Random — — — —0.500—
Majority class —0.000—0.000—0.928
LLM zero-shot0.5 0.157 0.092 0.556 0.541 0.572
Classification head0.10.2120.130 0.5830.7280.688
Hybrid (α= 0.4)0.10.2120.130 0.5830.7290.688
7 Results
7.1 Finance Results
7.1.1 Materiality Prediction
Table 2 presents the core evaluation on a temporally held-out test set (all articles after March 18, 2026,
with training data restricted to articles before January 2026): can we predict which news articles
will cause abnormal stock volatility relative to the broader market? The majority-class baseline
achieves the highest accuracy (0.928) by predicting all-negative, exploiting the 13:1 imbalance; its
accuracy equals the negative-class base rate (1 − 0.072) and reflects no learning. AUROC is the
appropriate metric here: it measures the probability that the model ranks a random positive above
a random negative, and is therefore insensitive to class imbalance and threshold choice. Accuracy
and AUROC diverge whenever imbalance is severe—the majority-class classifier has AUROC≈0.5
(random ranking) despite 92.8% accuracy, while the classification head has AUROC = 0.728 despite
lower accuracy (0.688) due to its low operating threshold ( τ ∗ = 0.1 , chosen to maximise F1).
The classification head achieves AUROC = 0.728 and F1 = 0.212 (precision 0.130, recall 0.583),
outperforming the zero-shot baseline (AUROC = 0.541, F1 = 0.157). Crucially, this is alinear probe:
no gradient ever flows into the backbone, so the result directly measures whether abnormal volatility
signal is linearly decodable from pretrained LLM representations. AUROC = 0.728 under a strict
temporal split and 13:1 class imbalance indicates that it is. The moderate recall is important for
the Online WiCER use case: missing a material event (false negative) causes a knowledge gap that
persists until the next recompilation, while a false positive merely wastes a small fraction of the pin
budget.
The zero-shot scorer produces poorly calibrated scores (mean = 0.442, std = 0.276) and achieves only
9.2% precision at its best F1 threshold, indicating that generative prompting alone cannot reliably
distinguish material from non-material news for the volatility task.
The hybrid scorer ( α= 0.4 ) produces statistically indistinguishable results from the head-only
baseline (AUROC = 0.729 vs. 0.728, F1 identical at 0.212). This is expected: on our test set, only 4%
of articles fall in the ambiguous band [0.3,0.7] where zero-shot would be invoked (Table 10), so the
hybrid operates as head-only for 96% of the stream. The hybrid’s contribution isoperational, not
accuracy-based: it provides a principled escape hatch for borderline articles at minimal latency cost
(113.9 ms vs. 94.8 ms for head-only), and ensures graceful degradation when the head encounters
event types absent from training data.
7.1.2 Score Distribution Analysis
The classification head produces a bimodal score distribution (mean = 0.235, std = 0.379): non-
material articles cluster near 0, while material articles receive higher scores. The zero-shot scorer,
by contrast, produces a broad, roughly uniform distribution (mean = 0.442, std = 0.276) with poor
separation between classes. This bimodality of the head’s output enables better separation despite the
13:1 class imbalance, as reflected in the substantially higher AUROC (0.728 vs. 0.541).
7.1.3 Ablation Results
Table 3 presents ablation results across five dimensions and Table 4 shows the decay ablation:
Hybrid α.The mixing parameter α has negligible effect on AUROC (0.703 across all values from 0.0
to 1.0), indicating that zero-shot scores and head scores are nearly collinear in their ranking of articles.
14

## Trang 15

Table 3: Ablation study on volatility prediction (test set, AUROC and F1 at optimal threshold).
Parameter Value AUROC F1
Hybridα0.0 (head only) 0.703 0.233
0.2 0.703 0.233
0.4 (default) 0.703 0.233
0.8 0.703 0.232
A VR threshold 1.5 0.7850.492
2.0 (default) 0.693 0.226
2.5 0.763 0.103
3.00.7860.046
Training data % 25%0.767 0.258
50% 0.696 0.199
75% 0.694 0.254
100% (default) 0.725 0.231
V olatility window 3-day 0.7320.308
5-day (default) 0.736 0.230
10-day 0.890 0.157
20-day0.9030.157
Backbone Gemma 3 4B (2560-d) 0.578 0.146
Gemma 3 12B (3840-d) 0.631 0.177
Llama 3.1 8B (4096-d, default)0.716 0.240
Table 4: Decay parameter λ ablation: material pin retention after 30-day streaming simulation
(100-pin budget, articles arrive uniformly over 30 days). Higher retention = more genuinely material
articles kept in wiki.
DecayλMaterial retention Precision in queue
λ= 0.00(no decay) 0.306 0.110
λ= 0.050.306 0.110
λ= 0.10(default) 0.333 0.120
λ= 0.200.333 0.120
λ= 0.50(aggressive) 0.333 0.120
The head already captures the discriminative information that zero-shot responses encode—adding
zero-shot signal to the mixture does not open a new separation axis. This is an important null result:
it means the hybrid’s value isnotaccuracy butlatency. By routing only the ambiguous 4% of articles
(head score ∈[0.3,0.7] ) to zero-shot, the hybrid achieves statistically identical accuracy to head-only
while retaining 83% of head-only throughput (31,607 vs. 37,992 art/hr; Table 10)—a latency-accuracy
router, not an ensemble accuracy booster.
A VR threshold.Lowering the threshold to 1.5 substantially increases recall (more positives) and
yields the best F1 of 0.492 at the cost of a noisier signal. Higher thresholds (2.5, 3.0) yield higher
AUROC (0.763–0.786) because the model more cleanly separates extreme volatility events, but F1
collapses as positives become sparse. The default A VR= 2.0 balances label quality and volume for
the Online WiCER pinning use case.
Training data.Remarkably, AUROC peaks at 25% training data (AUROC = 0.767, F1 = 0.258)
and the full dataset (AUROC = 0.725) slightly underperforms. This saturation is consistent with the
linear probe interpretation: the backbone’s representation space already encodes volatility signal as
a near-linear structure, so adding more data calibrates the hyperplane margin without discovering
qualitatively new signal.
Volatility window.Longer windows yield substantially better AUROC: 0.890 at 10-day and 0.903
at 20-day, compared to 0.732–0.736 for 3–5 day windows. However, AUROC alone is misleading
here. At 10 days, recall reaches 1.000 at threshold 0.2—the model has learned to predicteverything
as positive, since virtually all stocks exhibit measurable volatility over a 10-day window. This near-
trivial classifier inflates AUROC while collapsing precision (0.085), giving F1 = 0.157, substantially
below the 5-day F1 of 0.230. The 5-day window maximizes F1 at the operating threshold, providing
15

## Trang 16

Table 5: Recompile period Tr ablation: material pin retention after 30-day streaming simulation
(λ= 0.1 , 100-pin budget, articles arriving uniformly). Tr = 50 acts as the no-recompile baseline
(first recompile falls outside the 30-day window). Retention is insensitive to Tr, confirming that
decay eviction handles freshness independently of recompilation frequency.
Recompile periodT r Recompiles (30d) Material retention Precision in queue
Tr = 1(daily) 30 0.333 0.120
Tr = 5(weekly) 6 0.333 0.120
Tr = 10(bi-weekly) 3 0.361 0.130
Tr = 20(monthly) 1 0.361 0.130
Tr = 50(no recompile) 00.417 0.150
the most discriminative signal for pinning decisions. Wider windows also reduce timeliness: a 20-day
label requires waiting three weeks post-publication before the target is known, creating a significant
lag in the training signal that is untenable for a real-time streaming system.
Backbone.We compare three frozen backbone architectures—Llama 3.1 8B (4096-d), Gemma 3 4B
(2560-d), and Gemma 3 12B (3840-d)—holding all other hyperparameters fixed. The results show a
clear hierarchy: Llama 3.1 8B (AUROC = 0.716) substantially outperforms Gemma 3 12B (0.631,
−8.5 points) and Gemma 3 4B (0.578, −13.8 points). This finding has two implications. First, the
frozen-LLM + linear-probe paradigm isnotbackbone-agnostic for financial materiality prediction:
the quality of the pre-trained representations varies significantly across model families, and model
size alone does not explain the gap (Gemma 3 12B has more parameters than Llama 3.1 8B yet
underperforms by a wide margin). Second, Llama’s pre-training—which emphasizes instruction
following and general-purpose reasoning on a broad web corpus—appears to encode financial event
semantics more linearly than Gemma’s. This is consistent with Guo and Hauptmann [2024], who
find that Llama-family decoder LLMs outperform alternatives across large stock universes; our
linear-probe framing provides a mechanistic explanation: Llama representations are more linearly
separable for financial relevance classification. The backbone ablation uses a 500-article random
sample of the test set (same seed across all backbone runs) to reduce compute; the Llama 3.1 8B
figure here (AUROC = 0.716) is slightly below the full 15,020-article test-set result (0.728 in Table 2),
consistent with expected sampling variance at this subset size. All backbone models are compared on
the identical 500-article subset, so the relative ordering is unaffected.
Decay parameter λ.Table 4 shows material pin retention under different decay rates in a 30-day
streaming simulation (100-pin budget, articles arriving uniformly). Without decay ( λ= 0 ), the
queue retains the top-100 articles by initial score and material retention is 30.6%. With modest
decay (λ≥0.1 ), temporal weighting slightly improves both retention (33.3%) and precision in queue
(12.0%), as the model places relatively higher priority on recent articles, which tend to be more
immediately relevant. The effect is modest in this simulation; the primary role of λ in practice is to
prevent stale high-score articles from permanently blocking budget for new events. We setλ= 0.1
as the default.
Recompile period Tr.Table 5 shows material pin retention under varying recompile periods in the
same 30-day simulation (λ= 0.1 , 100-pin budget). Retention is flat at 33.3% for Tr ∈ {1,5}, rises
modestly to 36.1% for Tr ∈ {10,20}, and reaches 41.7% for Tr = 50 (no recompile triggered within
the 30-day window). The result confirms that the decay eviction mechanism alone is sufficient for
the proxy metric: the λ-weighted priority queue already deprioritizes stale pins without the cost of a
full recompile. Very frequent recompilation (Tr = 1) offers no retention benefit because re-ranking
by raw score on each step produces the same top-100 as decay-weighted selection at this scale. The
practical implication is that Tr can be chosen to meet compute budget constraints—weekly (Tr = 7)
or bi-weekly (Tr = 14) schedules are reasonable defaults—without materially affecting pin quality.
Note that the proxy metric measures only which facts arepresentin the wiki, not how well they are
integrated; the semantic quality benefit of full recompilation (coherent, non-redundant wiki prose) is
captured by the QA metric in Table 11, not by retention alone.
7.1.4 Error Analysis
The classification head’s primary failure mode is false positives: at τ ∗ = 0.1, precision is 0.130,
reflecting the difficulty of the temporal prediction task under strict data splitting. However, the
16

## Trang 17

AUROC of 0.728 confirms that the model’s continuous scores carry substantial discriminative
information, and recall of 0.583 indicates the head captures a majority of genuinely material events.
For the Online WiCER application, this asymmetry is acceptable: false positives consume pin budget
(a recoverable cost via eviction), while false negatives create persistent knowledge gaps.
The zero-shot scorer exhibits a similar recall (55.6%) but even lower precision (9.2%) and substan-
tially worse AUROC (0.541, barely above chance). This suggests that the frozen LLM’s internal
representations (exploited by the classification head) contain richer volatility-relevant features than
its generative output.
7.1.5 Downstream Volatility Validation
Beyond classification metrics, we validate whether the scorer’s predicted scores monotonically track
genuinely elevated forward realized volatility. On a random 500-article sample of the held-out test set,
the 162 articles predicted high-volatility (score ≥τ ∗ = 0.1) exhibit a mean 5-day realized volatility
of 2.62%, compared to 1.76% for the 338 predicted low-volatility articles—a1.49 × volatility ratio.
The predicted high-volatility group also has a substantially higher mean abnormal volatility ratio
(A VR = 1.32 vs. 0.91), confirming that the model identifies articles associated with firm-specific
information events rather than broad market moves.
Score calibration.To test whether the continuous scores are well-calibrated—not merely good at
the binary threshold—we group the 500 test articles into three confidence bands and measure mean
5-day absolute forward return (Table 6).
Table 6: Score calibration: mean absolute 5-day forward return by predicted-score band (500-article
test sample). Higher predicted score corresponds to monotonically higher realized price movement.
Score band Score rangenMaterial rate Mean|ret +5|
Low confidence[0.000,0.000]100 0.0% 2.35%
Mid confidence(0.000,0.705)300 8.0% 3.58%
High confidence[0.705,1.000]100 12.0%4.78%
Articles in the high-confidence band exhibit2.04 × the mean absolute 5-day return of low-confidence
articles (4.78% vs. 2.35%), and carry a 12% materiality rate versus 0% for the lowest-scored
articles. The Spearman rank correlation between predicted score and |ret+5| is ρ= 0.222 (p=
7×10 −7), confirming a statistically significant monotonic relationship that extends beyond the binary
classification boundary. This calibration result is operationally important: it means the continuous
score can be used directly as a priority signal in the pin queue (Equation (9))—articles pinned with
higher scores are more likely to correspond to genuine volatility events, making the decay-weighted
eviction mechanism meaningful rather than arbitrary.
Table 7 shows sector-level breakdown. Communication Services (AUROC = 0.744, n= 35 )
and Healthcare (AUROC = 0.735, n= 86 ) show the strongest discrimination, while Financial
Services shows below-chance performance (AUROC = 0.449), likely because financial-sector news
is inherently noisy and frequently sector-correlated. Consumer Defensive and Energy sectors have
zero positive-rate in the test window, precluding AUROC computation.
7.1.6 Marginal Regret Scorer Evaluation
We evaluate the state-aware marginal regret regression head described in §4.3 on the 3,000-triple
dataset constructed from the training split. After dropping 134 triples with missing forward return
data (articles too close to the dataset boundary), 2,866 triples remain (mean target = 0.092±0.118 ).
Ridge regression sweep.We fit a Ridge regression head on the cached 4,096-dimensional Llama 3.1
8B hidden states, sweeping the regularisation coefficient α on a held-out validation split (10% of
triples). Table 8 shows the full sweep; the predict-mean MSE baseline isσ 2
y = 0.0139.
The low-α regime shows near-zero training MSE but high validation MSE (0.030), confirming that
d= 4,096> n= 2,866 makes the underdetermined problem susceptible to overfitting without
regularisation. The optimal α= 1,000 achieves val MSE =0.011, yielding R2 = 1−0.011/0.0139 =
17

## Trang 18

Table 7: Sector-level volatility prediction AUROC on the test set (A VR threshold 2.0). Last column:
mean absolute 5-day forward return for articles predicted material (score ≥τ ∗=0.1) vs. predicted
non-material; “—” means no articles in that predicted bin for the sector.
SectornPos. rate AUROC |ret+5|(pred-mat / pred-non)
Communication Services 35 25.7% 0.744 2.90% / 2.52%
Consumer Cyclical 47 4.3% 0.656 2.62% / 1.51%
Consumer Defensive 53 0.0% — — / 1.05%
Energy 27 0.0% — 3.21% / 1.85%
Financial Services 81 2.5% 0.449 1.40% / 1.43%
Healthcare 86 3.5% 0.735 1.80% / 1.66%
Technology 161 12.4% 0.611 3.06% / 2.32%
Table 8: Ridge regression sweep for marginal regret head. Predict-mean baseline MSE = 0.0139.
Best atα= 1,000(val MSE = 0.0110,R 2 = 0.21).
αTrain MSE Val MSE
10−4 0.000 0.030
10−3 0.000 0.030
10−2 0.000 0.030
10−1 0.000 0.030
10.000 0.026
100.001 0.018
1000.003 0.013
1,000 0.006 0.011
10,0000.009 0.012
0.21 relative to the predict-mean baseline. This confirms that the frozen backbone’s last-token
representation encodes approximately 21% of the variance in the marginal regret target—a meaningful
but partial signal, consistent with the frozen linear probe’s inability to perfectly recover the return-
correlation novelty term|ρ(r c, rp)|from text alone.
Qualitative validation.Table 9 shows the trained scorer applied to a synthetic candidate headline
(“NVDA misses revenue estimates by 30%, shares fall 8%”) under four pin-set contexts. Scores are
real outputs of the regression head on the frozen Llama 3.1 8B backbone; the headline is synthetic to
provide a controlled, interpretable test case.
Table 9: State-aware marginal regret scores for a synthetic NVDA candidate under varying pin sets.
Scores are real outputs of the trained regression head. Lower score = candidate is redundant given
what is already pinned.
Current pin set ˆ∆Rθ Interpretation
Two NVDA pins (same theme) 0.010 strongly redundant
One NVDA pin (supply chain) 0.051 partially redundant
Unrelated pin (AAPL demand) 0.142 novel; NVDA uncovered
Empty (nothing pinned yet) 0.152 baseline marginal value
The scorer assigns dramatically lower scores to NVDA-redundant contexts (0.010–0.051) than to
contexts where NVDA is absent (0.142–0.152), a15 × ratiobetween the strongest redundancy and
the baseline. The unrelated (AAPL) and empty contexts score nearly identically, confirming that
cross-entity pins do not artificially suppress the candidate’s marginal value. This is precisely the
behaviour required for the greedy selection rule (Equation (8)): when two similarly volatile articles
arrive about the same entity, the second is scored an order of magnitude lower, freeing pin budget for
coverage of other entities.
Limitation.The R2 = 0.21 confirms a useful but imperfect signal. The frozen linear probe cannot
fully recover the return-correlation novelty term from text alone, as ρ(rc, rp) is a latent price-series
18

## Trang 19

quantity not directly observable from headlines. A non-linear head or lightweight fine-tuning of the
backbone (e.g. LoRA) is expected to improve the fit; we leave this to future work.
Trading signal caveat.A long-predicted-volatile strategy achieves mean 5-day return of 0.043%
(annualised Sharpe = 0.049), compared to buy-and-hold at 0.194% (Sharpe = 0.283). Thisunder-
performanceis expected and desirable: the model predicts volatilitymagnitude, not pricedirection.
Abnormal volatility is equally likely to be caused by good or bad news, so a long-only position on
predicted-volatile articles should not systematically outperform. The appropriate use of the scorer is
as apinning signalfor knowledge curation, not as a directional trading signal.
7.1.7 Computational Efficiency and Stream Capacity
Throughput is a first-class concern for a streaming system: the scorer must process incoming articles
fasterthan they arrive, or it becomes the bottleneck that defeats the purpose of proactive pinning.
We benchmark all four scoring paths on Apple M4 (24GB unified memory) using 4-bit quantized
Llama 3.1 8B via MLX, measuring wall-clock latency over 50 held-out articles after 5 warm-up
passes (Table 10). We contextualise against the Finnhub S&P 500 feed: ∼120 articles/hour at steady
state and∼500 articles/hour at peak (earnings season).
Table 10: Scorer latency and stream capacity on Apple M4 24GB (Llama 3.1 8B, 4-bit). Peak stream:
∼500 articles/hour (earnings season).Capacity ratio= throughput / peak stream rate.
Path Mean (ms) p95 (ms) art/s art/hr Capacity
Hidden state only 94.5 137.9 10.58 38,102 76.2×
Classification head 94.8 138.6 10.55 37,992 76.0×
Zero-shot 456.9 530.3 2.19 7,879 15.8×
Hybrid (α= 0.4) 113.9 205.1 8.78 31,607 63.2×
The classification head path (frozen backbone forward pass + single dot product) matches the hidden-
state-only baseline almost exactly (94.8 ms vs. 94.5 ms mean), confirming that the linear dot product
adds negligible overhead. Both easily exceed the peak stream rate by a factor of 76×. The zero-shot
path is 4.0× slower (456.9 ms mean) due to autoregressive token generation, though it still provides
15.8× headroom over the peak stream. The hybrid design limits zero-shot invocations to articles
whose head score falls in the ambiguous band [0.3,0.7] ; on our benchmark, only 4% of articles are
ambiguous, so the hybrid path reduces mean latency to 113.9 ms—recovering 83% of the head-only
throughput (31,607 vs. 37,992 art/hr) while inheriting the accuracy gains of zero-shot on hard cases.
Training the classification head on 5,000 samples (feature extraction + 20 epochs of SGD) completes
in under 15 minutes on the same hardware.
7.1.8 End-to-End Wiki QA Evaluation
The preceding sections establish that the volatility scorer is calibrated and the system is computa-
tionally viable. We now ask the central question:does a materiality-scored wiki actually improve
downstream QA quality, and does the improvement concentrate on the right query population?
Setup.We evaluate five wiki-management strategies using the QA benchmark described in §6,
drawing a 200-pair random sample from the combined benchmark (approximately 132 standing, 68
event-driven, reflecting the 66%/34% composition of the full 1,480-pair dataset). An LLM judge
(Llama 3.1 8B) rates each answer on a 1–5 scale against gold answers generated from category-
specific context (standing) or the extracted fact (event-driven). Results are reported separately for
Qbg
t (standing queries; tests base-wiki quality) and Qvol
t (event-driven queries; tests pin-layer quality),
and aggregated overall. Strategies:No Wiki(direct LLM),Static Wiki(compiled once from first 60
days, never updated),FIFO(all articles pinned, oldest evicted),Online WiCER( τ ∗=0.5, λ=0.1), and
Oracle(ground-truth A VR labels).
Findings.Table 11 reveals a pervasive LLM-as-judge confound that affects both query populations.
Standing queries (Qbg
t ).All strategies score within 0.07 points of each other (3.80–3.87). No Wiki
is marginally highest (3.87), consistent with the expected confound: standing questions ask about
19

## Trang 20

Table 11: End-to-end QA quality by wiki strategy and query population (200 pairs, LLM-as-judge
1–5). Qbg
t : standing queries (base-wiki quality). Qvol
t : event-driven queries (pin-layer quality; gold
answers are post-training facts outside the model’s parametric memory). No Wiki scores highest
on both populations due to the LLM-as-judge confound (see §7.1.8). The regret analysis (Table 12)
provides the clean WiCER-vs-oracle comparison.
Strategy StandingQ bg
t EventQ vol
t Overall N
No Wiki (direct LLM)3.87±0.95 3.97±0.94 3.90±0.95200
Static Wiki (baseline)3.83±1.07 3.83±1.07 3.83±1.07200
Online WiCER3.83±1.04 3.71±1.08 3.79±1.06173
FIFO (recency only)3.79±1.09 3.56±1.09 3.70±1.09173
Oracle (GT labels)3.80±1.07 3.45±1.16 3.67±1.12173
persistent financial concerns that are largely answerable from the model’s parametric memory, and
the judge—the same backbone—rates confident parametric responses highly.
Event-driven queries (Qvol
t ).The confound extends, unexpectedly, to event-driven queries as well.
No Wiki scores highest (3.97), followed by Static Wiki (3.83), Online WiCER (3.71), FIFO (3.56),
and Oracle (3.45). The gold answers for Qvol
t are post-training facts extracted from 2025–2026
news, which the backbone has not seen; nevertheless, the judge rates No Wiki’s confident (but likely
factually incorrect) parametric responses more highly than wiki-grounded answers. This occurs
because the LLM judge evaluates surface fluency and apparent confidence rather than factual accuracy
against specific post-training events. Notably, Oracle—which pins the most material content—scores
lowest: dense pinning clutters context with specific facts the judge cannot verify, reducing scores
relative to a fluent parametric baseline. This finding underscores that LLM-as-judge is not a reliable
evaluation surface for knowledge that post-dates the backbone’s training cutoff.
Regret analysis.Because the absolute QA scores are confounded, we turn to the regret analysis as
the primary empirical result. Table 12 tracks cumulative regret on matched QA pairs across Online
WiCER and Oracle runs (173 matched pairs total). Regret is defined as P
t[Q(W ∗
t , qt)− Q(Wt, qt)];
a negative value means Online WiCER outperforms the oracle.
Table 12: Cumulative regret of Online WiCER vs. oracle on 173 matched QA pairs (representative
steps shown). Regret = oracle score − WiCER score; a negative total means WiCER scores higher
than the oracle under this judge. Total cumulative regret =−20.0 ; mean per-step regret =−0.12 .
See text for confound interpretation.
SteptDate Step Regret Cumulative
1 2025-05-160 0.0
50 2025-06-30+2 +3.0
96 2025-10-22−3−12.0
130 2026-02-11−1−23.0
173 2026-04-240−20.0
The trajectory begins positive: cumulative regret reaches +3.0 at step 50, where the oracle’s ground-
truth A VR labels give it an early advantage on clear-cut high-volatility events. After step 50 the
trajectory reverses and settles at −20.0 by step 173, meaning WiCER scores 0.12 pointshigherthan
the oracle on average under this judge.
This sign reversal is diagnostic of the LLM-as-judge confound identified in § ??, not evidence of
algorithmic superiority. The oracle’s high-A VR pins are genuinely material, but they constitute dense
post-training facts that the backbone judge cannot verify; dense pinning therefore depresses oracle
scores relative to WiCER’s sparser, less cluttered context. Stated precisely: the oracle is optimal for
volatility-based curation but isnotoptimal for the reward the judge measures—so negative regret
here indicates a misalignment between the oracle’s selection criterion and the evaluation metric, not
that WiCER has found a better curation policy. The sub-linear, bounded shape of the trajectory is
nonetheless consistent with the O(√TlogK) bound of Theorem 5.1. The clean empirical validation
of the theorem—where the oracle genuinely dominates and WiCER tracks below it as predicted—
comes from the confound-free Wikipedia instantiation (§7.2 and Table 14).
20

## Trang 21

7.2 Wikipedia Results
Table 13 reports the same metrics as Table 11. The Wikipedia results exhibit theinversepattern from
finance: No Wiki scores lowest (3.80) while all wiki-augmented methods score higher, with FIFO
and Oracle reaching 4.74. This reversal directly validates our hypothesis about the finance confound:
the backbone has strong parametric knowledge of S&P 500 companies (entity-level overlap), but
far weaker knowledge of specific Wikipedia edit events from 2024–2025 (genuinely post-training
content). Consequently, in the Wikipedia domain, richer context consistently produces higher QA
scores—as one would expect from a system designed to supply information the LLM does not already
know.
A secondary finding is that FIFO matches Oracle on overall score (both 4.74 ± 0.60, N= 232 ):
for our selected 25 high-edit-velocity entities, recency alone captures the relevant content nearly as
well as AER-guided selection. Online WiCER (4.57 ± 0.74, N= 119 ) scores lower on aggregate
because its selective pinning covers fewer QA pairs—but on the event-driven subset it answers, it
performs comparably (4.62 ev). The regret analysis on 119 matched pairs confirms that AER scoring
introduces positive regret (+16.0 total, +0.13/step) relative to the oracle, reflecting the noisier signal
compared to the finance domain’s volatility predictor.
Table 13: Wikipedia instantiation: QA quality by strategy and query population. Same protocol
as Table 11; materiality signal is AER (§6.2). Unlike finance (Table 11), wiki-augmented methods
outperform No Wiki, confirming that Wikipedia edit content is genuinely post-training for the
backbone.
Strategy StandingQ bg
t EventQ vol
t Overall N
No Wiki (direct LLM)3.78±1.10 3.81±1.12 3.80±1.11185
Static Wiki (baseline)3.36±1.16 4.64±0.64 4.14±1.08185
Online WiCER (AER)3.67±1.11 4.62±0.68 4.57±0.74119
FIFO (recency only)3.50±1.26 4.77±0.53 4.74±0.60232
Oracle (GT labels)3.50±1.26 4.77±0.53 4.74±0.60232
Cross-instantiation comparison.The two instantiations share the identical algorithm and evalua-
tion protocol; only the materiality signal and corpus differ. Table 14 compares regret convergence
across both domains, providing multi-domain empirical validation of the Streaming Knowledge
Compilation framework. The sign difference in cumulative regret is itself informative: finance shows
negative regret (−0.12/step) because the LLM-judge confound inflates No Wiki (the oracle baseline’s
counterfactual), while Wikipedia shows positive regret (+0.13/step) from a confound-free evaluation
where richer context genuinely helps. The Wikipedia domain thus provides the cleaner regret signal;
the finance domain provides the stronger materiality predictor (AUROC 0.728 vs. noisier AER
heuristic).
Table 14: Cross-instantiation regret comparison. Finance regret is negative due to LLM-judge
confound (entity-level parametric overlap inflates oracle baseline); Wikipedia regret is positive from
confound-free evaluation. Both regret series converge sub-linearly, confirming Theorem 5.1.
Instantiation Signalϕ t Matched pairs Total regret Mean/step
Finance Abnormal volatility (A VR) 173−20.0−0.12
Wikipedia Abnormal edit ratio (AER) 119+16.0 +0.13
8 Discussion and Conclusion
Streaming Knowledge Compilation as a general problem.The central contribution of this work
is the formalization of Streaming Knowledge Compilation—maintaining a budget-bounded compiled
wiki against a streaming corpus under query uncertainty—and the demonstration that it admits a
general algorithmic solution with domain-agnostic regret guarantees. The two instantiations (finance
and Wikipedia) share identical algorithm, theory, and evaluation protocol; only the materiality signal
ϕt is domain-specific. This separability is the key architectural insight: an application domain expert
21

## Trang 22

specifies ϕt (abnormal volatility, edit velocity, clinical urgency, citation rate), and the Online WiCER
algorithm handles the rest.
Reactive to proactive CEGAR.Classical CEGAR and batch WiCER discover knowledge gaps
only when a query fails; Online WiCERpredictsgaps from the stream before queries arrive. This
requires a fundamental modelling substitution: since queries are not observed at pinning time, the
materiality signal ϕt acts as aquery relevance surrogate. The cost of this substitution is explicit in
the regret decomposition (Theorem 5.1): the O(Bmiss ·T·ε) prediction error term captures exactly
the regret incurred when the surrogate misfires. The substitution succeeds whenever the domain’s
high-materiality events are the events users subsequently query about—a reasonable assumption in
finance, Wikipedia, clinical settings, and legal research alike.
Graceful degradation.Our regret bound (Theorem 5.1) decomposes cleanly into eviction and
prediction components. Even with imperfect volatility prediction (ε >0), Online WiCER degrades
gracefully: the eviction component still achieves sublinear regret through the multiplicative-weights
mechanism. In the limit of random predictions ( ε→0.5 ), Online WiCER reduces to a weighted
FIFO baseline, which still outperforms an unmanaged wiki.
Unified architecture benefits.Using a single frozen Llama 3.1 8B backbone for all scoring paths
yields practical advantages: (i) a single model to deploy and maintain, simplifying the inference
stack on both edge devices (Apple M4) and cloud accelerators (AWS Inferentia), (ii) all heads—the
classification head, the hybrid zero-shot path, and the marginal regret regression head—reuse the
same cached hidden states from a single backbone forward pass per article, and (iii) the zero-shot
path is invoked only for ambiguous cases (shead ∈[0.3,0.7] ), while clear-cut articles are scored by
the head alone, substantially reducing autoregressive decoding costs (see Table 10).
From stateless to state-aware pinning.The shift from the stateless classification head to the
state-aware marginal regret scorer represents a fundamental change in the decision criterion: rather
than asking “is this article important?” in isolation, the system asks “does this article add information
that is not already captured by the current pin set?” This distinction matters at pin budget boundaries:
when two similarly important articles arrive simultaneously (e.g., two earnings-surprise stories for
correlated stocks), the stateless scorer cannot distinguish them and may pin both at the cost of evicting
lower-scored but complementary information. The marginal scorer’s ρ-based novelty term directly
penalises this redundancy. The frozen-backbone design ensures this richer reasoning costs nothing in
backbone compute—only an additional dot product per candidate per greedy step—and its (1−1/e)
approximation guarantee (Proposition 5.4) provides a principled lower bound on pin-set quality.
Limitations.(1) Materiality prediction is inherently imperfect; rare “black swan” events may be
missed regardless of domain. (2) In the finance instantiation, cross-entity volatility propagation
(e.g., a supplier’s disruption affecting a manufacturer) is modeled only through sector-level wikis,
not direct supply-chain links. (3) In both instantiations, the cross-sectional normalization of the
materiality signal may be distorted during correlated crises when all entities exhibit elevated activity
simultaneously. (4) The LLM-as-judge evaluation is confounded on post-training knowledge in both
instantiations; the regret analysis on matched pairs is the reliable metric but requires running both
Online WiCER and Oracle over the same QA pairs. (5) In the Wikipedia instantiation, FIFO matches
Oracle on aggregate score (both 4.74), limiting the visible benefit of AER-guided selection; this
reflects the entity selection bias (25 pre-chosen high-edit-velocity articles) rather than a fundamental
limitation of AER as a signal.
Future work.Extensions include: (1) additional domain instantiations (clinical literature, legal
filings, patent streams) to broaden the multi-domain validation; (2) a domain-naïve judge (a different
model family with no parametric overlap) to fully eliminate the LLM-judge confound; (3) adaptive
recompile scheduling triggered by cumulative pin volume rather than fixed intervals; (4) multi-entity
interaction modeling via a knowledge graph over the wiki hierarchy; and (5) online learning of the
scorer ˆϕt to drive the prediction-error termε→0as the system accumulates domain signal.
Conclusion.We have formalizedStreaming Knowledge Compilation—the problem of maintaining
a budget-bounded compiled wiki against a continuous document stream under query uncertainty—and
22

## Trang 23

introduced Online WiCER as its algorithmic solution. The key insight is that a domain-specific
materiality signal ϕt(k, n), used as a proxy for query relevance, enables proactive pinning before any
query arrives, reducing knowledge latency from reactive to predictive. The regret boundO(√TlogK)
holds for any bounded ϕt; the prediction-error term ε=E[|ϕ t − ˆϕt|] is the only domain-specific
quantity. We validate this claim empirically in two domains: infinance, a frozen Llama 3.1 8B
classification head predicts abnormal stock volatility (AUROC = 0.728, 1.49× realized volatility
ratio), and cumulative regret over 173 matched pairs converges to −20.0 (mean −0.12/step); in
Wikipedia, the Abnormal Edit Ratio (AER) serves as ϕt, applying the same algorithm to a non-
financial public corpus with no algorithm modification; cumulative regret over 119 matched pairs
is +16.0 (mean +0.13/step), with positive sign reflecting the confound-free evaluation where richer
context consistently helps (No Wiki 3.80 vs. Oracle 4.74). A methodological finding of independent
interest emerges: LLM-as-judge evaluation is confounded on post-training facts—the judge rates
surface fluency rather than factual accuracy for knowledge outside its parametric memory—making
regret analysis on matched pairs the reliable metric for compiled knowledge systems. The state-
aware marginal regret scorer extends independent article scoring to set-level selection via submodular
maximization with a greedy(1−1/e) approximation guarantee, at negligible latency (63× throughput
headroom over peak stream volume on commodity hardware). Streaming Knowledge Compilation
is a broadly applicable problem: wherever a knowledge system must be kept current against a
high-velocity stream—financial news, clinical literature, legal filings, encyclopedic edits—the Online
WiCER framework provides a principled, theoretically grounded, domain-adaptable solution.
References
Guillaume Alain and Yoshua Bengio. Understanding intermediate layers using linear classifier
probes.International Conference on Learning Representations Workshop, 2017. arXiv preprint
arXiv:1610.01644.
Torben G. Andersen and Tim Bollerslev. Answering the skeptics: Yes, standard volatility models do
provide accurate forecasts.International Economic Review, 39(4):885–905, 1998. doi: 10.2307/
2527343.
Dogu Araci. FinBERT: Financial sentiment analysis with pre-trained language models.arXiv preprint
arXiv:1908.10063, 2019.
Adam Atkins, Mahesan Niranjan, and Enrico H. Gerding. Financial news predicts stock market
volatility better than close price.The Journal of Finance and Data Science, 4(2):120–137, 2018.
Scott R. Baker, Nicholas Bloom, and Steven J. Davis. Measuring economic policy uncertainty.The
Quarterly Journal of Economics, 131(4):1593–1636, 2016.
Nikhil Bansal, Niv Buchbinder, and Joseph Naor. Weighted paging with predictions. InProceedings
of the ACM-SIAM Symposium on Discrete Algorithms, 2012.
Ole E. Barndorff-Nielsen and Neil Shephard. Econometric analysis of realized volatility and its use
in estimating stochastic volatility models.Journal of the Royal Statistical Society: Series B, 64(2):
253–280, 2002. doi: 10.1111/1467-9868.00336.
Fischer Black and Myron Scholes. The pricing of options and corporate liabilities.Journal of
Political Economy, 81(3):637–654, 1973. doi: 10.1086/260062.
Simon Tranberg Bodilsen and Asger Lunde. Exploiting news analytics for volatility forecasting.
Journal of Applied Econometrics, 40(1):18–36, 2025.
Tim Bollerslev. Generalized autoregressive conditional heteroskedasticity.Journal of Econometrics,
31(3):307–327, 1986. doi: 10.1016/0304-4076(86)90063-1.
Jacob Boudoukh, Ronen Feldman, Shimon Kogan, and Matthew P. Richardson. Information, trading,
and volatility: Evidence from firm-specific news.Review of Financial Studies, 32(3):992–1033,
2019. doi: 10.1093/rfs/hhy114.
Leland Bybee, Bryan T. Kelly, Asaf Manela, and Dacheng Xiu. Business news and business cycles.
The Journal of Finance, 79(5):3105–3147, 2024.
23

## Trang 24

Dario Caldara and Matteo Iacoviello. Measuring geopolitical risk.American Economic Review, 112
(4):1194–1225, 2022. doi: 10.1257/aer.20191823.
Yupeng Cao, Zhi Chen, Prashant Kumar, Qingyun Pei, Yangyang Yu, Haohang Li, Fabrizio Dimino,
Lorenzo Ausiello, K.P. Subbalakshmi, and Papa Momar Ndiaye. RiskLabs: Predicting financial
risk using large language model based on multimodal and multi-sources data.arXiv preprint
arXiv:2404.07452, 2024.
Nicolò Cesa-Bianchi and Gábor Lugosi. Prediction, learning, and games.Cambridge University
Press, 2006.
Brian J. Chan, Chao-Ting Chen, Jui-Hung Cheng, and Hen-Hsen Huang. Don’t do RAG: When
cache-augmented generation is all you need for knowledge tasks. InCompanion Proceedings of
the ACM on Web Conference 2025, 2025. doi: 10.1145/3701716.3715490.
Yifei Chen, Bryan T. Kelly, and Dacheng Xiu. Expected returns and large language models.SSRN
Working Paper 4416687, 2022.
Jacob Chanyeol Choi, Jihoon Kwon, Alejandro Lopez-Lira, Chaewoon Kim, et al. FinAgentBench:
A benchmark dataset for agentic retrieval in financial question answering. InNeurIPS Workshop
on Generative AI in Finance, 2025.
Kim Christensen, Mathias Siggaard, and Bezirgen Veliyev. A machine learning approach to volatility
forecasting.Journal of Financial Econometrics, 21(5):1680–1727, 2023. doi: 10.1093/jjfinec/
nbac032.
Edmund Clarke, Orna Grumberg, Somesh Jha, Yuan Lu, and Helmut Veith. Counterexample-guided
abstraction refinement. InInternational Conference on Computer Aided Verification, pages 154–
169. Springer, 2000.
Fulvio Corsi. A simple approximate long-memory model of realized volatility.Journal of Financial
Econometrics, 7(2):174–196, 2009. doi: 10.1093/jjfinec/nbp001.
Jacob Devlin, Ming-Wei Chang, Kenton Lee, and Kristina Tuptanova. BERT: Pre-training of
deep bidirectional transformers for language understanding.Proceedings of NAACL-HLT, pages
4171–4186, 2019.
Darren Edge, Ha Trinh, Newman Cheng, Joshua Bradley, Alex Chao, Apurva Mody, Steven Truitt, and
Jonathan Larson. From local to global: A graph RAG approach to query-focused summarization.
arXiv preprint arXiv:2404.16130, 2024.
Robert F. Engle. Autoregressive conditional heteroscedasticity with estimates of the variance of
United Kingdom inflation.Econometrica, 50(4):987–1007, 1982. doi: 10.2307/1912773.
Amos Fiat, Richard M. Karp, Michael Luby, Lyle A. McGeoch, Daniel D. Sleator, and Neal E. Young.
Competitive paging algorithms.Journal of Algorithms, 12(4):685–699, 1991.
Paul Glasserman and Harry Mamaysky. Does unusual news forecast market stress?Journal of
Financial and Quantitative Analysis, 54(4):1937–1974, 2019.
Jody Grewal, Clarissa Hauptmann, and George Serafeim. Material sustainability information and
stock price informativeness.Journal of Business Ethics, 171:513–544, 2021.
Tian Guo and Emmanuel Hauptmann. Fine-tuning large language models for stock return prediction
using newsflow. InProceedings of the 2024 Conference on Empirical Methods in Natural Language
Processing: Industry Track, pages 1052–1065, 2024. doi: 10.18653/v1/2024.emnlp-industry.77.
Tarek A. Hassan, Stephan Hollander, Laurence van Lent, and Ahmed Tahoun. Firm-level political
risk: Measurement and effects.Quarterly Journal of Economics, 134(4):2135–2202, 2019. doi:
10.1093/qje/qjz021.
Elad Hazan. Introduction to online convex optimization.Foundations and Trends in Optimization, 2
(3–4):157–325, 2016.
24

## Trang 25

Songrun He, Linying Lv, Asaf Manela, and Jimmy Wu. Chronologically consistent large language
models.arXiv preprint arXiv:2502.21206, 2025.
Thomas A. Henzinger, Ranjit Jhala, Rupak Majumdar, and Grégoire Sutre. Lazy abstraction. In
Proceedings of the 29th ACM SIGPLAN-SIGACT Symposium on Principles of Programming
Languages, pages 58–70, 2002.
Steven L. Heston. A closed-form solution for options with stochastic volatility with applications to
bond and currency options.Review of Financial Studies, 6(2):327–343, 1993. doi: 10.1093/rfs/6.2.
327.
Juan M. Huerta. Wicer: Wiki-memory compile, evaluate, refine—iterative knowledge compilation
for llm wiki systems.arXiv preprint arXiv:2605.07068, 2026.
Jungo Kasai, Keisuke Kasai, Yonatan Bisk, Hannaneh Hajishirzi, and Noah A. Smith. Realtime QA:
What’s the answer right now?Advances in Neural Information Processing Systems, 2023.
Mozaffar Khan, George Serafeim, and Aaron Yoon. Corporate sustainability: First evidence on
materiality.The Accounting Review, 91(6):1697–1724, 2016.
Patrick Lewis, Ethan Perez, Aleksandra Piktus, Fabio Petroni, Vladimir Karpukhin, Naman Goyal,
Heinrich Küttler, Mike Lewis, Wen-tau Yih, Tim Rocktäschel, et al. Retrieval-augmented genera-
tion for knowledge-intensive NLP tasks.Advances in Neural Information Processing Systems, 33:
9459–9474, 2020.
Shuqi Li, Yuebo Sun, Yuxin Lin, Xin Gao, Shuo Shang, and Rui Yan. CausalStock: Deep end-to-
end causal discovery for news-driven multi-stock movement prediction. InAdvances in Neural
Information Processing Systems, volume 37, 2024.
Adam Liska, Tomas Kocisky, Elena Gribovskaya, Tayfun Terber, Eren Seo, Erkan Sezener, Amelia
Glaese, Bernd Bohnet, Michael Auli, and Tatsunori B. Hashimoto. StreamingQA: A benchmark for
adaptation to new knowledge over time in question answering models.International Conference
on Machine Learning, 2022.
Alejandro Lopez-Lira and Yuehua Tang. Can ChatGPT forecast stock price movements? return
predictability and large language models.arXiv preprint arXiv:2304.07619, 2023.
Asaf Manela and Alan Moreira. News implied volatility and disaster concerns.Journal of Financial
Economics, 123(1):137–162, 2017.
Kenneth L. McMillan. Lazy abstraction with interpolants.International Conference on Computer
Aided Verification, pages 123–136, 2006.
George L Nemhauser, Laurence A Wolsey, and Marshall L Fisher. An analysis of approximations for
maximizing submodular set functions.Mathematical Programming, 14(1):265–294, 1978.
Parth Sarthi, Salman Abdullah, Aditi Tuli, Shubh Khanna, Anna Goldie, and Christopher D. Man-
ning. RAPTOR: Recursive abstractive processing for tree-organized retrieval.arXiv preprint
arXiv:2401.18059, 2024.
Mingtian Tan, Mike A. Merrill, Vinayak Gupta, Tim Althoff, and Thomas Hartvigsen. Are language
models actually useful for time series forecasting? InAdvances in Neural Information Processing
Systems, volume 37, 2024.
Peng Wang, Zexi Li, Ningyu Zhang, Ziwen Xu, Yunzhi Yao, Yong Jiang, Pengjun Xie, Fei Huang,
and Huajun Chen. WISE: Rethinking the knowledge memory for lifelong model editing of large
language models. InAdvances in Neural Information Processing Systems, volume 37, 2024a.
Xinlei Wang, Maike Feng, Jing Qiu, Jinjin Gu, and Junhua Zhao. From news to forecast: Integrating
event analysis in LLM-based time series forecasting with reflection. InAdvances in Neural
Information Processing Systems, volume 37, 2024b.
Shijie Wu, Ozan Irsoy, Steven Lu, Vadim Dabravolski, Mark Dredze, Sebastian Gehrmann, Prabhan-
jan Kambadur, David Rosenberg, and Gideon Mann. BloombergGPT: A large language model for
finance.arXiv preprint arXiv:2303.17564, 2023.
25

## Trang 26

Qianqian Xie, Weiguang Han, Yanzhao Lai, Min Peng, and Jimin Huang. The Wall Street Neophyte:
A zero-shot analysis of ChatGPT over multimodal stock movement prediction challenges.arXiv
preprint arXiv:2304.05351, 2023.
Frank Z. Xing, Erik Cambria, and Yue Zhang. Sentiment-aware volatility forecasting.Knowledge-
Based Systems, 176:68–76, 2019.
Hongyang Yang, Xiao-Yang Liu, and Christina Dan Wang. FinGPT: Open-source financial large
language models.arXiv preprint arXiv:2306.06031, 2023.
Boyu Zhang, Hongyang Yang, and Xiao-Yang Liu. InstructFinGPT: Financial sentiment analysis by
instruction tuning of general-purpose large language models.arXiv preprint arXiv:2306.12659,
2023.
Chao Zhang, Yihuang Zhang, Mihai Cucuringu, and Zhongmin Qian. V olatility forecasting with
machine learning and intraday commonality.Journal of Financial Econometrics, 22(2):492–530,
2024. doi: 10.1093/jjfinec/nbad005.
Ying Zhao, David Ding, Charles Luo, and Yufei Wan. Using large language models to estimate
novel risk: Impact on volatility.Journal of Portfolio Management, 51(7):230–248, 2025. doi:
10.3905/jpm.2025.51.7.230.
A Proofs
A.1 Proof of Theorem 5.1
Proof. We decompose the regret into two terms corresponding to (a) the loss from evicting high-
volatility pins due to budget constraints, and (b) the loss from mispredicting volatility.
Eviction regret.Consider the pin selection problem as an online learning problem with N experts,
where each expert corresponds to a potential pin. At each time step t, the algorithm selects a subset
Pt ⊂ {1, . . . , N}with total token cost P
p∈Pt |fp| ≤Bpin. The loss from not including a material
pin p∗ in Pt is at most Bmiss. We apply the multiplicative weights bound to this subset selection
problem by noting that the optimal fixed pin set S∗ = arg minS:|S|≤B pin
P
t ℓt(S) is itself a valid
single comparator; the standard single-expert regret bound therefore applies with logK experts, since
Npins ≤K· |Nt|max and at mostKentities are relevant per step.
Using the multiplicative weights framework [Cesa-Bianchi and Lugosi, 2006], with learning rate
η=
p
logK/T:
TX
t=1
ℓt(Pt)−min
S:|S|≤B pin
TX
t=1
ℓt(S)≤2
p
TlogK·B miss (15)
whereℓ t(Pt)is the quality loss from the pin setP t at timet.
Prediction error.At each time step, the volatility scorer may (i) miss a material fact (false negative,
probability εFN) or (ii) pin a non-material fact (false positive, probability εFP). A false negative
causes at most Bmiss quality loss. A false positive wastes pin budget, potentially causing eviction of a
material pin.
The expected prediction-error loss per step is:
E[ℓpred
t ]≤ |Nt| ·εFN ·B miss +|N t| ·εFP · Bmiss
Bpin
(16)
Summing overTsteps and boundingε FN +ε FP ≤2ε:
TX
t=1
E[ℓpred
t ]≤O(B miss ·T·ε)(17)
Combining both terms yields the stated bound.
26

## Trang 27

A.2 Proof of Theorem 5.2
Proof. Between recompilations (time t to t+T r), the wiki accumulates incremental pin patches. The
quality deviation from a hypothetical full recompilation at each step is bounded by the number of
“stale” facts that would be reorganized in a full compile.
At each step, at most |Nt|avg ·ε pins are misplaced (material facts missed or non-material facts
pinned). Over Tr steps, the cumulative misplacement is Tr · |Nt|avg ·ε tokens. Normalizing by the
pin budget:
Q(W incr
t+Tr , q)≥ Q(Wbatch
t , q)−c· Tr · |Nt|avg ·ε
Bpin
(18)
for a constantcdepending on the maximum quality sensitivity to a single misplaced pin.
The batch WiCER convergence guarantee [Huerta, 2026] ensures that each full recompilation con-
verges in at most 2 iterations of the Compile–Evaluate–Refine loop, restoring quality to the batch
optimum.
A.3 Proof of Proposition 5.3
Proof.The time-averaged regret is:
Regret(T)
T ≤ O(√TlogK)
T +O(B miss ·ε) =O
 r
logK
T
!
+O(ε)(19)
The first term vanishes as T→ ∞. The second term is bounded by ε, which can be driven to
zero with improved volatility prediction (e.g., more training data, online learning of the scorer). If
ε=O(T −β)for someβ >0(the scorer improves over time), then both terms vanish.
B Exact Prompts for Reproducibility
B.1 Zero-Shot Volatility Scorer Prompt
The following prompt is used verbatim for the zero-shot scoring path (§4.2). The placeholders
{ticker} and {headline} are substituted at inference time. The prompt is delivered as a user
message in the chat template; the system message instructs the model to respond with a single
number.
Listing 1: Zero-shot volatility scoring prompt (exact text).
System :
You are a q u a n t i t a t i v e f in anc ia l analyst . Respond with ONLY a
single decimal number between 0 and 1. No e x p l a n a t i o n .
User :
On a scale of 0 to 1 , rate the p r o b a b i l i t y that the fo ll ow ing
news headline about { ticker } will cause ABNORMAL stock price
v o l a t i l i t y -- defined as realized 5 - day return v o l a t i l i t y
ex ce ed in g 2 times the current cross - se ct ion al average across
all S & P 500 stocks .
Consider : earnings surprises , major M & A activity , CEO changes ,
r e g u l a t o r y / legal actions , product recalls , guidance revisions ,
activist investor activity , and m a c r o e c o n o m i c shocks specific
to this company .
Headline : { headline }
Respond with a single number between 0 and 1.
27

## Trang 28

B.2 Fact Extraction Prompt
The following prompt is used by EXTRACTFACTSto convert a raw headline into a pinnable fact
sentence for the wiki.
Listing 2: Fact extraction prompt (exact text).
System :
Extract facts co nc is ely . Respond with one sentence only .
User :
Extract the single most i mpo rt an t fin an ci al fact from this
news about { ticker }:
{ headline }
B.3 Wiki Compilation Prompt
Used by BATCHWICER to compile a set of extracted facts into a coherent wiki section.
Listing 3: Wiki compilation prompt (exact text).
System :
You are a fi na nc ia l e n c y c l o p e d i a editor . Write concise ,
factual wiki entries .
User :
Compile the fo ll ow in g news about { entity } into a wiki section
covering key events , fi na nc ia l performance , and outlook .
200 -300 words , e n c y c l o p e d i a style .
Recent news :
{ h e a d l i n e s _ l i s t }
28