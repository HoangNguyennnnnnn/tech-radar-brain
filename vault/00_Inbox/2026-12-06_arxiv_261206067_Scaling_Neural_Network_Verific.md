---
type: paper
created: 2026-12-06
tags:
- type/paper
- type/web-capture
status: draft
confidence: low
source: https://arxiv.org/abs/2612.06067
arxiv: '2612.06067'
authors:
- Lei Huang
- Yifei Li
- Xuanle Li
- Raghav Chandrasekar
- Robert Bates
- Xiangru Zhong
- Linshu Yang
- Ketan Bhardwaj
- Huan Zhang
fulltext: true
wiki_status: ingested
ingested_at: '2026-12-06'
ingested_hash: 052432041d19f348e356c27d58b60744b09726f1
---

# Scaling Neural Network Verification with Distributed $\alpha\beta$-CROWN

> Nguồn: https://arxiv.org/abs/2612.06067 · arXiv:2612.06067
> Lei Huang, Yifei Li, Xuanle Li, Raghav Chandrasekar, Robert Bates, Xiangru Zhong, Linshu Yang, Ketan Bhardwaj, Huan Zhang · 2026-12-03 · 24 pages, 17 figures, 19 tables

## Abstract

Neural network verification provides formal guarantees on model behavior, yet hard verification problems still take hours to days because state-of-the-art verifiers cannot make effective use of the many GPUs available today. The core components in neural network verifiers, including bound propagation and branch-and-bound, are challenging for scaling: bound propagation produces linear bounds far larger than the network itself, and branch-and-bound explores a search tree that is unpredictable and revealed only at runtime. We present Distributed $\alpha\beta$-CROWN, which parallelizes bound propagation across GPUs by bounding objectives, keeps the memory of $\alpha$-CROWN's slope optimization bounded across its dependent bound passes, and scales branch-and-bound with a global search frontier that decouples the order of domains from their data. On 32 NVIDIA B200 GPUs, Distributed $\alpha\beta$-CROWN certifies Lyapunov neural controllers about $30\times$ faster, reducing verification time from up to two days to 90 minutes, and accelerates CROWN bound computation on VGGNet by about $27\times$. With eight GPUs, parallel $\alpha$-CROWN certifies five new VGGNet robustness properties on which $\alpha$-CROWN runs out of memory on one GPU. On 24 L40S GPUs, parallel CROWN accelerates bound computation on a 450M-parameter vision-language-action model by $20\times$, certifying that the actions of SmolVLA stay within $2\times10^{-3}$ of their nominal values under $\ell_\infty$ perturbations of radius $10^{-4}$ to the robot state.

## Toàn văn (arXiv HTML)

marginparsep has been altered. topmargin has been altered. marginparwidth has been altered. marginparpush has been altered. 

The page layout violates the ICML style. 

Please do not change the page layout, or include packages like geometry,
savetrees, or fullpage, which change it for you. 

We’re not able to reliably undo arbitrary changes to the style. Please remove
the offending package(s), or layout-changing commands and try again. 

Scaling Neural Network Verification with Distributed $\alpha\beta$ -CROWN 

Lei Huang * 1 Yifei Li * 1 Xuanle Li * 1 Raghav Chandrasekar * 1 Robert Bates 2 Xiangru Zhong 1 Linshu Yang 1 Ketan Bhardwaj 3 Huan Zhang 1 

† † footnotetext: * Equal contribution 1 University of Illinois at Urbana-Champaign 2 Center for Scientific Software Engineering, Georgia Institute of Technology 3 College of Computing, Georgia Institute of Technology.
Correspondence to: Lei Huang <leih5@illinois.edu>, Huan Zhang <huan@huan-zhang.com>. Preprint. ## 1 Introduction 
Neural network verification provides formal guarantees on model behavior,
yet hard verification problems still take hours to days or even run out of
memory, because state-of-the-art verifiers cannot make use of the many GPUs available
today. On one GPU, certifying a single Lyapunov neural
controller ( Li et al., 2025 ) with the state-of-the-art verifier
$\alpha\beta$ -CROWN ( Wang et al., 2021 ) takes 12 to 47 hours, or fails to address
safety-critical large foundation models such as vision-language-action models due to both memory and compute bottlenecks.
Inside $\alpha\beta$ -CROWN are two major components, CROWN ( Zhang et al., 2018 ; Xu et al., 2021 ) bounds a network’s outputs over given region of inputs. Branch-and-bound (BaB) repeatedly splits input regions, called domains, and feed them to ( $\alpha$ -)CROWN engine to compute bounds,
until every domain is verified. Both parts need to scale to multi-GPUs to
address emerging applications of neural network verification. 

Prior exploration ( Vorobyov & Ilyushin, 2026 ) parallelizes CROWN across GPUs by transferring the tensor parallelism technique
to CROWN parallelization, but with limited success: it parallelizes an inexact and weaker
version of CROWN and the experiments show limited scalability.
Indeed, it is challenging to directly apply common parallel paradigms (e.g., common approaches to parallelize large language models) to CROWN,
because those techniques mainly focus on the forward or the backward computation
of the network itself, which does not directly apply to CROWN’s main compute and memory bottleneck: linear bound propagation of
linear coefficients ( $A$ ) matrices (details in section 2 ), which follows a special recursive computation pattern. 

As a widely used enhancement of CROWN, $\alpha$ -CROWN ( Xu et al., 2021 ) tightens CROWN’s
bounds by optimizing the relaxation parameters $\alpha$ on top of CROWN. To our knowledge,
while multi-GPU exploration exists Vorobyov & Ilyushin (2026) ,
it has never been parallelized with good efficiency and speedup. Parallelizing
$\alpha$ -CROWN poses one additional challenge:
The bound optimization process requires gradients for the entire bound propagation, so all intermediate linear bounds must be retained; simply sharding memory by layer is ineffective because memory requirements per layer can vary widely in CROWN due to its recursive structure. 

Besides bound-propagation algorithms such as CROWN and $\alpha$ -CROWN, modern neural network verification also relies heavily on branch-and-bound (BaB) to solve hard verification problems and achieve completeness.
Scaling BaB for neural network verification
with a distributed system of GPUs is not studied, to the best of our knowledge.
BaB in neural network verification has a dynamic and unpredictable search tree,
which only reveals its search at runtime and causes load imbalance across workers.
We studied multiple baselines on scaling BaB and revealed interesting starvation and serialization issues without advanced system design. 

We address these challenges with Distributed $\alpha\beta$ -CROWN ,
which builds on the winning verifier,
$\alpha\beta$ -CROWN, in VNN-COMPs ( Müller et al., 2022a ; Brix et al., 2023 ) . We scale all core verification components, including
CROWN, $\alpha$ -CROWN, and branch-and-bound across GPUs
(Figure 1 ). Our contributions are: 

• We present Objective-Parallel CROWN, the first multi-GPU
parallelization of exact CROWN. It speeds up CROWN on VGGNet by
$27\times$ on 32 GPUs (Table 4 ) and, for the
first time, certifies properties of a modern vision-language-action model of 450 million parameters
(Table 6 ). 

• We present Parallel $\alpha$ -CROWN, the first multi-GPU
parallelization of $\alpha$ -CROWN, which reduces its peak memory with
gradient checkpointing ( Chen et al., 2016 ) . It certifies five
VGGNet properties on which $\alpha$ -CROWN runs out of memory on one GPU
(Table 5 ). 

• We present Scalable BaB and analyze how BaB behaves at scale. On
32 GPUs, we verified Lyapunov neural controllers up to $31\times$ 
faster and hardened VNN-COMP benchmarks up to $24\times$ faster
(Tables 2 and 3 ). 

• We open-source a hard-enough benchmark for evaluating verifiers
at scale, introducing formal verification of neural networks to the systems community
as a new class of workloads. 

Figure 1: System overview. (a) Parallel CROWN and $\alpha$ -CROWN
(Tables 4 and 5 ); memory is
the per-GPU peak. (b) Scalable BaB
(Tables 2 and 3 ). The experiments in this paper evaluate the two
panels separately. 
## 2 Preliminary 
We introduce NNV as a bounding problem, then describe the $A$ matrices
and linear bound propagation passes that form CROWN’s computational workload. 

### 2.1 Neural Network Verification 
Neural network verification (NNV) checks whether a property holds for every input in a given domain. We consider properties expressed
as bounds on linear combinations of network outputs. 

Definition 1 (NNV as a bounding problem) . Given network outputs $\mathbf{o}(\mathbf{x})\in\mathbb{R}^{n_{\mathrm{out}}}$ ,
an input domain $\mathcal{X}$ , and a specification matrix
$\mathbf{C}\in\mathbb{R}^{m\times n_{\mathrm{out}}}$ , define the bounding objectives $\mathbf{g}(\mathbf{x}):=\mathbf{C}\mathbf{o}(\mathbf{x})$ .
The bounding problem computes numerical bounds
$\boldsymbol{\ell},\mathbf{u}\in\mathbb{R}^{m}$ satisfying 

$\boldsymbol{\ell}\leq\mathbf{g}(\mathbf{x})\leq\mathbf{u},\qquad\forall\mathbf{x}\in\mathcal{X}.$ (1) 
All inequalities are entrywise. 

For a property $\mathbf{g}(\mathbf{x})\geq\mathbf{0}$ ,
$\boldsymbol{\ell}\geq\mathbf{0}$ certifies it; a negative lower bound can leave
it unresolved. Appendix J.1 gives a robustness example. 

### 2.2 Linear Bound Expressions and $A$ Matrices 
CROWN ( Zhang et al., 2018 ) computes these bounds by maintaining linear bound expressions , whose coefficients are the $A$ matrices. 

Definition 2 (Linear bound expression and $A$ matrix) . Given the bounding objectives
$\mathbf{g}(\mathbf{x})\in\mathbb{R}^{m}$ and input
domain $\mathcal{X}$ of an NNV problem (Definition 1 ),
let $\mathbf{h}(\mathbf{x})\in\mathbb{R}^{n_{t}}$ denote the target neurons , all neurons of one layer of that network,
possibly the input or output. The lower and upper linear bound expressions of $\mathbf{g}$ over
$\mathbf{h}$ must satisfy the invariant inequality 

$\begin{aligned} \mathbf{g}(\mathbf{x})&\geq\underline{\mathbf{A}}\mathbf{h}(\mathbf{x})+\underline{\mathbf{d}},\\ \mathbf{g}(\mathbf{x})&\leq\overline{\mathbf{A}}\mathbf{h}(\mathbf{x})+\overline{\mathbf{d}},\end{aligned}\quad\forall\mathbf{x}\in\mathcal{X}.$ (2) 
The coefficients $\underline{\mathbf{A}},\overline{\mathbf{A}}\in\mathbb{R}^{m\times n_{t}}$ 
are the $A$ matrices ; $\underline{\mathbf{d}},\overline{\mathbf{d}}\in\mathbb{R}^{m}$ 
are their offsets. Each pair $(\underline{\mathbf{A}},\underline{\mathbf{d}})$ or $(\overline{\mathbf{A}},\overline{\mathbf{d}})$ specifies a
linear bound expression. Underlines and overlines distinguish lower
and upper bounds. 

An $A$ matrix has one row per bounding objective and one column per
target neuron (Figure 2 ). Row
$\underline{\mathbf{a}}_{j}^{\top}$ and offset $\underline{d}_{j}$ bound objective
$g_{j}$ ; coefficient $\underline{A}_{ji}$ weights neuron
$h_{i}$ . 

Figure 2: An $A$ matrix. Row $j$ (blue) and offset
$\underline{d}_{j}$ bound objective $g_{j}$ . Columns weight the
target neurons $\mathbf{h}$ . The upper pair $(\overline{\mathbf{A}},\overline{\mathbf{d}})$ has the
same shapes. #### Batching. 
A verifier processes $B$ independent domains together, such
as subproblems produced by branch-and-bound ( Bunel et al., 2018 ) .
Each domain has its own $A$ matrices, offsets, and intermediate bounds.
Stacking the matrices gives a tensor of shape
$[m,B,n_{t}]$ : objectives, domains, and
target neurons (Figure 15 ). Appendix J.5 gives further
details. 

### 2.3 CROWN and $\alpha$ -CROWN 
CROWN computes bounds by linear bound propagation ( Wong & Kolter, 2018 ; Weng et al., 2018 ; Zhang et al., 2018 ; Singh et al., 2019b ) : it repeatedly replaces the
target neurons $\mathbf{h}(\mathbf{x})$ while updating the $A$ 
matrices and offsets to preserve the invariant inequality (Equation ( 2 )) for every
$\mathbf{x}\in\mathcal{X}$ . At every stage, each $A$ matrix and its
offset must define a valid linear bound expression. The objectives and row
count stay fixed; the column count follows the chosen target layer. 

The pass moves the target from the output to the input one layer at a
time. It starts with the seed $\underline{\mathbf{A}}=\overline{\mathbf{A}}=\mathbf{C}$ and $\underline{\mathbf{d}}=\overline{\mathbf{d}}=\mathbf{0}$ , which satisfies the
invariant inequality with equality because
$\mathbf{g}=\mathbf{C}\mathbf{o}$ . 

#### Bound backward. 
For an NNV problem, let $\mathbf{h}=f(\mathbf{h}^{\prime})$ , where
$\mathbf{h}^{\prime}\in\mathbb{R}^{n_{t^{\prime}}}$ denotes the neurons of the preceding
layer. Suppose $(\underline{\mathbf{A}},\underline{\mathbf{d}})$ and $(\overline{\mathbf{A}},\overline{\mathbf{d}})$ are valid linear bound
expressions over $\mathbf{h}$ .
Valid expressions $(\underline{\mathbf{A}}^{\prime},\underline{\mathbf{d}}^{\prime})$ and $(\overline{\mathbf{A}}^{\prime},\overline{\mathbf{d}}^{\prime})$ over $\mathbf{h}^{\prime}$ 
can be computed by 

$\boxed{\begin{aligned} \underline{\mathbf{A}}^{\prime}&:=\operatorname{clampmult}(\underline{\mathbf{A}};\mathbf{R}^{-},\mathbf{R}^{+}),\\ \underline{\mathbf{d}}^{\prime}&:=\underline{\mathbf{d}}+\operatorname{clampmult}(\underline{\mathbf{A}};\mathbf{b}^{-},\mathbf{b}^{+}),\\[3.0pt] \overline{\mathbf{A}}^{\prime}&:=\operatorname{clampmult}(\overline{\mathbf{A}};\mathbf{R}^{+},\mathbf{R}^{-}),\\ \overline{\mathbf{d}}^{\prime}&:=\overline{\mathbf{d}}+\operatorname{clampmult}(\overline{\mathbf{A}};\mathbf{b}^{+},\mathbf{b}^{-}).\end{aligned}}$ (3) 
with 

$\operatorname{clampmult}(\mathbf{A};\mathbf{P},\mathbf{N}):=\max(\mathbf{A},0)\,\mathbf{P}+\min(\mathbf{A},0)\,\mathbf{N},$ 
where $\max$ and $\min$ act entrywise, and
$\mathbf{R}^{\pm}\in\mathbb{R}^{n_{t}\times n_{t^{\prime}}}$ and
$\mathbf{b}^{\pm}\in\mathbb{R}^{n_{t}}$ are any matrices and
vectors satisfying, throughout $\mathcal{X}$ , 

$\mathbf{R}^{-}\mathbf{h}^{\prime}+\mathbf{b}^{-}\leq f(\mathbf{h}^{\prime})\leq\mathbf{R}^{+}\mathbf{h}^{\prime}+\mathbf{b}^{+}.$ (4) 
The rule is row-independent : each row of $\underline{\mathbf{A}}^{\prime}$ , $\underline{\mathbf{d}}^{\prime}$ ,
$\overline{\mathbf{A}}^{\prime}$ , $\overline{\mathbf{d}}^{\prime}$ depends only on the same row of $\underline{\mathbf{A}}$ , $\underline{\mathbf{d}}$ , $\overline{\mathbf{A}}$ , $\overline{\mathbf{d}}$ .
The proof is in Appendix J.3.1 . 

#### Bound Concretization. 
Once valid expressions $(\underline{\mathbf{A}},\underline{\mathbf{d}})$ and $(\overline{\mathbf{A}},\overline{\mathbf{d}})$ over the input
$\mathbf{x}$ are obtained, the invariant inequality
$\underline{\mathbf{A}}\mathbf{x}+\underline{\mathbf{d}}\leq\mathbf{g}(\mathbf{x})\leq\overline{\mathbf{A}}\mathbf{x}+\overline{\mathbf{d}}$ 
holds throughout $\mathcal{X}$ . Bound concretization returns numerical bounds 

$(\boldsymbol{\ell},\mathbf{u}):=\operatorname{concretize}_{\mathcal{X}}(\underline{\mathbf{A}},\underline{\mathbf{d}},\overline{\mathbf{A}},\overline{\mathbf{d}}),$ (5) 
satisfying $\boldsymbol{\ell}\leq\mathbf{g}(\mathbf{x})\leq\mathbf{u}$ 
for every $\mathbf{x}\in\mathcal{X}$ . Concretization is also
row-independent; its formulas and proof are in
Appendix J.2.1 . 

#### Intermediate bounds. 
Linear bound propagation requires the bounds of non-linear layer’s pre-activation value,
named intermediate bounds for bound backward, to construct $\mathbf{R}^{\pm}$ and $\mathbf{b}^{\pm}$ .
Those pre-activation values are bounded using another linear bound propagation pass in a recursive manner.
CROWN obtains intermediate bounds through
multiple linear bound propagation passes. To bound a layer’s
inputs, it runs a pass over the network prefix ending at those
neurons, seeded with the identity $\mathbf{I}$ : each row selects one
neuron as its objective. That pass can itself require bounds from
earlier prefixes. CROWN resolves these dependencies recursively,
then runs the final pass seeded with $\mathbf{C}$ ,
reusing intermediate bounds already computed.
Each pass has its own objectives and $A$ matrices; later passes consume
its resulting bounds vector only, therefore $A$ matrices from different passes never co-exist.
Figure 12 illustrates these dependencies, which parallel CROWN also preserves. 

#### $\alpha$ -CROWN. 
$\alpha$ -CROWN ( Xu et al., 2021 ) tightens CROWN’s bounds by
optimizing the relaxation slopes while keeping the network weights
fixed. 

As shown in Figure 14 , for a ReLU whose input interval crosses zero, every
$\alpha\in[0,1]$ defines a valid lower relaxation.
$\operatorname{ReLU}(z)\geq\alpha z$ . $\alpha$ -CROWN makes these slopes
optimizable; they can differ by objective, domain, and target pass
(Appendix J.4 ). With $\alpha$ fixed, a
bound pass follows CROWN’s backward rules, using the selected slopes at
each ReLU. Intermediate passes provide the pre-activation bounds needed
by subsequent passes, so all intermediate passes’ alpha gradients are accessible. 

$\alpha$ -CROWN maximizes the final pass’s lower bound $\ell_{jb}$ of each objective $j$ on each domain $b$ 
(Equation 6 ); Figure 9 shows them rising over iterations. 

$\max_{0\leq\alpha\leq 1}\ \sum_{j,b}\ell_{jb}(\alpha).$ (6) 

### 2.4 Branch-and-Bound 
Branch-and-bound (BaB) resolves properties that one bound computation
leaves open by splitting the input domain or activation domain into smaller domains ( Wang et al., 2021 ) , whose bounds are tighter ( Bunel et al., 2018 ) . Each split adds an input or
activation constraint, so the domains form a search tree rooted at
$\mathcal{X}$ (Figure 3 ). 

A single BaB worker proceeds in steps. Each step claims a batch of unresolved domains,
splits them, and bounds all children together as one GPU batch. A child
that satisfies the property (e.g. lower bound is nonnegative) is pruned; the other children join the (search) frontier , the set of unresolved domains. A visiting order decides
which frontier domains the next step claims. Verification succeeds when
the frontier is empty, and a valid counterexample disproves the property. 

Three properties of this workload shape a scalable design
(Section 3.4 ). The tree is discovered only at runtime,
and its branches close at different depths, so the work is unpredictable. The
frontier grows and shrinks during the search, so the number of domains
available to bound changes over time. And each domain carries its bounds
and split constraints, which requires large data movement between the frontier and the GPU. 

Figure 3: Branch-and-bound on a one-dimensional domain. The tree is above the objective and illustrative lower bounds
(dashed for split nodes). Splitting C (blue) forms one batch:
C 0 is pruned and C 1 joins the frontier. They collectively raise the
lower bound of the bounding objective. 

## 3 Method 
Table 1: Components of Distributed $\alpha\beta$ -CROWN. 
| | CROWN | $\alpha$ -CROWN | BaB |
|---|---|---|---|
| Input | Network and domains | Network and domains | Property |
| Outputs | Bounds | Tighter bounds | Verdict |
| Parallel axis | Bounding objectives | Bounding objectives | Domains |
| Scales | Network size | Network size | BaB search |
| Experiments | Tables 4 , 6 | Table 5 | Tables 2 , 3 | 
### 3.1 Overview 
Distributed $\alpha\beta$ -CROWN has three components. They are separate
algorithms that address different aspects of the scalability of
verification; Table 1 compares them. 

Objective-Parallel CROWN (Section 3.2 )
speeds up CROWN on models and properties for which single-GPU CROWN takes
prohibitively long. It produces the same bounds as single-GPU CROWN, up to
floating-point error. $\alpha$ -CROWN produces tighter bounds through
optimization but consumes more memory. Parallel $\alpha$ -CROWN (Section 3.3 )
runs $\alpha$ -CROWN on multiple GPUs, enabling $\alpha$ -CROWN at a larger
scale. It reduces peak memory with gradient
checkpointing ( Chen et al., 2016 ; Jain et al., 2020 ) and shards $\alpha$ 
and its optimizer states across GPUs. 

Unlike the previous two, which parallelize a single ( $\alpha$ -)CROWN
computation, Scalable BaB (Section 3.4 ) scales
the branch-and-bound search with a distributed system. BaB workers
collectively work on the same search frontier through a shared domain
supplier. Each BaB worker internally invokes CROWN to solve a
batch of domains. 

### 3.2 Objective-Parallel CROWN 
Figure 4: Parallel linear bound propagation. (a) One pass
propagates $A$ matrices through the network; each is released once the
next is computed. (b) With $\alpha$ as an operand of the ReLU bound
backward, all subsequent $A$ matrices are kept for the gradient. (c) Two
GPUs each propagate $m/2$ of the $m$ bounding objectives and gather the
bounds at the end. (d) With $\alpha$ , each GPU keeps the sliced $\alpha$ of its
own objectives; shared $\alpha$ is duplicated and its gradient all-reduced. #### Parallel Linear Bound Propagation. 
Bounding objectives admit independent row-wise back-substitution.
We distribute these rows across GPUs
and gather bounds at the end. Moreover,
the underlying neural network parameters are not the bottleneck of memory since
the A matrices dominate the memory usage of any parameter: each has $B\times m$ rows, one per domain and bounding objective.
Therefore, the weights of underlying neural network are duplicated across GPUs and the
linear bound propagation is independently parallelizable along the row axis, which is the bounding objectives axis.
Figure 4 (c)
illustrates parallel linear bound propagation. $G$ GPUs split $m$ bounding objectives into $G$ parts, each receiving
$m/G$ rows of the A matrix, and perform linear bound propagation independently.
The bounds are gathered at the end using an AllGather collective communication after concretize. The communication of
parallel linear bound propagation is particularly low because it avoids the communication of major A matrices;
only initial A matrices and final concretized bounds need communication. 

The memory usage of parallel linear bound propagation is further controlled by performing linear bound propagation
in a chunked manner, which means bounding objectives are chunked before performing independent
linear bound propagation on each GPU, further reducing the peak memory of parallel linear bound propagation.
In addition, the A matrices of linear bound propagation are transient, meaning the precedent A matrix could
be replaced after it performs bound backward. 

Figure 5: Objective-parallel CROWN. Each bound pass is split between
GPU 0 (blue) and GPU 1 (orange). $A$ matrices stay on their
GPUs; green paths carry intermediate bounds to the passes that
depend on them. 
#### From Parallel Passes to Parallel CROWN. 
Parallelizing CROWN essentially means replacing every linear bound propagation passes with
parallel linear bound propagation passes. Parallel CROWN preserves the identical structure of
linear bound propagation passes. The intermediate bounds that CROWN requires already duplicate on all GPUs
since parallel linear bound propagation performs the AllGather collective communication over obtained
bounds. 

The total amount of communication of entire CROWN procedure is the sum of initial scatter of the initial $A$ matrix
plus the gathering of concretized intermediate bounds. The intermediate parallel linear bound propagation
doesn’t need the communication of initial A matrices because the initial A matrices of intermediate parallel
linear bound propagation are identities. 

The peak memory usage of parallel CROWN is up to the peak memory usage of any single parallel linear bound propagation
pass because different linear bound propagation passes are performed one by one.
Within a pass, each GPU propagates its bounding objectives in chunks
of $k$ , one chunk at a time. For simplicity, we set a fixed cap $k$ for
all intermediate layers. The peak memory per GPU is 

$M_{\text{CROWN}}=M_{\text{net}}+M_{\text{bounds}}+\max_{s}M_{s}(k),$ (7) 
where $M_{\text{net}}$ and $M_{\text{bounds}}$ are the network weights
and the intermediate bounds, duplicated on every GPU, and $M_{s}(k)$ is the
peak memory of linear bound propagation for one chunk of pass $s$ . No term
depends on the number of GPUs $G$ : more GPUs give each GPU fewer chunks,
which shortens the time but not the peak. The chunk size $k$ sets the
peak (Appendix K.3 ). 

### 3.3 Parallel $\alpha$ -CROWN 
#### Parallel Linear Bound Propagation with $\alpha$ . 
Parallel linear bound propagation with $\alpha$ splits the bounding
objectives across GPUs as parallel linear bound propagation does
(Figure 4 d), and each GPU keeps the
$\alpha$ of its own objectives with its gradient and optimizer states.
Per-objective $\alpha$ is sliced this way. Shared $\alpha$ is not: one
slope vector serves several objectives, such as all objectives of an
intermediate pass or of one convolution channel. A shared vector used by
objectives on several GPUs is duplicated on each of them, and an
All-Reduce sums its gradient (Appendix L.1 ). 

Figure 6: Gradient checkpointing for parallel $\alpha$ -CROWN. Intermediate-bound gradients accumulate from dependent passes
and are summed across GPUs before recomputing and differentiating
the producing pass. Backward computes gradients with respect
to $\alpha$ for optimization. 
#### From Passes with $\alpha$ to Parallel $\alpha$ -CROWN. 
Parallelizing alpha-CROWN is more than replacing every linear bound propagation with $\alpha$ 
with its parallel counter part. The key differences between alpha-CROWN and CROWN are two fold:
(i) the optimizable $\alpha$ keeps transient A matrices alive for the backward gradient computation.
(ii) all linear bound propagation passes’ A matrices are kept alive at the same time instead of one pass at
a time as is the case in CROWN. Since alpha-CROWN requires linear bound propagation passes as many as non-linear
layers of the network, the memory cost of alpha-CROWN is prohibitive. 

Per-pass gradient backward (Figure 6 )
checkpoints the bounds and keeps only one pass’s differentiation graph alive.
Starting from the loss, it differentiates the final pass, then visits earlier
passes in reverse order. At each checkpoint, it accumulates all incoming
gradients, applies AllReduce across GPUs, and recomputes and differentiates
the pass, one chunk at a time, using saved bounds and unchanged $\alpha$ . It releases each graph
before continuing.
This schedule is inspired by gradient checkpointing ( Chen et al., 2016 ) and tensor rematerialization ( Jain et al., 2020 ) . 

The peak memory usage of parallel $\alpha$ -CROWN is therefore up to that
of any single parallel linear bound propagation with $\alpha$ pass, as in
parallel CROWN, at the cost of recomputing each intermediate pass once per
iteration. Adding the duplicated and sliced $\alpha$ to Eq. 7 ,
the peak memory per GPU is 

$\displaystyle M_{\alpha\text{-CROWN}}={}$ $\displaystyle M_{\text{net}}+M_{\text{bounds}}+M_{\alpha}^{\text{dup}}$ (8) $\displaystyle+\frac{M_{\alpha}^{\text{sliced}}}{G}+\max_{s}M^{\alpha}_{s}(k),$ 
where $M_{\alpha}^{\text{dup}}$ and $M_{\alpha}^{\text{sliced}}$ are the
memory of the duplicated and the sliced $\alpha$ with their gradients and optimizer
states, $M_{\text{bounds}}$ also counts the gradients accumulated at the
boundaries, and $M^{\alpha}_{s}(k)$ is the memory of the activated $A$ 
matrices of one chunk of pass $s$ . Only the sliced $\alpha$ term shrinks as GPUs
are added; the rest is set by the network and the chunk size $k$ 
(Appendix L.3 ).
The gradients are identical to those of single-GPU $\alpha$ -CROWN up to
floating-point summation order (proof in
Appendix L.2 ). Beyond the communication
of parallel CROWN, each iteration only all-reduces the gradients of
the duplicated $\alpha$ and the accumulated boundary gradients;
$A$ matrices are never communicated. 

### 3.4 Scalable Branch-and-Bound 
Figure 7: Per-worker lists and a shared frontier on CIFAR-100. (a) With per-worker lists and work sharing (27 L40S GPUs), some workers
starve (white) while the total frontier stays large. (b) With a shared
frontier, a few large claims still leave other workers idle unless a
dynamic batch size caps each claim. Figure 8: System design for scalable branch-and-bound. (a) The D3L controller keeps block descriptors (address and unclaimed
count) and serializes pushes and claims.
(b) Per-machine object stores hold the domain data.
(c) Workers fetch domains by address, locally or across machines,
bypassing the controller. BaB is a dynamic workload. Its domains are created during the search,
and the work behind each is unknown when it is assigned: one domain may be
certified after a single split while another opens a subtree of
thousands, and the two can rarely be told apart in advance. The
embarrassingly parallel baseline
runs several BaB workers, each of which repeatedly claims a batch of
domains from its own domain list, bounds the batch on its GPU, and pushes
the unresolved children back. Workers whose subtrees close early run out
of work while others still hold many pending domains, so the load easily
becomes imbalanced. 

Work sharing, the common remedy, moves pending domains from busy workers
to idle ones, but it scales poorly on this workload
(Appendix C ). Its problem is not idle time
but fragmentation: the frontier remains split into one list per worker,
and each worker forms its batches from its own list. Because the number of
children a worker gets back varies from round to round, the lists drift
apart until a few of them hold most of the pending domains and most
workers hold less than a full batch (Figure 7 a). Such a
frontier is hard to schedule: work sharing reacts only after a list runs
low, and keeping every list full would require moving domains before the
search reveals where they are needed. Workers then stay busy but bound
small batches, paying the fixed cost of each bound computation more often,
and the effect grows as the frontier is split among more workers. We
therefore keep one global frontier, so that every published child can be
claimed by whichever worker claims next and a batch is small only when the
whole frontier is small. Domains are claimed in LIFO order, the most
recently published first, as in serial
$\alpha\beta$ -CROWN ( Wang et al., 2021 ) . 

We implement this design in three parts, shown in
Figure 8 : the Disaggregated Distributed
Domain List (D3L) , which holds the global frontier; dynamic batch sizing , which adapts the size of
each claim to the frontier; and optional asynchronous pipelining , which overlaps the stages of each worker. 

#### Disaggregated Distributed Domain List. 
D3L consists of a control plane, which schedules the domains, and a data
plane, which stores them (Figure 8 ). The
control plane is a single controller that orders the frontier with a stack
of block descriptors, each holding the address of a block of domains and
its count of unclaimed domains. The data plane consists of the Ray object
stores ( Moritz et al., 2018 ) on the workers’ machines: the domains of each
batch form one immutable block in the store of the machine that produced
them, and workers fetch blocks directly. We
separate the two planes because the controller serializes every claim and
push, while the data of a domain is large: in BaB with activation splits Wang et al. (2021) , each domain carries its bounds, slopes, and split history,
19 KB to 1.45 MB in total, whereas the controller needs 8–9 B of metadata per
domain
(Appendix F ). If the controller also carried the
data, the transfers of different workers would queue behind one another
as workers are added. Within a block, the split histories of the domains are kept as dense arrays with one row per domain, like the bounds and slopes, so workers move, split, and select a batch with array operations. 

Combined together, the two planes serve each round of a worker in six
steps. (1) The worker asks the controller for up to $c$ domains
(Section 3.4 ). (2) The controller atomically reserves
the unclaimed suffix of the top block, continuing into older blocks if
needed, and lowers their counts. (3) It returns each block’s address with
the reserved row range. (4) The worker fetches these blocks, locally or
remotely, slices out its rows, and bounds the batch. (5) It writes the
unresolved children as a new immutable block into its own object store.
(6) It sends the block’s address and size to the controller, which pushes
a descriptor on top of the stack and acknowledges the publication. A worker
whose claim returns nothing reports itself idle, and the search ends when
the stack holds no unclaimed domain and every worker is idle. 

#### Dynamic Batch Size. 
A global frontier removes fragmentation, yet there is a second source of
waste.
When the frontier is narrow, at the start and end of a search or whenever
most children are pruned, a few large claims can take all of it while
other workers wait (Figure 7 b). Small claims spread a
narrow frontier over more GPUs but pay the fixed cost of a bound
computation more often; large claims amortize that cost but can leave GPUs
idle. The controller therefore caps the number $c$ of domains each claim
returns and moves the cap with the idle reports it receives: it lowers $c$ 
while many workers wait and raises it, up to each worker’s memory limit,
while few wait and domains remain pending. A wide frontier thus gets full
batches, and a narrow one is shared among more workers at some cost in
batch efficiency. 

#### Asynchronous Pipelining. 
A BaB round has three stages, and only one of them keeps the GPU busy.
In pre-processing, the worker claims a batch and fetches its blocks; in the
solve stage, it runs $\alpha\beta$ -CROWN on the batch; in
post-processing, it prunes the certified children and publishes the rest.
Run one after another, pre- and post-processing leave the GPU idle. 

Asynchronous Pipelining (AP) hides this idle time by overlapping the
stages of consecutive batches within each worker. The stages depend on
each other only within a batch, so a worker can solve a batch while it
pre-processes the next batch and post-processes the previous one. Pre- and
post-processing are then fully hidden whenever each takes no longer than
solving, which is the common case because the solve stage dominates a
round. Each worker runs the three stages on separate threads in
free-threaded Python, so the CPU stages do not hold an interpreter lock
that the solve stage needs to launch its GPU kernels. Every batch in
flight stays claimed until its children are published, so the search
cannot end while one is in flight. 

## 4 Experiments 
### 4.1 Verifying Lyapunov Neural Controllers 
Table 2: Verifying Lyapunov neural controllers. One-GPU BaB time and speedup over one GPU to certify each controller. 
| | Time (s) | Speedup over 1 GPU | Speedup over 1 GPU | Speedup over 1 GPU |
|---|---|---|---|---|
| Controller | 1 GPU | 8 GPUs | 16 GPUs | 32 GPUs |
| Cartpole 1 | 72,345 | 7.64 $\times$ | 15.13 $\times$ | 29.88 $\times$ |
| Cartpole 2 | 42,725 | 7.60 $\times$ | 14.99 $\times$ | 29.60 $\times$ |
| Cartpole 3 | 61,088 | 7.61 $\times$ | 15.11 $\times$ | 29.83 $\times$ |
| Cartpole 4 | 99,534 | 7.69 $\times$ | 15.20 $\times$ | 29.88 $\times$ |
| 2D quadrotor 1 | 54,448 | 7.89 $\times$ | 15.63 $\times$ | 30.80 $\times$ |
| 2D quadrotor 2 | 150,889 | 7.81 $\times$ | 15.55 $\times$ | 30.88 $\times$ |
| 2D quadrotor 3 | 167,480 | 7.87 $\times$ | 15.60 $\times$ | 31.07 $\times$ |
| 2D quadrotor 4 | 76,477 | 7.88 $\times$ | 15.65 $\times$ | 30.91 $\times$ | 
Distributed $\alpha\beta$ -CROWN turns the certification of Lyapunov
neural controllers from searches of up to two days into ones that finish
within 90 minutes. A Lyapunov neural
controller ( Yang et al., 2024 ) pairs a neural controller with a
learned Lyapunov function $V$ , and certifying it
means proving that $V$ decreases along the closed-loop dynamics over a
region of states. We verify four Cartpole and four 2D-quadrotor
controllers of Li et al. (2025) . For the 2D quadrotor, we verify the
same region as Li et al. (2025) , who report 29 hours with
$\alpha\beta$ -CROWN on one GPU; we certify all four controllers in 30
to 90 minutes on 32 GPUs (distributed on 4 nodes with 8 GPUs each). 

Each certificate requires a long input-split search: 12 to 47 hours on one
GPU (Table 2 ). On 32 GPUs, every controller is
certified in 24 to 90 minutes, $29.60$ – $31.07\times$ faster, and scaling
stays near linear at 8 and 16 GPUs. Every controller visits the
same number of domains within 0.3% at every GPU count. Input-split
domains carry only 88 B, so here local lists with work sharing come
within $1.09\times$ of D3L (Appendix C ). 

### 4.2 Scaling on VNN-COMP Benchmarks 
Table 3: Scaling on VNN-COMP benchmarks. Mean one-GPU BaB time and speedup over one GPU; instances are grouped by one-GPU time. The throughput row gives sustained domains/s in place of time. 
| | | Time (s) | Speedup over 1 GPU | Speedup over 1 GPU | Speedup over 1 GPU |
|---|---|---|---|---|---|
| Group | Cases | 1 GPU | 8 GPUs | 16 GPUs | 32 GPUs |
| CIFAR-100 | CIFAR-100 | CIFAR-100 | CIFAR-100 | CIFAR-100 | CIFAR-100 |
| Shorter | 7 | 884 | 6.08 $\times$ | 9.77 $\times$ | 12.43 $\times$ |
| Middle | 7 | 1,399 | 7.19 $\times$ | 12.06 $\times$ | 16.26 $\times$ |
| Longer | 7 | 2,118 | 8.59 $\times$ | 14.72 $\times$ | 21.20 $\times$ |
| TinyImageNet | TinyImageNet | TinyImageNet | TinyImageNet | TinyImageNet | TinyImageNet |
| Shorter | 5 | 1,159 | 6.67 $\times$ | 10.28 $\times$ | 13.05 $\times$ |
| Middle | 4 | 1,444 | 8.56 $\times$ | 13.70 $\times$ | 16.72 $\times$ |
| Longer | 4 | 2,246 | 10.23 $\times$ | 18.34 $\times$ | 24.15 $\times$ |
| ViT | ViT | ViT | ViT | ViT | ViT |
| Shorter | 10 | 697 | 4.99 $\times$ | 7.67 $\times$ | 9.85 $\times$ |
| Middle | 9 | 1,353 | 6.58 $\times$ | 10.53 $\times$ | 14.71 $\times$ |
| Longer | 9 | 2,272 | 7.95 $\times$ | 13.60 $\times$ | 19.33 $\times$ |
| CIFAR-100 (unsolved instance for throughput comparison) | CIFAR-100 (unsolved instance for throughput comparison) | CIFAR-100 (unsolved instance for throughput comparison) | CIFAR-100 (unsolved instance for throughput comparison) | CIFAR-100 (unsolved instance for throughput comparison) | CIFAR-100 (unsolved instance for throughput comparison) |
| Throughput | 1 | 1,166 | 8.57 $\times$ | 16.84 $\times$ | 33.29 $\times$ | 
We measure scaling on hardened classical benchmarks from VNN-COMP ( Müller et al., 2022a ; Brix et al., 2023 ) : stronger CIFAR-100 and TinyImageNet
ResNets and ViTs properties with activation-split BaB. We enlarge each input
radius so that a one-GPU search takes 7 to 58 minutes, and group the
instances of each benchmark into thirds by one-GPU time
(Table 3 ). Longer searches scale better: at 32 GPUs,
the longer third is $21.20\times$ , $24.15\times$ , and $19.33\times$ faster on
CIFAR-100, TinyImageNet, and ViT, and the shorter third $12.43\times$ ,
$13.05\times$ , and $9.85\times$ . Every multi-GPU run certifies all 64
instances; one GPU leaves two ViT instances unresolved, so
Table 3 reports the other 62. On a CIFAR-100 instance that stays unresolved, sustained domain
throughput grows $33.29\times$ from one to 32 GPUs. Visited domains
change by at most $1.10\times$ from one to 32 GPUs, so the speedups come
from processing domains faster, not from a smaller search
(Appendix D ). 

All times exclude setup before the search, which Table 8 in
Appendix A reports separately.
Appendices C and H report ablations of the frontier, its storage, and the claim cap, and the
throughput of D3L against a simple global list. Against local lists
with work sharing, D3L is $1.03\times$ faster on one B200 machine and
$1.13\times$ on three, and $1.12\times$ and $1.42\times$ on one and three
L40S machines. Both visit the same domains, but local lists make about
twice as many batch calls, because each worker batches only its own list
(Table 10 ). On eight B200 GPUs, asynchronous pipelining alone reduces BaB
time by $1.15\times$ and is faster on all nine instances tested
(Appendix G ). 

### 4.3 Parallel CROWN on VGGNet 
Table 4: Parallel CROWN on VGGNet. One-GPU bound-computation time, excluding setup, and speedup over one GPU. 
| | Time (s) | Speedup over 1 GPU | Speedup over 1 GPU | Speedup over 1 GPU |
|---|---|---|---|---|
| Instance | 1 GPU | 8 GPUs | 16 GPUs | 32 GPUs |
| Terrier | 612.31 | 7.72 $\times$ | 15.09 $\times$ | 27.59 $\times$ |
| Eel | 618.20 | 7.70 $\times$ | 15.05 $\times$ | 27.90 $\times$ |
| Wardrobe | 617.30 | 7.66 $\times$ | 15.01 $\times$ | 26.63 $\times$ |
| Hourglass | 937.45 | 7.70 $\times$ | 15.06 $\times$ | 29.15 $\times$ | 
For VGGNet, we use B200 GPUs, an input batch of
one, and objective chunks of 128; the final bound pass is unsharded;
Appendix K.3 shows how the chunk size trades
memory for time.
The test instances Terrier, Eel, and Wardrobe are certified; Hourglass stays
uncertified, and we report only its time. For the three certified instances, 32 GPUs reduce CROWN time from
612–618 s to 22–23 s ( $26.63$ – $27.90\times$ ).
Communication during bound computation is timed; worker startup and
model initialization are excluded.
These runs use nondeterministic GPU kernels, so parallel bounds
differ from one GPU by at most $5\times 10^{-6}$ on the certified
instances, whose smallest bound is 1.16, and by up to
$1.3\times 10^{-3}$ relative on Hourglass, whose bound is
$-1.65\times 10^{9}$ . With deterministic kernels, seven VGGNet instances,
including Hourglass, have bit-identical bounds from one to 24 L40S GPUs. 

### 4.4 Parallel $\alpha$ -CROWN on VGGNet 
Table 5: Parallel $\alpha$ -CROWN on VGGNet. Time excludes setup; a positive final lower
bound certifies the property. No ckpt.: $\alpha$ -CROWN without gradient
checkpointing; all other runs use it. Memory is the per-GPU maximum; $\alpha$ memory
includes its gradient, Adam moments, and best value. (a) Time and lower bound 

| | Time (s) | Time (s) | Time (s) | Time (s) | Time (s) | |
|---|---|---|---|---|---|---|
| | 1 GPU | 1 GPU | | | | |
| Property | no ckpt. | ckpt. | 4 GPUs | 8 GPUs | 16 GPUs | Lower bound |
| Yurt | OOM | 4,607 | 1,381 | 736 | 423 | +0.01274 |
| Mosquito net | OOM | OOM | 1,645 | 921 | 482 | +0.24546 |
| Toaster | OOM | OOM | OOM | 3,586 | 1,949 | +0.20635 |
| Strawberry | OOM | OOM | OOM | 2,386 | 1,150 | +0.21840 |
| Seat belt | OOM | OOM | 1,523 | 817 | 412 | +0.02015 | 

(b) Peak / $\alpha$ memory per GPU (GiB) 

| Property | 1 GPU | 4 GPUs | 4 GPUs | 8 GPUs | 8 GPUs | 16 GPUs | 16 GPUs |
|---|---|---|---|---|---|---|---|
| Yurt | 83.7 / 24.9 | 66.8 / | 6.6 | 63.9 / | 3.4 | 62.6 / | 2.1 |
| Mosquito net | OOM | 71.3 / | 15.4 | 66.7 / | 7.9 | 61.3 / | 4.5 |
| Toaster | OOM | OOM | OOM | 88.1 / | 48.2 | 66.9 / | 25.5 |
| Strawberry | OOM | OOM | OOM | 85.0 / | 28.2 | 74.2 / | 15.7 |
| Seat belt | OOM | 77.7 / | 20.5 | 68.9 / | 10.8 | 64.5 / | 6.1 | 

Parallel $\alpha$ -CROWN enables verifying new properties that $\alpha$ -CROWN cannot
verify on one GPU. We evaluate five new robustness properties of VGGNet, the
VGG-16 ( Simonyan & Zisserman, 2015 ) ImageNet classifier with 138M parameters and
$224\times 224\times 3$ inputs, with $\ell_{\infty}$ radii
from $6.5\times 10^{-6}$ to $10^{-5}$ , on RTX PRO 6000 Blackwell GPUs
with 96 GB of memory each. Each run uses a batch size of one and
objective chunks of $k=64$ for all intermediate layers, reduced to 48
for Toaster. Each property has a
single bounding objective, so the initial $A$ matrix of the final pass
has one row. Times exclude setup and include communication.
Checkpointing and sharding each extend what fits
(Table 5 ). Without checkpointing, one GPU runs out
of memory on all five properties; with it, one GPU certifies Yurt, four GPUs
certify three properties, and eight and sixteen GPUs certify all five. Each
doubling of the GPUs cuts the per-GPU $\alpha$ memory by 40–48%, while
the rest of the peak changes by at most 2.9 GiB, as
Equation ( 8 ) predicts
(Appendix L.3 ).
Doubling the GPUs makes each property $1.74$ – $2.07\times$ 
faster, and sixteen GPUs are $3.27$ – $3.69\times$ faster than four;
Yurt is $10.9\times$ faster on sixteen GPUs than on one. 

Appendix B reports the bound trajectories. 

### 4.5 Parallel CROWN on VLA Models 
Table 6: Parallel CROWN on SmolVLA-450M with L40S GPUs. A property
perturbs one input within element-wise $\ell_{\infty}$ norm radius $\epsilon$ and requires every action
component to stay within $\delta$ of its reference value
(Section 4.5 ). CROWN time excludes setup; every GPU count
certifies every property. (a) Properties 

| Property | Radius $\epsilon$ | Action tolerance $\delta$ |
|---|---|---|
| Robot-state noise | $1\!\times\!10^{-4}$ | $2\!\times\!10^{-3}$ |
| Brightness+contrast | $3\!\times\!10^{-4}$ | $3.6\!\times\!10^{-4}$ |
| Image noise | $3\!\times\!10^{-6}$ | $1.1\!\times\!10^{-3}$ | 

(b) CROWN time and speedup 

| | Time (h) | Speedup over 1 GPU | Speedup over 1 GPU | Speedup over 1 GPU |
|---|---|---|---|---|
| Property | 1 GPU | 8 GPUs | 16 GPUs | 24 GPUs |
| Robot-state noise | 12.55 | 7.52 $\times$ | 13.99 $\times$ | 20.43 $\times$ |
| Brightness+contrast | 20.19 | 7.34 $\times$ | 13.57 $\times$ | 19.85 $\times$ |
| Image noise | 20.04 | 7.40 $\times$ | 13.53 $\times$ | 19.77 $\times$ | 

Parallel CROWN also verifies SmolVLA-450M, a vision-language-action
(VLA) model that maps a camera image, the robot state, and a language
instruction to the next 50 robot actions, each with six components. We
fix a reference $64\!\times\!64$ image $x^{*}$ with pixels in $[0,1]$ , a
state $s^{*}$ , and an instruction, and perturb one input within a radius
$\epsilon$ (Table 6 a): robot-state noise perturbs
the state, $\|s-s^{*}\|_{\infty}\leq\epsilon$ ; image noise perturbs each pixel
independently, $\|x-x^{*}\|_{\infty}\leq\epsilon$ ; and brightness+contrast
maps every pixel $x^{*}_{i}$ to $c\,x^{*}_{i}+b$ with $|c-1|\leq\epsilon$ and
$|b|\leq\epsilon$ . A property holds if, for every perturbed input, each of
the 300 action components stays within the action tolerance $\delta$ of
its value at the reference input. All runs use L40S GPUs, FP32
with TF32 disabled, and fixed intermediate/final objective chunks of
512/64; times exclude setup and include communication. Every GPU count
certifies all three properties (Table 6 b). One GPU
takes 12.5 to 20.2 hours per property; 24 GPUs reduce this to 37 to 61
minutes, $19.77$ – $20.43\times$ faster, and 16 GPUs are
$13.53$ – $13.99\times$ faster.
On B200 GPUs, 24 GPUs are $18.80$ – $21.52\times$ faster; at SmolVLA’s
native $512\!\times\!512$ image size, robot-state noise takes 34.4 hours on
one GPU and 96 minutes on 24 (Appendix I ). 

## 5 Related Work 
#### Bound propagation and tighter relaxations. 
Verification bounds can be derived through primal and dual
formulations ( Wong & Kolter, 2018 ; Dvijotham et al., 2018 ) . Salman et al. (2019) study precision limits within a broad class of
neuron-wise convex relaxations. To capture dependencies beyond such
relaxations, $k$ -ReLU ( Singh et al., 2019a ) and
PRIMA ( Müller et al., 2022b ) construct joint multi-neuron abstractions.
GCP-CROWN supports general cutting planes in bound
propagation ( Zhang et al., 2022 ) ; BICCOS infers and strengthens cuts
from verified BaB subproblems ( Zhou et al., 2024 ) .
SDP-CROWN incorporates SDP-inspired inter-neuron bounds into bound
propagation ( Chiu et al., 2025 ) . We study the distributed execution of
bound computation and BaB search. 

#### Parallel bound computation and memory. 
Vorobyov & Ilyushin (2026) shard network dimensions or weights: their
TP implementation uses IBP for intermediate bounds inside sharded regions,
while their FSDP preserves CROWN but replicates $A$ and $\alpha$ .
We preserve the chosen CROWN computation by partitioning objective rows
and separately sharding $\alpha$ and optimizer state, with replicated weights.
GPUPoly ( Müller et al., 2021 ) exploits independent rows and sparsity
on one GPU; we distribute dependent passes with boundary-gradient
accumulation and pass-boundary checkpointing. 

#### Scaling branch-and-bound. 
Wu et al. (2020) distribute split verification queries; Lin et al. (2024) schedule queries and partitions around existing solvers.
Our multi-node BaB processes distinct GPU domain batches, whereas Vorobyov & Ilyushin ’s FSDP synchronizes the search across ranks.
We separate payload transfers from coordination and adapt batch sizes
to handle large domain state and varying frontier occupancy. 

#### Other approaches to scalability. 
Beyond distributed parallelism, CoVeNN ( Duong et al., 2025 ) uses assume-guarantee decomposition; Ladner & Althoff (2025) reduce network size; Liu et al. (2024) apply abstraction refinement; and Koller et al. (2026) use latent-space refinement and GPU acceleration. ZonoGPT ( Duong et al., 2026 ) develops structured zonotopes for large GPT models, while Aron et al. (2026) study black-box Hölder-based VLM/VLA robustness. In contrast, we scale CROWN bound propagation and branch-and-bound through distributed execution. 

## AI Usage Disclosure 
We extensively used generative AI tools, including OpenAI Codex and
Anthropic Claude Code, to assist with writing, coding, and experimental
workflows. In preparing the manuscript, these tools helped draft and
revise text, improve grammar and clarity, organize technical explanations,
and adjust LaTeX formatting, including tables and page layout. The authors retain
full responsibility for the final content of this paper, including the
correctness of its technical claims and experimental results, the accuracy
of its references, and the originality and attribution of its content. 

## Appendix A Setup Time 
Tables 7 and 8 report setup time excluded from the experiment timings.
The scaling statistics cover the same runtime-table instances at every GPU
count; their ranges describe variation across instances, not repeated-run
error bars. 

Table 7: Setup time excluded from additional experiments (s). Statistics cover the successful runs reported in the corresponding experiments, pooling GPU counts. 
| Configuration | Avg. | Min. | Max. |
|---|---|---|---|
| VGGNet $\alpha$ -CROWN | 208.9 s | 143.7 s | 253.4 s |
| VLA CROWN | 78.6 s | 20.4 s | 130.7 s |
| Central payloads | 17.6 s | 16.7 s | 18.8 s |
| Distributed payloads | 17.8 s | 17.1 s | 19.0 s |
| D3L | 18.6 s | 17.4 s | 20.8 s |
| Lyapunov local queues | 23.5 s | 21.3 s | 25.7 s |
| Lyapunov global list | 14.2 s | 13.7 s | 14.7 s |
| Pipeline off | 26.2 s | 15.9 s | 41.5 s |
| Pipeline on | 23.3 s | 15.2 s | 32.2 s |
| CIFAR-100 cap off | 29.2 s | 28.1 s | 31.4 s |
| CIFAR-100 cap on | 27.8 s | 27.2 s | 28.3 s |
| TinyImageNet cap off | 36.7 s | 34.7 s | 38.7 s |
| TinyImageNet cap on | 34.3 s | 32.7 s | 35.5 s |
| ViT cap off | 43.0 s | 41.7 s | 45.0 s |
| ViT cap on | 40.7 s | 40.6 s | 40.9 s | 

Setup is verifier wall time minus the timed computation or search phase, including initialization and finalization outside that phase. For $\alpha$ -CROWN it also includes the initial bound pass. 

Table 8: Bring-up/setup time: average / minimum / maximum seconds. Each GPU column summarizes the same model/property pairs used in the scaling tables. The residual is computed separately for every run as verifier wall time minus the timed phase; no average overhead is subtracted from an individual run. 
| Benchmark | Cases | 1 GPU | 8 GPUs | 16 GPUs | 32 GPUs |
|---|---|---|---|---|---|
| CIFAR-100 | 21 | 8.8 s / 7.1 s / 15.0 s | 28.4 s / 27.0 s / 32.5 s | 33.8 s / 24.2 s / 41.3 s | 35.1 s / 26.5 s / 47.8 s |
| TinyImageNet | 13 | 17.0 s / 14.6 s / 22.1 s | 33.9 s / 32.0 s / 35.5 s | 37.7 s / 30.9 s / 44.6 s | 46.5 s / 36.2 s / 49.9 s |
| ViT | 28 | 20.5 s / 19.2 s / 38.2 s | 41.8 s / 40.4 s / 67.5 s | 42.8 s / 37.7 s / 67.2 s | 50.6 s / 41.1 s / 76.6 s |
| Lyapunov | 8 | 2.3 s / 2.2 s / 2.4 s | 13.9 s / 13.6 s / 14.3 s | 9.6 s / 8.7 s / 13.8 s | 14.7 s / 14.4 s / 14.8 s |
| VGGNet | 4 | 6.9 s / 6.7 s / 7.1 s | 35.3 s / 35.0 s / 35.5 s | 36.4 s / 34.6 s / 38.0 s | 39.3 s / 38.4 s / 39.8 s | 

BaB setup ends at serial BaB entry or parallel search dispatch; it includes preceding initial bound computation. Asynchronous worker initialization after dispatch remains in BaB time. The CROWN residual includes model initialization, worker startup, dispatch, and finalization. BaB residuals also include finalization outside the logged phase. 

## Appendix B Parallel $\alpha$ -CROWN Convergence 
Figure 9: Lower bounds during $\alpha$ optimization. Thin lines
are the 16-GPU runs; the wide light lines beneath them are the 4- and
8-GPU runs. A positive lower bound certifies the property. The vertical
axis is linear between $-0.1$ and $0.1$ and logarithmic beyond. Optimization turns the negative initial bounds into positive certificates
after 11–20 parameter updates, and every lower bound rises at every
update (Figure 9 ). Runs on different GPU
counts record identical bounds at every update, except Toaster, whose
8- and 16-GPU bounds start to differ at update 10 and end at $+0.20635$ 
and $+0.20266$ . 

## Appendix C Scheduling Ablations 
Table 9: Scheduling ablations: starvation and load balance. (a) Dynamic batch sizing on eight GPUs 

| | BaB time | BaB time | | Visited domains | Visited domains | Starvation $S$ $\downarrow$ | Starvation $S$ $\downarrow$ |
|---|---|---|---|---|---|---|---|
| Suite / case | Off | On | Speedup | Off | On | Off | On |
| CIFAR-100 1 | 311.19 s | 281.07 s | 1.11 $\times$ | 2,356,060 | 2,374,060 | 32.9% | 28.1% |
| CIFAR-100 2 | 270.87 s | 274.49 s | 0.99 $\times$ | 2,247,448 | 2,272,340 | 19.9% | 22.1% |
| CIFAR-100 3 | 356.43 s | 247.83 s | 1.44 $\times$ | 1,854,322 | 1,894,468 | 49.9% | 33.6% |
| TinyImageNet 1 | 349.36 s | 309.89 s | 1.13 $\times$ | 1,663,142 | 1,646,218 | 35.2% | 25.1% |
| TinyImageNet 2 | 249.02 s | 238.33 s | 1.04 $\times$ | 1,230,680 | 1,237,120 | 31.8% | 31.8% |
| TinyImageNet 3 | 269.37 s | 175.28 s | 1.54 $\times$ | 852,932 | 835,442 | 59.2% | 32.5% |
| ViT 1 | 875.02 s | 281.31 s | 3.11 $\times$ | 2,581,662 | 2,586,102 | 76.3% | 27.8% |
| ViT 2 | 745.95 s | 303.52 s | 2.46 $\times$ | 2,357,390 | 2,521,348 | 73.5% | 30.4% |
| ViT 3 | 1025.86 s | 427.62 s | 2.40 $\times$ | 3,758,990 | 3,746,514 | 71.7% | 29.2% | 

(b) Local queues + work sharing vs. D3L 

| | BaB time | BaB time | Batch calls | Batch calls | Underfilled batches $\downarrow$ | Underfilled batches $\downarrow$ |
|---|---|---|---|---|---|---|
| GPUs | Local | Global | Local | Global | Local | Global |
| 8 | 7,022.5 s | 6,904.3 s | 30,840 | 26,814 | 19.72% | 0.70% |
| 32 | 1,934.0 s | 1,767.7 s | 41,598 | 27,017 | 49.75% | 2.70% | 

(c) Local queues + work sharing vs. D3L, both w/ dynamic cap 

| | BaB time, Local / Global (geometric mean) | BaB time, Local / Global (geometric mean) | BaB time, Local / Global (geometric mean) | BaB time, Local / Global (geometric mean) | | | |
|---|---|---|---|---|---|---|---|
| GPUs (machines) | CIFAR-100 | TinyImageNet | ViT | All | Local slower | Batch calls | Domains |
| L40S | | | | | | | |
| 9 (1) | 0.96 $\times$ | 1.08 $\times$ | 1.36 $\times$ | 1.12 $\times$ | 6/9 | 1.82 $\times$ | 1.00 |
| 18 (2) | 1.10 $\times$ | 1.27 $\times$ | 1.28 $\times$ | 1.21 $\times$ | 8/9 | 1.91 $\times$ | 1.00 |
| 27 (3) | 1.48 $\times$ | 1.14 $\times$ | 1.69 $\times$ | 1.42 $\times$ | 18/18 | 1.97 $\times$ | 1.00 |
| B200 | | | | | | | |
| 8 (1) | 0.98 $\times$ | 0.91 $\times$ | 1.22 $\times$ | 1.03 $\times$ | 4/9 | 2.13 $\times$ | 0.99 |
| 24 (3) | 1.11 $\times$ | 1.10 $\times$ | 1.19 $\times$ | 1.13 $\times$ | 23/26 | 1.93 $\times$ | 1.01 | 

#### Experimental design. 
Each paired comparison uses the same model/property and GPU allocation.
Table 9 numbers the instances of each suite
1–3; they are instances 1, 2, and 3 of CIFAR-100, 5, 9, and 11 of
TinyImageNet, and 4, 8, and 22 of ViT in the benchmark instance lists.
We measure BaB time with setup excluded and retain
communication and idle waiting within the search. All instances are
certified in both configurations;
Table 7 in Appendix A reports the excluded setup time. Appendix G evaluates asynchronous pipelining under the same design. 

#### Dynamic batch size. 
When the search frontier remains small, oversized batches can leave other
workers without work. We compare dynamic batch sizing off/on on three
such instances from each of CIFAR-100, TinyImageNet, and ViT, using eight
B200 GPUs and retaining memory-based batch enlargement in both configurations. The controller starts the cap $c$ at the first requested batch size and caps it
at the largest batch any worker has requested. At every claim it updates an
average idle share $\bar{s}\leftarrow(1-1/P)\bar{s}+s/P$ , where $s$ is the fraction of
the $P$ workers that are idle; after every $P$ claims it sets
$c\leftarrow\max(64,\lfloor 0.8c\rfloor)$ if $\bar{s}>0.10$ , and
$c\leftarrow\min(c_{\max},\lfloor 1.25c\rfloor+1)$ if $\bar{s} < 0.02$ and at least
$c$ domains are pending.
We report $S=1-W/(GT_{\mathrm{loop}})$ , the non-working fraction of allocated
GPU-time, as a starvation indicator. Here $G$ is the GPU count,
$T_{\mathrm{loop}}$ is the longest worker search loop, and $W$ sums working
time reconstructed from the pooled tenth-percentile round duration within
each batch-size group. Table 9 (a) reports runtime,
search volume, and $S$ for all nine pairs. For ViT 1, dynamic sizing
reduces $S$ from 76.3% to 27.8%. Runtime falls from
875.02 s to 281.31 s ( $3.11\times$ ), while both configurations visit
2.58 million domains. 

Figure 10: Batch size per worker over time, local lists and D3L. Each segment is one round of one worker.
(b) Runs of Table 9 (b), 32 B200 GPUs; waits
are included in the rounds. (c) CIFAR-100 instance 1 of
Table 9 (c), 27 L40S GPUs; white gaps are
waits. Gray marks a finished search. 
#### Load imbalance. 
Table 9 (b) compares local queues with work
sharing against the global list and distributed storage used in
Table 2 , on the same 2D-quadrotor controller 1,
property, and B200 GPUs. Both configurations have a full batch capacity of
120,000 domains; batches below this capacity are underfilled.
With local queues, the underfilled-batch rate rises from 19.72% on eight
GPUs to 49.75% on 32 GPUs, compared with 0.70% and 2.70% with the global
list. At 32 GPUs, the global list reduces batch calls from 41,598 to
27,017 and BaB time from 1,934.0 s to 1,767.7 s, with both configurations
visiting 3.205 billion domains.
Figure 10 (b) shows these runs over time: with D3L almost every batch is full until the end, while with local queues the batches fall below capacity on many workers, more often as the search goes on. For CIFAR-100, Figure 11 shows the
domain-count distribution across all eight workers for every instance. 

Table 9 (c) repeats this comparison for
activation-split BaB on the nine instances of (a), on L40S machines with
nine GPUs each. The local configuration keeps a list on every worker with
work sharing (bounded donation and early refill), the claim cap of
Section 3.4 , and the same block layout as D3L, so the two configurations differ only in where batches are formed
and visit the same number of domains (last column: 0.99–1.01). On one machine the two
are close ( $1.12\times$ in the geometric mean). As GPUs and machines are
added, the local lists fall behind, by $1.21\times$ at 18 GPUs and
$1.42\times$ at 27 GPUs, where they are slower on all 18 instance runs and
make about twice as many batch calls: each worker can batch only its own
fragment of the frontier (Section 3.4 ).
The B200 rows repeat the comparison on machines with eight B200 GPUs,
with the donation target of the local configuration tuned in advance on
three of the instances. On one machine the two are again close
( $1.03\times$ ); on three machines the local lists are slower on 23 of 26
paired runs ( $1.13\times$ ), again with about twice as many batch calls. 

Table 10: Batch formation with local lists and with D3L on B200 GPUs. Median batch size in domains. Even split: the domains held by all workers divided by the number of workers, at the start of each local round. Own list: share of local rounds that take every domain the worker holds. 
| | | D3L | Local lists | Local lists | Local lists |
|---|---|---|---|---|---|
| GPUs | Suite | Batch | Batch | Even split | Own list |
| 8 | CIFAR-100 | 1,101 | 217 | 2,096 | 83% |
| | TinyImageNet | 496 | 185 | 856 | 79% |
| | ViT | 1,396 | 214 | 2,052 | 90% |
| 24 | CIFAR-100 | 441 | 161 | 624 | 86% |
| | TinyImageNet | 258 | 125 | 305 | 79% |
| | ViT | 502 | 161 | 793 | 87% | 
Local lists require more batch calls because they form smaller
batches (Table 10 ). Their median batch contains
only 125–217 domains, whereas an even partition of the frontier would
yield 305–2,096. The cause is that each worker batches only the domains
in its own list, and pending domains concentrate on a few workers: in
79–90% of local rounds, the batch consists of every domain the worker
holds, so the list, rather than device capacity or the claim cap, bounds
the batch size. Work sharing does not correct this imbalance, since a
worker donates only the domains in excess of two full device batches, or
its surplus once another worker’s list is empty, and requests additional
work only when its own list is nearly exhausted. In contrast, D3L draws
every batch from the entire frontier; its median batch is 2–7 $\times$ 
larger, and its workers spend less time waiting
(Figure 10 c). The additional batch calls of
local lists therefore stem from where batches are formed, not from the
amount of search work. 

Table 11: Domain-storage ablation on eight GPUs. Mean BaB time and total visited domains over three CIFAR-100 instances. 
| Configuration | BaB time | Speedup | Domains |
|---|---|---|---|
| Central payloads | 433.5 s | 1.00 $\times$ | 6,232,520 |
| Distributed payloads | 370.5 s | 1.17 $\times$ | 6,279,964 |
| D3L | 204.3 s | 2.12 $\times$ | 6,185,682 | 

#### Separating queue metadata from domain payloads. 
To examine the storage bottleneck separately, we compare three global-list
configurations on the same three CIFAR-100 properties and eight RTX PRO
6000 GPUs, holding solver settings and the batch-size policy fixed.
The first stores payloads at the controller; the second moves them to
distributed storage while retaining the same split-history representation;
D3L additionally keeps the split histories of each block as arrays (Section 3.4 ).
Table 11 shows that separating payload storage
reduces mean BaB time from 433.5 s to 370.5 s ( $1.17\times$ ).
With D3L, time falls further to 204.3 s ( $2.12\times$ 
overall). Total visited domains stay within 1% of the centralized
baseline. 

## Appendix D Search Work and Processing Rate 
Table 12: Search work and processing rate at 32 GPUs. Speedup over one GPU, split into the change in visited domains ( $N_{1}/N_{32}$ ) and in processing rate. 
| Suite | Third | Speedup | Work $N_{1}/N_{32}$ | Rate gain |
|---|---|---|---|---|
| CIFAR-100 | shorter | 12.43 $\times$ | 1.05 | 11.81 $\times$ |
| | middle | 16.26 $\times$ | 1.08 | 15.06 $\times$ |
| | longer | 21.20 $\times$ | 1.07 | 19.83 $\times$ |
| TinyImageNet | shorter | 13.05 $\times$ | 1.03 | 12.73 $\times$ |
| | middle | 16.72 $\times$ | 1.07 | 15.57 $\times$ |
| | longer | 24.15 $\times$ | 1.10 | 21.92 $\times$ |
| ViT | shorter | 9.85 $\times$ | 0.99 | 9.97 $\times$ |
| | middle | 14.71 $\times$ | 1.01 | 14.55 $\times$ |
| | longer | 19.33 $\times$ | 1.01 | 19.14 $\times$ | 
A multi-GPU search can finish sooner because it processes domains faster
or because it visits fewer of them. We split each speedup in
Table 3 as
$T_{1}/T_{p}=(N_{1}/N_{p})\cdot\bigl((N_{p}/T_{p})/(N_{1}/T_{1})\bigr)$ , where $N$ is the
number of visited domains and $T$ the BaB time on one and $p$ GPUs; the first
factor is the change in search work and the second the change in processing
rate. Table 12 reports both factors per group at 32 GPUs.
The search work changes by at most $1.10\times$ in any group, and by
$1.00$ – $1.08\times$ at eight GPUs; the speedups come from the rate. 

## Appendix E CIFAR-100 Work Distribution 
Figure 11: CIFAR-100 work distribution with local queues. Bars show mean shares over 30 instances; whiskers show the minimum and
maximum. Workers are ranked by domain count within each instance.
The dashed line marks an even division (12.5%). Figure 11 shows the distribution of search
work on 30 CIFAR-100 instances using eight L40S GPUs, local queues, and
a maximum batch size of 1,024. 

## Appendix F Domain Payload Measurements 
In sampled activation-split BaB runs, each domain carries roughly
19 KB–1.45 MB of serialized payload, dominated by slopes and bounds,
versus only 8–9 B of controller metadata
(Table 13 ). 

Table 13: Serialized bytes per domain. Medians over recorded blocks
with at least 200 domains (pickle protocol 5; decimal KB). Controller
metadata includes one 28-byte object ID per block. ResNet-M/L denotes
medium/large. 
| Model / instance | Payload (KB) | Metadata (B) |
|---|---|---|
| Activation split | Activation split | Activation split |
| CIFAR-100 ResNet-M | 24.9 | 8.2 |
| CIFAR-100 ResNet-L | 58.1 | 8.7 |
| TinyImageNet ResNet-M (0) | 18.9 | 8.5 |
| TinyImageNet ResNet-M (5) | 36.6 | 8.6 |
| ViT pgd_2_3_16 | 99.3 | 8.2 |
| ViT ibp_3_3_8 | 1,452.3 | 8.3 |
| Input split | Input split | Input split |
| Lyapunov Cartpole (seed 0) | 0.088 | 20.1 | 

## Appendix G Asynchronous Pipelining Ablation 
Table 14: Asynchronous pipelining on eight B200 GPUs. BaB time per instance with sequential and pipelined workers, and the share of the slowest worker’s time spent outside the solve stage. 
| Instance | Sequential | Pipelined | Speedup | Outside solve |
|---|---|---|---|---|
| CIFAR-100 1 | 256 s | 210 s | 1.22 $\times$ | 39% $\to$ 18% |
| CIFAR-100 2 | 225 s | 184 s | 1.22 $\times$ | 36% $\to$ 21% |
| CIFAR-100 3 | 218 s | 214 s | 1.02 $\times$ | 38% $\to$ 25% |
| TinyImageNet 1 | 313 s | 248 s | 1.26 $\times$ | 36% $\to$ 20% |
| TinyImageNet 2 | 218 s | 188 s | 1.16 $\times$ | 28% $\to$ 26% |
| TinyImageNet 3 | 171 s | 156 s | 1.10 $\times$ | 37% $\to$ 28% |
| ViT 1 | 279 s | 250 s | 1.12 $\times$ | 37% $\to$ 23% |
| ViT 2 | 289 s | 270 s | 1.07 $\times$ | 41% $\to$ 29% |
| ViT 3 | 453 s | 383 s | 1.18 $\times$ | 43% $\to$ 26% |
| Geometric mean | | | 1.15 $\times$ | | 
We compare the sequential and the pipelined worker on the nine instances
of the dynamic-batch ablation (Appendix C ),
three from each of CIFAR-100, TinyImageNet, and ViT, numbered as in
Table 9 , on eight B200 GPUs.
Both configurations use the free-threaded worker of
Section 3.4 with the same code, solver settings, and
batch cap of 4,096; the sequential worker runs the three stages in order.
For each run we take the slowest worker, whose search loop ends last, and
split its time into the solve stage and everything else. 

Table 14 shows that pipelining reduces BaB time by
$1.15\times$ (geometric mean; $1.02$ – $1.26\times$ ) and is faster on all
nine instances, on eight of them by more than 5%. On the slowest worker,
the share of time spent outside the solve stage falls from 28–43% to
18–29%. Pre- and post-processing take as long as before, and the solve
stage becomes 5% slower from contention, so the gain comes mainly from overlap: pipelining raises the rate at which domains are processed by $1.12\times$ and visits $1.025\times$ fewer domains (geometric means). 

## Appendix H D3L Throughput 
We compare D3L with a simple global list that stores all domain data at
one controller. On one server with two AMD EPYC 9575F CPUs, workers
repeatedly claim and push batches, without GPU computation. Synthetic
domains match the data sizes of CIFAR-100 ResNet-medium and ViT.
All transfers use shared memory. We measure domains delivered per second
for 11 s after a 4 s warm-up and report the median of three runs. 

D3L has higher throughput at every worker count
(Table 15 ). At 32 workers, its throughput is
$49.9\times$ that of the simple global list for CIFAR-100 and
$49.2\times$ for ViT. 

Table 15: D3L throughput versus a simple global list. Domains per second (higher is better); gain is D3L / simple global. 
| Workers | Simple global | D3L | Gain |
|---|---|---|---|
| CIFAR-100: 24.2 KB/domain, batch size 1,024 | CIFAR-100: 24.2 KB/domain, batch size 1,024 | CIFAR-100: 24.2 KB/domain, batch size 1,024 | CIFAR-100: 24.2 KB/domain, batch size 1,024 |
| 1 | 2,513 | 9,216 | $3.7\times$ |
| 2 | 4,189 | 17,780 | $4.2\times$ |
| 4 | 5,027 | 32,861 | $6.5\times$ |
| 8 | 5,027 | 61,068 | $12.1\times$ |
| 16 | 5,306 | 118,319 | $22.3\times$ |
| 32 | 4,375 | 218,205 | $49.9\times$ |
| ViT: 1.45 MB/domain, batch size 256 | ViT: 1.45 MB/domain, batch size 256 | ViT: 1.45 MB/domain, batch size 256 | ViT: 1.45 MB/domain, batch size 256 |
| 1 | 582 | 1,955 | $3.4\times$ |
| 2 | 768 | 3,770 | $4.9\times$ |
| 4 | 791 | 7,354 | $9.3\times$ |
| 8 | 791 | 14,266 | $18.0\times$ |
| 16 | 745 | 26,740 | $35.9\times$ |
| 32 | 838 | 41,263 | $49.2\times$ | 

## Appendix I Parallel CROWN on SmolVLA with B200 GPUs 
On B200 GPUs, 24 GPUs make parallel CROWN on SmolVLA-450M
$18.80$ – $21.52\times$ faster (Table 16 ). Rows 0–2 are
the properties of Section 4.5 on $64\!\times\!64$ 
images; row 3 is robot-state noise at SmolVLA’s native
$512\!\times\!512$ image size, which drops from 34.43 hours on one GPU
to 95.98 minutes on 24. Precision and objective chunk sizes are as in
Section 4.5 . 

Table 16: Parallel CROWN on SmolVLA-450M with B200 GPUs. Every configuration certifies its property. Times exclude setup and
include communication; each entry is a single run. (a) Properties 

| Row | Property | Radius $\epsilon$ | Action tolerance $\delta$ |
|---|---|---|---|
| 0 | Robot-state noise ( $64^{2}$ image) | $1\!\times\!10^{-4}$ | $2\!\times\!10^{-3}$ |
| 1 | Brightness+contrast ( $64^{2}$ image) | $3\!\times\!10^{-4}$ | $3.6\!\times\!10^{-4}$ |
| 2 | Image noise ( $64^{2}$ image) | $3\!\times\!10^{-6}$ | $1.1\!\times\!10^{-3}$ |
| 3 | Robot-state noise ( $512^{2}$ image) | $1\!\times\!10^{-4}$ | $1.4\!\times\!10^{-3}$ | 

(b) CROWN time and speedup 

| | Time (s) | Time (s) | Time (s) | Time (s) | Speedup over 1 GPU | Speedup over 1 GPU | Speedup over 1 GPU |
|---|---|---|---|---|---|---|---|
| Row | 1 GPU | 8 GPUs | 16 GPUs | 24 GPUs | 8 GPUs | 16 GPUs | 24 GPUs |
| 0 | 19,307.3 | 2,531.2 | 1,368.8 | 958.8 | $7.63\times$ | $14.10\times$ | $20.14\times$ |
| 1 | 32,117.7 | 4,398.4 | 2,399.4 | 1,708.4 | $7.30\times$ | $13.39\times$ | $18.80\times$ |
| 2 | 31,826.5 | 4,374.2 | 2,420.3 | 1,692.5 | $7.28\times$ | $13.15\times$ | $18.80\times$ |
| 3 | 123,946.2 | 16,082.7 | 8,380.1 | 5,758.7 | $7.71\times$ | $14.79\times$ | $21.52\times$ | 

## Appendix J Supplementary Details for the Preliminary 
This appendix expands the definitions and computational interfaces in
Section 2 : a verification example, the full linear bound
propagation pass, operator rules and their proofs, slope indexing, and batching. 

Figure 12: CROWN’s passes for FC 1 –ReLU 1 –FC 2 –ReLU 2 . Each row is one linear bound propagation pass, running right to left; the
final pass starts from $C$ , and the nested passes start from $I$ to
bound the ReLU inputs $z_{2}$ and $z_{1}$ . Gray tapes mark the intermediate
bounds a ReLU needs, and green tapes return them; the $z_{1}$ tape
continues to ReLU 1 of the final pass, which reuses those bounds. ### J.1 Robustness Example 
A classifier maps an input $\mathbf{x}$ to output scores
$\mathbf{o}(\mathbf{x})$ . Take a nominal input $\mathbf{x}_{0}$ of class
$\mathrm{gt}$ and allow every perturbation of radius $\epsilon$ ,
$\mathcal{X}=\{\mathbf{x}:\mathbf{x}_{0}-\epsilon\mathbf{1}\leq\mathbf{x}\leq\mathbf{x}_{0}+\epsilon\mathbf{1}\}$ . The network is robust at $\mathbf{x}_{0}$ 
if no other class ever scores higher than $\mathrm{gt}$ on
$\mathcal{X}$ :
$o_{\mathrm{gt}}(\mathbf{x})-o_{i}(\mathbf{x})\geq 0$ for every
$i\neq\mathrm{gt}$ . (We count ties as robust for simplicity;
implementations require a strictly positive margin.) These score differences are linear in $\mathbf{o}$ ;
with three classes and $\mathrm{gt}=0$ , 

$\mathbf{g}(\mathbf{x})=\underbrace{\begin{bmatrix}1&-1&0\\ 1&0&-1\end{bmatrix}}_{\mathbf{C}}\mathbf{o}(\mathbf{x})\geq\mathbf{0},\qquad\forall\mathbf{x}\in\mathcal{X}.$ (9) 
Proving Equation ( 9 ) therefore proves that the
network classifies $\mathbf{x}_{0}$ correctly under every
$\epsilon$ -perturbation. It suffices to find a lower bound
$\boldsymbol{\ell}\leq\mathbf{g}(\mathbf{x})$ that holds on all of
$\mathcal{X}$ and satisfies $\boldsymbol{\ell}\geq\mathbf{0}$ . 

A property is proved by interpreting the bounds. In the robustness
example, $\boldsymbol{\ell}\geq\mathbf{0}$ means that no competing score
ever exceeds the ground-truth score, so the network is robust at
$\mathbf{x}_{0}$ . Upper bounds matter too: CROWN feeds bounds on hidden
neurons into later steps (Section 2.3 ), and some
properties bound the outputs from above. Because the bounds are guaranteed but not exact, a loose
$\boldsymbol{\ell}$ can be negative even when the property holds, so a
verifier wants bounds as tight as it can afford. 

### J.2 Linear Bound Propagation in Detail 
Write the network as layers
$\mathbf{x}=\mathbf{h}^{(0)}\to\mathbf{h}^{(1)}\to\cdots\to\mathbf{h}^{(K)}=\mathbf{o}$ , and write $(\underline{\mathbf{A}}^{(k)},\underline{\mathbf{d}}^{(k)})$ 
for the pair whose target neurons are $\mathbf{h}^{(k)}$ . Linear bound propagation
computes $\boldsymbol{\ell}$ through the chain 

$\displaystyle\mathbf{g}(\mathbf{x})$ $\displaystyle=\mathbf{C}\,\mathbf{h}^{(K)}+\mathbf{0}\ \geq\ \underline{\mathbf{A}}^{(K-1)}\mathbf{h}^{(K-1)}+\underline{\mathbf{d}}^{(K-1)}$ (10) $\displaystyle\geq\ \cdots\ \geq\ \underline{\mathbf{A}}^{(0)}\mathbf{x}+\underline{\mathbf{d}}^{(0)}\ \geq\ \boldsymbol{\ell}.$ 
It starts from the seed $\underline{\mathbf{A}}^{(K)}=\mathbf{C}$ ,
$\underline{\mathbf{d}}^{(K)}=\mathbf{0}$ , which satisfies the invariant inequality of
Equation ( 2 ). Each bound backward step crosses one layer
$\mathbf{h}=f(\mathbf{h}^{\prime})$ , turning $(\underline{\mathbf{A}},\underline{\mathbf{d}})$ over $\mathbf{h}$ 
into $(\underline{\mathbf{A}}^{\prime},\underline{\mathbf{d}}^{\prime})$ over $\mathbf{h}^{\prime}$ with 

$\underline{\mathbf{A}}\,\mathbf{h}(\mathbf{x})+\underline{\mathbf{d}}\ \geq\ \underline{\mathbf{A}}^{\prime}\,\mathbf{h}^{\prime}(\mathbf{x})+\underline{\mathbf{d}}^{\prime},\qquad\forall\mathbf{x}\in\mathcal{X};$ (11) 
combined with $\mathbf{g}\geq\underline{\mathbf{A}}\mathbf{h}+\underline{\mathbf{d}}$ , this keeps the
invariant inequality true one layer earlier. Once the target is $\mathbf{x}$ ,
concretization minimizes the linear bound over the box in
closed form; for the robustness box, 

$\boldsymbol{\ell}=\underline{\mathbf{A}}^{(0)}\mathbf{x}_{0}-\epsilon\,\bigl|\underline{\mathbf{A}}^{(0)}\bigr|\,\mathbf{1}+\underline{\mathbf{d}}^{(0)}$ (12) 
The general-box formulas below also give the upper direction. Along
the pass, the height of the $A$ matrix never changes; only its width
follows the target layer (Figure 13 ). 

Figure 13: The Linear Bound Propagation Pass. Along the chain of
Equation ( 10 ) (arrows run from the output on the
right to the input on the left), the height $m$ of the $A$ 
matrix stays fixed while its width follows the target layer. Each bound
backward step (Appendix J.3 )
rebases the target neurons one layer earlier and preserves the invariant
inequality (Equation ( 2 )); concretization
collapses each row to one entry of $\boldsymbol{\ell}$ . #### J.2.1 Bound Concretization 
For a general box $\mathcal{X}$ with
center $\mathbf{c}$ and half-widths $\boldsymbol{\rho}$ , concretization moves
each coordinate to whichever end of its interval makes its term smallest
(largest for the upper bound), so each weight contributes $\mp$ its
absolute value times the half-width ( Wong & Kolter, 2018 ; Zhang et al., 2018 ) : 

$\displaystyle\boldsymbol{\ell}$ $\displaystyle=\underline{\mathbf{A}}^{(0)}\mathbf{c}-\bigl|\underline{\mathbf{A}}^{(0)}\bigr|\,\boldsymbol{\rho}+\underline{\mathbf{d}}^{(0)},$ (13) $\displaystyle\mathbf{u}$ $\displaystyle=\overline{\mathbf{A}}^{(0)}\mathbf{c}+\bigl|\overline{\mathbf{A}}^{(0)}\bigr|\,\boldsymbol{\rho}+\overline{\mathbf{d}}^{(0)}.$ 
The robustness box has $\mathbf{c}=\mathbf{x}_{0}$ and
$\boldsymbol{\rho}=\epsilon\mathbf{1}$ , which gives
Equation ( 12 ). 

Equation ( 13 ) implements
$\operatorname{concretize}_{\mathcal{X}}$ in
Equation ( 5 ): it minimizes each lower
linear expression and maximizes each upper linear expression over the
box, independently for each objective. Thus, for every
$\mathbf{x}\in\mathcal{X}$ , 

$\displaystyle\boldsymbol{\ell}$ $\displaystyle\leq\underline{\mathbf{A}}^{(0)}\mathbf{x}+\underline{\mathbf{d}}^{(0)}\leq\mathbf{g}(\mathbf{x}),$ $\displaystyle\mathbf{g}(\mathbf{x})$ $\displaystyle\leq\overline{\mathbf{A}}^{(0)}\mathbf{x}+\overline{\mathbf{d}}^{(0)}\leq\mathbf{u}.$ 
The inequalities adjacent to $\mathbf{g}$ are the invariant
inequality; the remaining inequalities follow from the extrema over
the box. Hence the returned numerical bounds satisfy
Definition 1 . 

### J.3 Bound Backward Rules 
This subsection proves the general rule in
Equation ( 3 ), then gives its affine and
nonlinear specializations. 

#### J.3.1 General Bound Backward Rule 
Define the sign-split product 

$\operatorname{clampmult}(\mathbf{A};\mathbf{P},\mathbf{N}):=[\mathbf{A}]_{+}\mathbf{P}+[\mathbf{A}]_{-}\mathbf{N},$ (14) 
where $[\mathbf{A}]_{+}=\max(\mathbf{A},0)$ and
$[\mathbf{A}]_{-}=\min(\mathbf{A},0)$ entrywise. This notation follows the
sign-split operation in auto_LiRPA ( Xu et al., 2020 ) . 

Let $\mathbf{q}^{-}=\mathbf{R}^{-}\mathbf{h}^{\prime}+\mathbf{b}^{-}$ and
$\mathbf{q}^{+}=\mathbf{R}^{+}\mathbf{h}^{\prime}+\mathbf{b}^{+}$ .
Equation ( 4 ) gives
$\mathbf{q}^{-}\leq\mathbf{h}\leq\mathbf{q}^{+}$ throughout $\mathcal{X}$ .
Multiplication by nonnegative coefficients preserves these inequalities;
nonpositive coefficients reverse them. Hence 

$\displaystyle\underline{\mathbf{A}}\mathbf{h}+\underline{\mathbf{d}}$ $\displaystyle\geq[\underline{\mathbf{A}}]_{+}\mathbf{q}^{-}+[\underline{\mathbf{A}}]_{-}\mathbf{q}^{+}+\underline{\mathbf{d}}$ $\displaystyle=\underline{\mathbf{A}}^{\prime}\mathbf{h}^{\prime}+\underline{\mathbf{d}}^{\prime},$ $\displaystyle\overline{\mathbf{A}}\mathbf{h}+\overline{\mathbf{d}}$ $\displaystyle\leq[\overline{\mathbf{A}}]_{+}\mathbf{q}^{+}+[\overline{\mathbf{A}}]_{-}\mathbf{q}^{-}+\overline{\mathbf{d}}$ $\displaystyle=\overline{\mathbf{A}}^{\prime}\mathbf{h}^{\prime}+\overline{\mathbf{d}}^{\prime},$ 
where the equalities expand $\mathbf{q}^{\pm}$ and apply the definition of
$\operatorname{clampmult}$ to obtain Equation ( 3 ).
Combining these inequalities with the valid expressions over
$\mathbf{h}$ yields
$\mathbf{g}\geq\underline{\mathbf{A}}^{\prime}\mathbf{h}^{\prime}+\underline{\mathbf{d}}^{\prime}$ and
$\mathbf{g}\leq\overline{\mathbf{A}}^{\prime}\mathbf{h}^{\prime}+\overline{\mathbf{d}}^{\prime}$ for every input in
$\mathcal{X}$ . Thus the new expressions preserve the invariant
inequality for the same objectives and domain. 

#### J.3.2 Affine Operator 
For an affine layer, the general rule uses
$\mathbf{R}^{-}=\mathbf{R}^{+}=\mathbf{W}$ and
$\mathbf{b}^{-}=\mathbf{b}^{+}=\mathbf{v}$ . The update multiplies $A$ 
by the layer’s weight matrix, changing its width to that of the preceding
layer, and substitutes the layer exactly. 

Bound Backward Rule for Affine Operator . If $\mathbf{h}=\mathbf{W}\mathbf{h}^{\prime}+\mathbf{v}$ , then
$\underline{\mathbf{A}}\mathbf{h}+\underline{\mathbf{d}}=\underline{\mathbf{A}}^{\prime}\mathbf{h}^{\prime}+\underline{\mathbf{d}}^{\prime}$ and
$\overline{\mathbf{A}}\mathbf{h}+\overline{\mathbf{d}}=\overline{\mathbf{A}}^{\prime}\mathbf{h}^{\prime}+\overline{\mathbf{d}}^{\prime}$ , where 

$\boxed{\;\begin{aligned} \underline{\mathbf{A}}^{\prime}&:=\underline{\mathbf{A}}\mathbf{W},&\underline{\mathbf{d}}^{\prime}&:=\underline{\mathbf{d}}+\underline{\mathbf{A}}\mathbf{v},\\ \overline{\mathbf{A}}^{\prime}&:=\overline{\mathbf{A}}\mathbf{W},&\overline{\mathbf{d}}^{\prime}&:=\overline{\mathbf{d}}+\overline{\mathbf{A}}\mathbf{v}.\end{aligned}\;}$ (15) 

Substituting $\mathbf{h}=\mathbf{W}\mathbf{h}^{\prime}+\mathbf{v}$ into the left side
of Equation ( 11 ) gives 

$\displaystyle\underline{\mathbf{A}}\mathbf{h}+\underline{\mathbf{d}}$ $\displaystyle=\underline{\mathbf{A}}(\mathbf{W}\mathbf{h}^{\prime}+\mathbf{v})+\underline{\mathbf{d}}$ $\displaystyle=(\underline{\mathbf{A}}\mathbf{W})\mathbf{h}^{\prime}+(\underline{\mathbf{d}}+\underline{\mathbf{A}}\mathbf{v})=\underline{\mathbf{A}}^{\prime}\mathbf{h}^{\prime}+\underline{\mathbf{d}}^{\prime},$ 
which is Equation ( 15 ); likewise,
$\overline{\mathbf{A}}\mathbf{h}+\overline{\mathbf{d}}=\overline{\mathbf{A}}^{\prime}\mathbf{h}^{\prime}+\overline{\mathbf{d}}^{\prime}$ . Both hold with equality. 

#### J.3.3 ReLU Relaxation Lines 
For an elementwise layer $\mathbf{h}=\sigma(\mathbf{h}^{\prime})$ ,
intermediate bounds $\boldsymbol{\ell}^{\prime}\leq\mathbf{h}^{\prime}\leq\mathbf{u}^{\prime}$ determine
valid lower and upper relaxation lines: 

$r_{i}^{-}h^{\prime}_{i}+b_{i}^{-}\leq h_{i}\leq r_{i}^{+}h^{\prime}_{i}+b_{i}^{+}.$ (16) 
The backward update uses these slope vectors $\mathbf{r}^{\pm}$ and
intercept vectors $\mathbf{b}^{\pm}$ , which depend on the intermediate
bounds. 

Let $\ell^{\prime}_{i}\leq h^{\prime}_{i}\leq u^{\prime}_{i}$ be the intermediate bounds of
Equation ( 16 ). If $u^{\prime}_{i}\leq 0$ , ReLU is $0$ on
$[\ell^{\prime}_{i},u^{\prime}_{i}]$ , and both lines are $0$ . If $\ell^{\prime}_{i}\geq 0$ , ReLU is the
identity, and both lines are $h^{\prime}_{i}$ . Thus $r_{i}^{\pm}=0$ in the first case,
$r_{i}^{\pm}=1$ in the second, and $b_{i}^{\pm}=0$ in both. If
$\ell^{\prime}_{i} < 0 14 and one lower line: the upper line is
the chord through
$(\ell^{\prime}_{i},0)$ and $(u^{\prime}_{i},u^{\prime}_{i})$ , and the lower line passes through the
origin with any slope $\alpha_{i}\in[0,1]$ , 

$\displaystyle r_{i}^{+}$ $\displaystyle=\tfrac{u^{\prime}_{i}}{u^{\prime}_{i}-\ell^{\prime}_{i}},$ $\displaystyle b_{i}^{+}$ $\displaystyle=-r_{i}^{+}\ell^{\prime}_{i},$ $\displaystyle r_{i}^{-}$ $\displaystyle=\alpha_{i},$ $\displaystyle b_{i}^{-}$ $\displaystyle=0.$ 
CROWN ( Zhang et al., 2018 ) fixes $\alpha_{i}=1$ if $u^{\prime}_{i}\geq-\ell^{\prime}_{i}$ and $\alpha_{i}=0$ 
otherwise; $\alpha$ -CROWN starts from this choice and optimizes it
(Appendix J.4 ). 

These lines are valid. ReLU is convex, so it lies below its chord on
$[\ell^{\prime}_{i},u^{\prime}_{i}]$ , and $\alpha_{i}h^{\prime}_{i}\leq\max(0,h^{\prime}_{i})$ for every
$\alpha_{i}\in[0,1]$ . Since $\ell^{\prime}_{i}\leq h^{\prime}_{i}(\mathbf{x})\leq u^{\prime}_{i}$ for all
$\mathbf{x}\in\mathcal{X}$ , Equation ( 16 ) holds on
all of $\mathcal{X}$ . 

Figure 14: Linear relaxation of ReLU. On the input interval
$[\ell^{\prime}_{i},u^{\prime}_{i}]$ , ReLU (black) lies between the upper
relaxation line (red) and the lower relaxation line (blue), whose slope
$\alpha_{i}\in[0,1]$ is free; the dashed line is $\alpha_{i}=1$ , and
$\alpha_{i}=0$ is the $h^{\prime}_{i}$ -axis. Dotted lines mark the
interval ends $\ell^{\prime}_{i}$ and $u^{\prime}_{i}$ . 
#### J.3.4 Non-linear Operator 
For an elementwise operator $\mathbf{h}=\sigma(\mathbf{h}^{\prime})$ with
the relaxation of Equation ( 16 ), the rule in
Equation ( 3 ) uses
$\mathbf{R}^{-}=\operatorname{diag}(\mathbf{r}^{-})$ and
$\mathbf{R}^{+}=\operatorname{diag}(\mathbf{r}^{+})$ . It gives
$\underline{\mathbf{A}}\mathbf{h}+\underline{\mathbf{d}}\geq\underline{\mathbf{A}}^{\prime}\mathbf{h}^{\prime}+\underline{\mathbf{d}}^{\prime}$ and
$\overline{\mathbf{A}}\mathbf{h}+\overline{\mathbf{d}}\leq\overline{\mathbf{A}}^{\prime}\mathbf{h}^{\prime}+\overline{\mathbf{d}}^{\prime}$ . 

The coefficient update only rescales entries, preserving the shape of
$A$ ; the offset update sums the selected intercept contributions across
neurons. Positive lower-bound coefficients use the lower line, negative
ones use the upper line, and upper-bound coefficients use the opposite
choices. Preservation of the invariant inequality follows from
Appendix J.3.1 with these diagonal matrices. 

#### J.3.5 Other Operators 
Table 17: Operators supported by $\alpha\beta$ -CROWN, reproduced from Li et al. (2026, Table I) . Each follows either the exact linear
pattern or the relaxed non-linear pattern of
Appendix J.3 . 
| Category | Operators |
|---|---|
| Element-wise arithmetic & math | add, sub, mul, div; neg, pow, abs, square, reciprocal, exp, log, sqrt; sin, cos, tan, atan |
| Nonlinear activations | relu, hardtanh; tanh, sigmoid, gelu |
| Reduction | reduce sum, reduce mean, reduce max; max, min |
| Linear / Matrix | linear; matmul |
| Convolutional | conv2d; conv transpose2d |
| Shape manipulation | reshape, flatten; transpose; squeeze, unsqueeze; expand; concat, slice; gather |
| Stochastic / Regularization | dropout; softmax | 
Operators in Table 17 follow the same two
patterns. Linear ones, such as matmul, convolution, shape manipulation,
and sums, are substituted exactly, as in the affine rule. Nonlinear ones
are enclosed by relaxation lines, and $\operatorname{clampmult}$ chooses the line for each
weight. Zhang et al. (2018) derive relaxations for
general activation functions, and auto_LiRPA ( Xu et al., 2020 ) applies linear bound propagation to general computational graphs.
Operators with several inputs, such as mul and max, are bounded, using
interval bounds on each input, by linear functions of all their inputs;
$\operatorname{clampmult}$ is then applied to each input’s coefficients. Composite
operators such as softmax are decomposed into simpler operators and
bounded piece by piece ( Shi et al., 2020 ) . 

### J.4 Slopes in $\alpha$ -CROWN 
Every slope choice in $[0,1]$ gives a valid lower relaxation line, so
every projected optimization iterate preserves the invariant inequality.
Starting from CROWN’s heuristic slopes and retaining the best numerical
bounds, including the initial ones, ensures that the returned bounds
are no looser than the initialization. 

Slopes are separate for $\underline{\mathbf{A}}$ and $\overline{\mathbf{A}}$ , for each domain, and for each
pass. Within a pass, row $j$ of $\underline{\mathbf{A}}$ has its own lower-line slope
vector $\mathbf{r}_{j}^{-}$ , with $r^{-}_{ji}=\alpha_{ji}$ for each neuron $i$ 
with $\ell^{\prime}_{i} < 0 J.3.1 applies to each row unchanged. The upper matrix $\overline{\mathbf{A}}$ has its own slopes, used where $\overline{A}_{ji} < 0$ . The optimization target, the sum of the entries
of $\boldsymbol{\ell}$ , is differentiable almost everywhere in the slopes.
The gradient with respect to an intermediate pass’s slopes collects a
contribution from every row of the later passes that read its bounds,
and these contributions are summed
(Section 3.3 ); each step projects the
slopes back onto $[0,1]$ . 

### J.5 Batching Details 
Each batch item has its own input region, specification, bounds, and
relaxation state. Stacking $A$ matrices across items gives an
$[m,B,n_{t}]$ tensor; bound propagation
acts independently on each item ( Xu et al., 2020 ; Xu et al., 2021 ) .
For disjunctive properties, items may pair an input region with an OR
branch; objective rows encode that branch’s constraints. 

Figure 15: A batch of $A$ matrices. Each domain $s$ has its own
$m\times n_{t}$ matrix $\underline{\mathbf{A}}_{s}$ ; stacking $\underline{\mathbf{A}}_{1},\ldots,\underline{\mathbf{A}}_{B}$ adds a
depth dimension. Every rule acts on each matrix separately. 

## Appendix K Parallel CROWN Execution Details 
This appendix expands the row partition and bound exchanges introduced
in Section 3.2 . 

### K.1 One Parallel Bound Pass 
Figure 4 in the main text illustrates
the single-pass computation. The following details describe its row
partition and communication. 

Bound backward rules act independently on each objective row
(Section 2.3 ). We therefore partition the rows across
GPUs and replicate the weights (Figure 4 c).
Each GPU
seeds only its rows of $C$ or $I$ , applies the unmodified rules to an
$A$ block of height $m/2$ with unchanged width and batch depth $B$ , and
concretizes its own rows without communication. Splitting $m$ rows over
$R$ GPUs thus divides both the $A$ -matrix memory and the
matrix-multiplication work of the pass by $R$ , and each GPU can further
process its rows in chunks to bound its peak memory. 

After concretization, each GPU holds the bounds of its own rows only,
so no GPU holds the result of the pass. An All-Gather, the collective in
which every GPU contributes its slice and receives all slices, joins
them in row order (Figure 4 c,
left). Every row went through the same rules as in the serial pass, so
the gathered block equals the bounds of linear bound propagation
(Figure 4 a), and every GPU holds
it. Parallel linear bound propagation thus takes the same seed and returns
the same bounds as a serial pass, so it can replace any pass of CROWN.
The All-Gather moves only the $2mB$ lower and upper bounds, against
$mBn$ entries of the $A$ matrix, which never leaves its GPU. 

### K.2 Pass Dependencies and Communication 
We preserve CROWN’s pass dependencies (Section 2.3 )
and run each pass as a parallel linear bound propagation
(Figure 5 ):
every row of Figure 12 becomes one lane
per GPU, seeded with that GPU’s rows of $I$ or $C$ . The intermediate
bounds are what shapes this design. Each GPU’s rows in the next pass
span all neurons of the layer, so its ReLU rule needs the complete
intermediate bounds, not only those of the neurons it owns. The All-Gather that
ends each nested pass supplies exactly these: every GPU receives the
bounds that CROWN hands to the next pass, so the green tapes carry the
same values in both figures, and every ReLU rule runs unchanged. The
final pass ends with a Gather instead, since only the caller needs
$(\ell,u)$ . 

The Bounding Objectives of a nested pass are the $n$ neurons of one
layer, so its All-Gather moves $2Bn$ numbers: each GPU contributes the lower and upper bounds of its $n/2$ neurons for
all $B$ domains and receives all $n$ , in neuron order; nothing is
summed. Every GPU thus performs a $1/R$ share of each pass’s $A$ -matrix
updates, and the only communication is one All-Gather per nested pass.
Parallel $\alpha$ -CROWN (Section 3.3 )
keeps this partition and adds the All-Reduce of the gradients of
the duplicated slopes. 

### K.3 Memory Scaling and Chunk-Size Ablation 
As Equation ( 7 ) predicts, the per-GPU peak
of CROWN does not depend on the GPU count, and the chunk size $k$ trades
memory for time. We run CROWN on VGG-16/Yurt on B200 GPUs with an input
batch of one, sweep $G\in\{1,2,4,8\}$ at $k=64$ and
$k\in\{16,32,64,128\}$ at $G=4$ , and report the maximum per-GPU allocated
memory during bound computation. At $k=64$ , the peak stays at 7.96 GiB
from one to eight GPUs (Figure 16 a). At four
GPUs, the model and the cached bounds stay at 0.56 and 0.14 GiB, while
the chunk working memory grows about linearly with $k$ , from 1.6 GiB at
$k=16$ to 13.1 GiB at $k=128$ (Figure 16 b).
Over the same range, bound computation becomes $4.77\times$ faster, from
799.3 to 167.7 s (Figure 17 ). 

Figure 16: Memory scaling of CROWN on VGG-16/Yurt. (a) Per-GPU peak at $k=64$ . (b) Peak and its parts on four GPUs. Figure 17: CROWN time against chunk size. VGG-16/Yurt on four B200 GPUs, one run per chunk size. Time
includes worker startup and result transfer. 

## Appendix L Details of Parallel $\alpha$ -CROWN 
This appendix gives the storage and placement of shared $\alpha$ modes and
the proof that the gradient backward of
Section 3.3 computes the same gradient as
$\alpha$ -CROWN. 

### L.1 Shared $\alpha$ Modes 
Table 18: How $\alpha$ can be stored for one ReLU layer and one pass.
Every option keeps separate slopes for each domain and for the lower
and upper bounds. 
| Option | Slopes stored | Per objective |
|---|---|---|
| Per-objective | One slope vector for every objective; always used for the final pass. | Yes |
| Sparse | Slope vectors only for the objectives of an intermediate pass whose bounds are still needed, found through a lookup. | Yes |
| Channel-shared | For a convolutional layer, all objectives in one output channel share a slope vector. | No |
| Layer-shared | All objectives of an intermediate pass share one slope vector. | No | 
$\alpha$ -CROWN keeps one $\alpha$ tensor for every pair of a ReLU layer
and a pass that crosses it, stored as in Table 18 .
A pass assigns its chunks to the same GPUs in every iteration, so
each GPU keeps the per-objective and sparse $\alpha$ of its own chunks,
with their gradients and Adam states; this is the sliced $\alpha$ of
Equation ( 8 ). A channel-shared or
layer-shared slope vector can be read by objectives on several GPUs, for
example a channel whose objectives span chunks on two GPUs. Each of these
GPUs keeps a copy, the duplicated
$\alpha$ , and an All-Reduce sums its gradient. Adam and clipping to
$[0,1]$ act entry by entry, so the copies stay identical and each GPU
updates its $\alpha$ without further communication. When tighter
intermediate bounds change which objectives a chunk holds, the affected
$\alpha$ moves to its new owner together with its Adam states. 

### L.2 Gradient Backward 
Number the passes $s=1,\dots,S$ in CROWN’s order, with $S$ the final
pass, and write $y_{s}=(\boldsymbol{\ell}_{s},\mathbf{u}_{s})$ for the bounds of
pass $s$ . Pass $s$ computes 

$y_{s}=f_{s}(\alpha_{s},\,y_{1},\dots,y_{s-1})$ (17) 
from its slopes $\alpha_{s}$ and the bounds of earlier passes, and the loss
$\mathcal{L}$ is the sum of the final lower bounds $\boldsymbol{\ell}_{S}$ 
(Eq. 6 ). Each $\alpha_{s}$ is read only by
pass $s$ . 

The gradient backward of Section 3.3 accumulates at the boundary of pass $s$ 

$\delta_{S}=\frac{\partial\mathcal{L}}{\partial y_{S}},\qquad\delta_{s}=\sum_{t>s}\Bigl(\frac{\partial f_{t}}{\partial y_{s}}\Bigr)^{\!\top}\delta_{t}\quad(s (18) 
and then obtains the gradient of $\alpha_{s}$ as
$(\partial f_{s}/\partial\alpha_{s})^{\top}\delta_{s}$ . This equals
$\mathrm{d}\mathcal{L}/\mathrm{d}\alpha_{s}$ , the gradient of one gradient
backward through all passes, up to floating-point summation order. 

Proof. $y_{s}$ affects $\mathcal{L}$ only through the later passes $f_{t}$ , $t>s$ ,
so by the chain rule
$\mathrm{d}\mathcal{L}/\mathrm{d}y_{s}=\sum_{t>s}(\partial f_{t}/\partial y_{s})^{\top}\,\mathrm{d}\mathcal{L}/\mathrm{d}y_{t}$ . The passes are visited in reverse
order, so every $\delta_{t}$ with $t>s$ is complete before pass $s$ is
visited; by induction from $s=S$ , $\delta_{s}=\mathrm{d}\mathcal{L}/\mathrm{d}y_{s}$ .
$\alpha_{s}$ affects $\mathcal{L}$ only through $f_{s}$ , so
$\mathrm{d}\mathcal{L}/\mathrm{d}\alpha_{s}=(\partial f_{s}/\partial\alpha_{s})^{\top}\delta_{s}$ . 

Each product with a transposed Jacobian of $f_{t}$ needs only the
computation of pass $t$ . Recomputing pass $t$ from the same $\alpha_{t}$ 
and $y_{1},\dots,y_{t-1}$ reproduces it exactly, because linear bound
propagation is deterministic (our parallel $\alpha$ -CROWN runs use
PyTorch’s deterministic GPU kernels) and $\alpha$ is updated only after the
gradient backward. Across GPUs, the rows of $f_{t}$ are split, and each
product is the sum of the products of the row blocks. Each GPU computes
the products of its own rows; the All-Reduces of the boundary gradients
and of the duplicated $\alpha$ gradients add them up, which
changes only the order of floating-point sums.
∎ 

### L.3 Measured Memory Breakdown 
On Yurt, the measured memory follows
Equation ( 8 ): the sliced $\alpha$ falls
about as $1/G$ , and the other terms stay constant
(Table 19 ). We run Yurt on one, four, and
eight B200 GPUs with $k=64$ and count the storage live at the backward
peak of the highest-memory worker. From one to eight GPUs, the peak falls
by 18.8 GiB, all of it sliced $\alpha$ , while working memory stays at
60.2 GiB; at eight GPUs, the sliced $\alpha$ of a worker ranges from 2.1
to 2.8 GiB. A separate Yurt trace on two RTX 5090 GPUs identifies the
weight buffers, which separates $M_{\text{net}}$ from working memory.
Table 5 (b) instead reports the $\alpha$ state
after an update, on RTX PRO 6000 GPUs. 

Table 19: Memory at the Yurt backward peak on the highest-memory
worker (GiB). The parts add up to the allocator peak. 
| Component | Symbol | 1 GPU | 4 GPUs | 8 GPUs |
|---|---|---|---|---|
| Weights and buffers | $M_{\text{net}}$ | 1.13 | 1.13 | 1.13 |
| Bounds and gradients | $M_{\text{bounds}}$ | 0.41 | 0.41 | 0.41 |
| Duplicated $\alpha$ | $M_{\alpha}^{\text{dup}}$ | 0.00 | 0.02 | 0.02 |
| Sliced $\alpha$ | $M_{\alpha}^{\text{sliced}}/G$ | 21.63 | 5.45 | 2.79 |
| Working memory | $\max_{s}M_{s}^{\alpha}(k)$ | 60.15 | 60.16 | 60.16 |
| Peak | $M_{\alpha\text{-CROWN}}$ | 83.31 | 67.17 | 64.51 |