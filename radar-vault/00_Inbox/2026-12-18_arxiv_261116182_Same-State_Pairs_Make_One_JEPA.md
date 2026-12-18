---
type: paper
created: 2026-12-18
tags:
- type/paper
- type/web-capture
status: draft
confidence: low
source: https://arxiv.org/abs/2611.16182
arxiv: '2611.16182'
authors:
- Xin Li
fulltext: true
wiki_status: ingested
ingested_at: '2026-12-18'
ingested_hash: 3680e7bb2b4871696d0d5d9058c1bc4d892b2040
---

# Same-State Pairs Make One JEPA Proof of the Platonic Representation Hypothesis Vacuous

> Nguồn: https://arxiv.org/abs/2611.16182 · arXiv:2611.16182
> Xin Li · 2026-11-12

## Abstract

In a Joint-Embedding Predictive Architecture (JEPA), the JEPA proof of the Platonic Representation Hypothesis (PRH) assumes that every observation determines the world state and that a spectral gap makes minimizers unique up to rotation. Under the hard-whitening population objective, same-state positive pairs make the induced world kernel the identity: every centered whitened state function is a global minimizer, and, when $d_z-1\ge 2k$, two minimizers can have best-rotation squared residual $2k$. The uniqueness claim is conditional; for $k<d_z-1$, where $d_z$ is the number of world states, this limit makes its premise unsatisfiable, so the claim has no content there. The experiments that motivate it leave the assumption: a caption sees only part of an image, and the paper states no experiment meets its hypotheses exactly. The theorem does not reach those experiments, and for $k<d_z-1$ its idealized same-state limit is vacuous. One of the paper's four quantitative results survives: a gap-free lower bound. Its bound vanishes only at perfect scene-explained fraction; it bounds alignment error but cannot certify good-view alignment. A canonical frame is determined only up to a rotation and a latent permutation. Paired samples fix the relative frame at effective rank $k$; a global rotation remains. Component semantics fix the relative permutation only up to signs; value anchors fix it once the mixing frame is pinned. A resource--gauge ledger records which resource fixes which gauge.

## Toàn văn (arXiv HTML)

Same-State Pairs Make One JEPA Proof of the Platonic Representation Hypothesis Vacuous A Correction and a Gauge Ledger 
Xin Li Affiliation: Shenzhen University of Advanced Technology Email: suat25000420@stu.suat-sz.edu.cn 
November 2026 
## 1 Introduction 
Consider two views of one scene in the paper’s idealized model, where every view determines the world state. The induced positive-pair kernel is the identity: the objective can be driven to zero by any whitened function of the state, so two trained encoders can be orthogonal. This is not an optimization failure. It is what the idealized same-state model asks for. 

The numbers are not marginal. With $|Z|=60$ world states and $k=8$ embedding dimensions, the minimizer set is a Stiefel manifold of dimension $436$ , while a single rotation orbit has dimension $28$ . When the state space is large enough, two global minimizers can have best-rotation squared residual $2k$ , the maximum possible. For $k=3$ , that is $6$ out of $6$ . 

This matters because the Platonic Representation Hypothesis (PRH) conjectures that representations converge as models scale [ 1 ] ; a recent JEPA-based theorem states a precise version, agreement up to one rotation [ 2 ] . 1 1 1 This note comments on arXiv:2610.39302v1 (29 October 2026). 2 2 2 An AI writing assistant was used in preparing this manuscript; the author is responsible for all content. The theorem assumes injective renderings and that minimizers are unique up to rotation; its Proposition 1 gives this under a spectral gap. The experiments that motivate it leave the injective assumption: a caption sees only part of an image. The distinction between the idealized limit and the experiments matters for evaluation: agreement can be high because two encoders share a subspace while the rotation between them stays a free gauge, so an agreement number computed through a fitted rotation certifies an aligning rotation, not the uniqueness assumption on which the theorem rests. The question is whether the theorem applies to the evidence it is meant to explain, and what information would make “identifiable up to a rotation” a scientific statement. This note separates the two questions. It offers a correction and a resource–gauge ledger, not a new convergence theorem. 

The paper’s formal object is more general than its motivating sentence. Appendix A.4 of [ 2 ] lets good views be any symmetric positive-pair law $(z,z^{\prime})\sim\pi$ , while its Introduction and Figure 1 describe them as “two observations of one scene.” In the injective model the latter reading gives $z=z^{\prime}$ : two observations of one scene are two renderings of one state. We therefore read the theorem under both readings. If $\pi$ is general, the paper’s Theorem 1 is conditional on a uniqueness premise that the experiments do not establish; if the same-state reading is intended and $1\leq k 1 makes that premise unsatisfiable. The two readings support the same conclusion about the evidence: the theorem does not carry over to the experiments. 

We establish four claims. The labels are evidence levels: L0 is proved at the population level, L1 is a classical condition with order-level rates, and L2 is a synthetic numerical check. 
C1 (L0). At the state level, same-state positive pairs make the induced world kernel the identity, and every centered whitened state function is a global minimizer. Under an injective observation, this lifts to encoders: the pair operator is a conditional-expectation projection. C2 (L0). When there are at least $2k$ centered state dimensions, two global minimizers can have best-rotation squared residual $2k$ , the maximum possible. The gap-assuming uniqueness theorem is therefore vacuous on the same-state regime of the model; the experiments lie outside the theorem’s premises. C3 (L0). For the good-view alignment claim, one of the paper’s four quantitative representation results survives: a gap-free lower bound. At perfect scene-explained fraction its bound is zero; for imperfect views it is positive but cannot certify good-view alignment. C4 (L0/L1). Identifiability requires two gauges. Paired samples of effective rank $k$ fix the continuous relative $O(k)$ gauge; a global $O(k)$ remains. Component semantics identify the relative permutation only up to signs; value anchors fix it once the mixing frame is pinned. Neither is supplied by the JEPA objective. 

Recent work on representation identifiability and PRH studies near-identifiability [ 6 ] , lattice structure [ 7 ] , displacement geometry [ 8 ] , structure-over-geometry [ 9 ] , and multi-way alignment [ 10 ] . These papers study different notions of representation convergence. Two concurrent notes sharpen the boundary. Xu [ 4 ] gives globally certified counterexamples for the Gaussian-regularized extension: pooled Gaussian matching can make every global minimizer retain nuisance, so uniqueness fails for specified soft objectives. That result targets the soft objective; this note targets the hard-whitening population objective in the same-state limit. Syrota et al. [ 5 ] characterize when unpaired alignment is identifiable from the symmetries of the data distribution; our gauge ledger is the paired and anchored counterpart. This note asks whether a specific proof applies to its own evidence. 

The rest of the note answers three questions. (Q1) Does the theorem apply? On the experiments it does not: caption views are lossy, so the injective-rendering premise fails. Within the premise, same-state pairs make the kernel diagonal and the uniqueness theorem vacuous (Section 2 ). (Q2) What survives? One gap-free lower bound survives, but it cannot certify good-view alignment (Section 3 ). (Q3) What would identifiability take? Two gauges must be fixed, one continuous and one discrete (Section 4 ). Section 5 checks the claims on small CPU experiments. Section 6 states what changes for PRH and JEPA. 

## 2 Question 1: Does the theorem apply? 
This section separates two failures. It first records what happens when positive pairs join observations of the same world state: the induced world kernel is the identity and the uniqueness conclusion collapses. It then explains why the paper’s experiments are outside the theorem’s premise. 

### 2.1 The pair kernel degenerates 
#### Notation. 
$Z$ is a finite world with $p(z)>0$ and $d_{z}=|Z|$ ; $\pi$ is a symmetric positive-pair law with both marginals $p$ ; $\Pi_{zz^{\prime}}=\pi(z,z^{\prime})$ , $D=\operatorname{diag}(p)$ , $K_{\pi}=D^{-1/2}\Pi D^{-1/2}$ is the world kernel, and $T_{\pi}=D^{-1}\Pi$ is the associated Markov operator on state functions. An encoder is a map $h:Z\to\mathbb{R}^{k}$ ; it is centered if $\mathbb{E}h=0$ and whitened if $\mathbb{E}hh^{\top}=I_{k}$ . The hard-whitening population objective minimizes the prediction term subject to whitening; $\Omega$ denotes the anti-collapse term, and $\Omega\in\{0,\infty\}$ in the hard limit. The scene-explained fraction $\rho$ is defined in Section 3 . The state-kernel operator $T_{\pi}$ acts on the centered subspace of $L^{2}(p_{Z})$ ; the observation-level operator $T_{s}$ , introduced in Section 4 , acts on the centered subspace of $L^{2}(P_{X})$ , where $\lambda_{1}\geq\lambda_{2}\geq\cdots$ are its eigenvalues.
Write $p_{Z}=p$ for the state marginal. A spectral JEPA of dimension $k$ minimizes 

$\mathbb{E}_{(z,z^{\prime})\sim\pi}\|h(z)-h(z^{\prime})\|^{2}\hskip 10.00002pt\text{subject to}\hskip 10.00002pt\Omega(h)=0$ 
over centered, whitened $h:Z\to\mathbb{R}^{k}$ ; this is the hard-whitening population objective, with $\Omega$ the anti-collapse regularizer and $\Omega\in\{0,\infty\}$ its hard constraint. Write $L_{\pi}(h)=\mathbb{E}_{(z,z\prime)\sim\pi}\|h(z)-h(z\prime)\|^{2}$ for this prediction term. The paper also studies a soft SIGReg term [ 3 ] ; its Proposition 1 does not cover uniqueness under that term, and we do not use soft-SIGReg minimizers here. On the hard objective, for $1\leq k 
Lemma 1 (State level, L0) . On the hard-whitening population objective, if $\pi=\operatorname{diag}(p)$ , then $K_{\pi}=I$ and $T_{\pi}=I$ . Every centered, whitened $h$ satisfies $\Omega(h)=0$ and has zero prediction term. Every eigenvalue of $K_{\pi}$ is $1$ . For every $1\leq k 

Proof. A same-state pair has $z=z^{\prime}$ almost surely, so $L_{\pi}(h)=0$ for every centered whitened $h$ and $K_{\pi}=I$ . The eigenvalue- $1$ eigenspace is the whole state-function space; restricted to centered functions it has dimension $d_{z}-1$ .
∎ 

In words: same-state positives never join two different states, so the state graph has no cross-state edges; the prediction term therefore charges nothing for any function of the state, and every centered whitened such function is a global minimizer. 

Remark 1 (Observation level, L0) . If a view is an injective rendering of $Z$ , the observation pair operator is the conditional-expectation projection realizing $T_{\pi}$ , so the state-level conclusion lifts to encoders. Captions are not injective; the paper says so. The state-level argument itself needs no injectivity. 

For $|Z|=60$ and $k=8$ , the minimizer set has dimension $k(|Z|-1)-k(k+1)/2=436$ . A single rotation orbit has dimension $28$ . “Unique up to rotation” fails by a wide margin. 

### 2.2 The failure is orbit-level 
A natural weakening says that every minimizer is approximately related to every other by a rotation. This is also false. 

Proposition 1 (Orbit-level failure, L0) . Let $\pi=\operatorname{diag}(p)$ and $1\leq k 

$\mathbb{E}\|f-Qg\|^{2}=2k\hskip 10.00002pt\text{for every }Q\in O(k),$ (1) 
in particular, the best-rotation residual is $2k$ , the maximum possible. The smallest nontrivial instance is $|Z|=3$ , $k=1$ : any two orthogonal centered unit-variance state functions are global minimizers with best-rotation squared residual $2$ . 

Proof. Lemma 1 makes every centered whitened state function a global minimizer. Choose $2k$ mutually orthogonal, centered, unit-variance state functions and split them into two blocks $f$ and $g$ . Both are global minimizers and $\mathbb{E}[fg^{\top}]=0$ . Hence, for every $Q\in O(k)$ , 

$\mathbb{E}\|f-Qg\|^{2}=\|f\|^{2}+\|g\|^{2}-2\operatorname{tr}(Q\mathbb{E}[gf^{\top}])=2k.$ 
For the best-rotation residual, whitening makes every singular value of $\mathbb{E}[fg^{\top}]$ at most one, so $\min_{Q\in O(k)}\mathbb{E}\|f-Qg\|^{2}$ lies in $[0,2k]$ and equals $2k$ exactly when the two subspaces are orthogonal. At $d_{z}-1\geq 2k$ the construction is feasible. For $k=3$ a numerical instance gives residual $6.0000$ out of $6$ .
∎ 

The construction is feasible only when the centered state-function space has dimension at least $2k$ ; at $d_{z}=2k$ it is not. The smallest case $|Z|=3$ , $k=1$ is minimal because $|Z|=2$ gives $k=d_{z}-1$ , the boundary at which Lemma 1 says uniqueness is trivial. 

### 2.3 Which results survive the degeneracy? 
The paper’s Theorem 1 assumes that minimizers are unique up to rotation; its Proposition 1 supplies this under a spectral gap. The paper’s Theorems 2 and 4 and Proposition 3(i) also require a gap. At same-state positives with $1\leq k 
Flickr and Recap compare caption views of one image. At the world-kernel level these pairs are same-state, so the induced world kernel is the identity. But the views are captions, not injective renderings, and the paper notes that this premise fails [ 2 ] . For these experiments the paper’s Theorem 1 is inapplicable because the injectivity premise fails; in the sufficient-rendering limit and for $1\leq k [ 2 ] , five classes of six states each are used ( $|Z|=30$ ). For the class-inner complete kernel with self-links, the natural reading of the caption, we compute the uncentered spectrum $1^{\times 5},0^{\times 25}$ ; after centering, the spectrum is $1^{\times 4},0^{\times 25}$ . For this kernel, the only nonzero gap of the centered kernel occurs at $k=C-1=4$ with $C=5$ , which is exactly the evaluated point. Chain-like kernels can produce additional gaps, so this last claim is kernel-dependent. 

| Original result | What it asserts | Premise relevant here | Status in the same-state limit and in the experiments |
|---|---|---|---|
| Theorem 1 (with Proposition 1) | shared representation up to one rotation | injective renderings; shared $\pi$ ; minimizers unique up to rotation (spectral gap) | premise empty in the same-state limit for $1\leq k ; experiments leave the injective premise |
| Theorem 2 (kernel mismatch) | misalignment bounded by kernel mismatch | spectral solutions; eigengap $\delta=\mu_{k}-\mu_{k+1}>0$ | no gap for $1\leq k in the same-state limit; at $k=d_{z}-1$ the theorem applies trivially (bound zero) |
| Theorem 3 (nuisance costs alignment) | gap-free lower bound from the scene-explained fraction | centered, whitened encoders; no gap | survives; positive bound for imperfect views; cannot certify good-view alignment |
| Theorem 4 (views and data set the kernel) | a spectral solution is close to the kernel’s spectral embedding, and paired modalities align within the theorem’s two error terms; a gap separates state from nuisance | gap $\delta_{m}=\mu_{k}-\max(\mu_{k+1},\eta_{m})>0$ ( $\eta_{m}$ largest nuisance eigenvalue) | no gap for $1\leq k in the same-state limit; at $k=d_{z}-1$ the theorem applies trivially ( $\tau_{m}=0$ ); experiments do not verify its hypotheses |
| Proposition 3(i) | a good-view JEPA learns a function of the state ( $\rho=1$ ) | gap $\mu_{k}>\max(\mu_{k+1},0)$ | no gap for $1\leq k ; trivial at $k=d_{z}-1$ |
| Proposition 2 (k pairs) | $k$ pairs in general position identify the rotation | paired rank $k$ | refined below by the partial-rank case | 
Table 1: The original results, their premises, and their status here. “Gap” means the spectral gap used for uniqueness in the original; among Theorems 1–4, Theorem 3 is the one result that does not use it. The eigenvalues of the original’s world kernel $K_{\pi}$ of the relevant positive-pair law are $1=\mu_{0}\geq\mu_{1}\geq\cdots$ , where $\mu_{|Z|}:=-\infty$ , and $\tau_{m}$ is the approximation-error bound of its Theorem 4. Table 1 records the mapping: for $1\leq k 

## 3 Question 2: What survives? 
This section isolates the one result that survives the degenerate regime and states its limit. 

The survivor is a lower bound on alignment error. It uses the scene-explained fraction of an encoder, $\rho(f)=\operatorname{tr}(C_{f}^{1/2})/k$ , where $C_{f}=\operatorname{Cov}(\mathbb{E}[f(X)\mid Z])$ is the covariance of the scene-related part of $f$ . The paper’s Theorem 3 [ 2 ] states the bound we use: for centered, whitened encoders $f_{1},f_{2}$ of paired observations of one state with independent nuisances, 

$\min_{Q\in O(k)}\mathbb{E}\|f_{1}-Qf_{2}\|^{2}\geq 2k\left(1-\min_{m\in\{1,2\}}\rho(f_{m})\right).$ (2) 
The original theorem states this minimum over $Q$ ; the for-every- $Q$ form follows. It is a bound on aligned error, not an overlap between the two views’ signal subspaces. The bound needs no spectral gap, so Lemma 1 does not affect it. In one synthetic construction (L2), $\rho\approx 0.79$ and $0.497$ give errors $2.09$ and $4.14$ against bounds $1.26$ and $3.02$ , respectively. 

At the sufficient-rendering limit ( $\rho=1$ ) the bound is zero, but the constructed residuals are not zero: the bound is not attained. Two synthetic constructions (L2) give squared residuals $1.34$ and $4.58$ for these $k=3$ constructions, where the maximum possible residual is $2k=6$ (the first from the final $\rho=1$ construction printed by verify_review.py (last line), the second from N1-5 of verify_N1.py ; both single fixed-seed draws). In that limit the good-view encoders are state functions ( $\rho=1$ ), so the bound is zero. Proposition 2 shows that a zero bound carries no alignment information. 

This limits the paper’s claim, not its experiments. A theorem being inapplicable is not the same as the experiment being wrong. The experiments remain evidence for a controlled ordering of view quality. They do not establish convergence up to rotation. 

Proposition 2 (Limits of the survivor, L0) . At $\rho=1$ the bound ( 2 ) is zero. If $d_{z}-1\geq 2k$ , there exist centered, whitened state functions $f,g$ with $\rho(f)=\rho(g)=1$ and $\mathbb{E}\|f-Qg\|^{2}=2k$ for every $Q\in O(k)$ . The bound therefore cannot certify good-view alignment. 

Proof. A centered, whitened state function has $C_{f}=I_{k}$ , hence $\rho(f)=1$ ; the lower bound is then $2k(1-1)=0$ . The second claim is the construction of Proposition 1 : the two blocks are state functions and are whitened, and the residual is $2k$ for every orthogonal $Q$ .
∎ 

## 4 Question 3: What would identifiability take? 
This section answers the constructive question. If same-state pairs carry no identifiability, what does? Two gauges organize the answer. 

### 4.1 A subspace, not a frame 
The first object to identify is the subspace that is actually identifiable. Let $X$ be an observation with law $P_{X}$ and channel $P_{X\mid Z}$ . A same-state pair $(X,X^{\prime})\sim P_{s}$ is one in which, given $Z=z$ , the two views are conditionally independent with common conditional law $P_{X\mid Z=z}$ (hence common marginal $P_{X}$ ). For such pairs, define $T_{s}=AA^{*}$ with $(A\varphi)(x)=\mathbb{E}[\varphi(Z)\mid X=x]$ and $A^{*}f(z)=\mathbb{E}[f(X)\mid Z=z]$ . For $0\leq\varepsilon\leq 1$ , expand the loss for the positive-pair mixture $P_{+}^{\varepsilon}=\varepsilon P_{s}+(1-\varepsilon)P_{X}\otimes P_{X}$ : 

$L_{\varepsilon}(f)=2k-2\varepsilon\sum_{j=1}^{k}\langle f_{j},T_{s}f_{j}\rangle.$ (3) 

Theorem 1 (L0) . For centered and whitened $f$ and $k\geq 1$ , if $\operatorname{rank}(T_{s})\geq k$ , then for every $\varepsilon>0$ , the span of any global minimizer of ( 3 ) is a $k$ -dimensional subspace of the top eigenspace of $T_{s}$ ; it contains every eigenvector with eigenvalue greater than $\lambda_{k}$ . If $\lambda_{k}(T_{s})>\lambda_{k+1}(T_{s})$ , the span is the unique top- $k$ eigenspace and the encoder is unique up to right multiplication by $O(k)$ . For $\varepsilon>0$ , if $\operatorname{rank}(T_{s}) 

Here the top eigenspace means the eigenspace of $T_{s}$ for eigenvalues at least $\lambda_{k}$ ; a top- $k$ eigenspace is a $k$ -dimensional subspace of it containing every eigenvector with eigenvalue $>\lambda_{k}$ .
The eigenvalues of $T_{s}$ are squared canonical correlations, so the top- $k$ eigenspace is a canonical correlation analysis (CCA) object [ 18 ] . It is also the target of spectral contrastive methods [ 16 , 17 ] . The rotation in PRH is therefore a gauge of the factorization, not a recoverable coordinate of the world. 

### 4.2 How many pairs? 
The next question is how many synchronized pairs are needed to fix the continuous gauge. Views form vertices of a pairing graph; an edge carries $m_{e}$ synchronized pairs. In whitened coordinates, let $(x_{i},y_{i})_{i=1}^{m_{e}}$ satisfy $y_{i}=Qx_{i}$ for an unknown relative map $Q\in O(k)$ , and set $\mathbf{X}=[x_{1},\dots,x_{m_{e}}]^{\top}$ , $\mathbf{Y}=[y_{1},\dots,y_{m_{e}}]^{\top}$ , and $r=\operatorname{rank}(\mathbf{X})$ . Thus $\mathbf{Y}=\mathbf{X}Q^{\top}$ . 

Theorem 2 (L0/L1) . If $r=k$ , then $Q$ is uniquely determined by orthogonal Procrustes. If $r 1$ , the orthogonal Procrustes estimate has operator-norm error $O_{P}(\sigma\sqrt{k/m_{e}})$ ; consequently $m_{e}\gtrsim k\sigma^{2}/\tau^{2}$ suffices for target error $\tau$ . 

The paper’s Proposition 2 already shows that $k$ pairs in general position identify the rotation. The theorem records the partial-rank boundary, the reflection at $r=k-1$ , and the noise cost; it refines that proposition rather than replacing it.
Even with a connected pairing graph and $m_{e}\to\infty$ on every edge, each connected component retains one common $O(k)$ . If $c$ is the number of connected components, the residual is $O(k)^{c}$ . Paired data fix only the relative frames, never the global one. 

### 4.3 Which structure helps? 
For the gauge discussion set $d=k$ : the latent dimension is $k$ , and the permutation section writes $d$ for this same number of latent coordinates. The next question is which known noise or constraints can break the continuous symmetry. Homoscedastic known noise is neutral. If the joint noise covariance $\Sigma$ is known, invertible and independent of $z$ , block whitening is a reversible reparameterization. It leaves the identifiability group unchanged. Rotation-invariant constraints, such as the full space, the orthogonal group, rank or spectral-norm constraints, also leave the $O(k)$ symmetry intact. The positive semidefinite cone is invariant under conjugation, not under the model’s action $A_{m}\mapsto A_{m}Q$ ; it can break the symmetry. 

Heteroscedastic known noise can reduce the symmetry. Let $\mathcal{C}_{m}$ be the known constraint set of view $m$ . Suppose $N_{m}\mid Z=z$ has a known conditional law $\eta_{m}(\cdot\mid z)$ with the noises $N_{1},\dots,N_{M}$ conditionally independent given $Z$ , and write $X_{m}=A_{m}Z+N_{m}$ with $A_{m}\in\mathbb{R}^{n_{m}\times k}$ of full column rank. Assume $p_{Z}$ is known and fixed. We call $p_{Z}$ and each $\eta_{m}(\cdot\mid z)$ non-degenerate when their supports affinely span $\mathbb{R}^{k}$ and the observation space $\mathbb{R}^{n_{m}}$ , respectively. A symmetry acts on latents by $z\mapsto Q^{\top}z$ and on mixings by $A_{m}\mapsto A_{m}Q$ . Define 

$\displaystyle\operatorname{Stab}(p_{Z})$ $\displaystyle=\{Q\in O(k):(Q^{\top})_{\#}p_{Z}=p_{Z}\},$ $\displaystyle\operatorname{Stab}(\eta)$ $\displaystyle=\{Q\in O(k):\eta_{m}(\cdot\mid Q^{\top}z)=\eta_{m}(\cdot\mid z)\ \text{for all }m\text{ and }p_{Z}\text{-a.e. }z\},$ $\displaystyle G_{\theta}$ $\displaystyle=\{Q\in O(k):A_{m}Q\in\mathcal{C}_{m}\ \text{for all }m\},$ 
where $\theta$ collects the model parameters. 

Proposition 3 (Noise symmetries, L0) . Assume the pair $(A_{m},\eta_{m})$ is identifiable up to $O(k)$ : two parameter pairs with the same observed law are related by a common orthogonal right factor that preserves $p_{Z}$ , that is, $A^{\prime}_{m}=A_{m}R$ and $\eta^{\prime}_{m}(\cdot\mid z)=\eta_{m}(\cdot\mid Rz)$ for some $R\in\operatorname{Stab}(p_{Z})$ and all $m$ , as in the standard factor-analysis/ICA setting (for example, under a non-Gaussian $p_{Z}$ ). Then, in the full-rank, non-degenerate case ( $A_{m}$ of full column rank; $p_{Z}$ and each $\eta_{m}(\cdot\mid z)$ non-degenerate), a matrix $Q\in O(k)$ with $A_{m}Q\in\mathcal{C}_{m}$ for all $m$ is a residual symmetry, that is, it leaves $p_{Z}$ invariant and the joint law of the $X_{m}$ unchanged when the mixing is changed to $A_{m}Q$ with $\eta_{m}$ held fixed, if and only if 

$Q\in\operatorname{Stab}(p_{Z})\cap\operatorname{Stab}(\eta)\cap G_{\theta}.$ (4) 

The “if” direction needs no identifiability: $Q$ leaves $p_{Z}$ and each $\eta_{m}(\cdot\mid z)$ invariant, so $A_{m}Q(Q^{\top}Z)+N_{m}$ has the law of $A_{m}Z+N_{m}$ . The converse uses identifiability: an unchanged observed law makes $(A_{m}Q,\eta_{m})$ an equivalent parameterization of $(A_{m},\eta_{m})$ ; the two differ by a common orthogonal factor, and full column rank forces that factor to be $Q$ itself, so $Q$ must stabilize $\eta$ . Without identifiability, ( 4 ) is only a sufficient family. When $p_{Z}$ is rotation-invariant, $\operatorname{Stab}(p_{Z})=O(k)$ . For zero-mean Gaussian noise (covariance $\Sigma_{m}(z)$ ), replace $\operatorname{Stab}(\eta)$ by $H_{\Sigma}=\{Q\in O(k):\Sigma_{m}(Q^{\top}z)=\Sigma_{m}(z)\ \text{for all }m\text{ and }p_{Z}\text{-a.e. }z\}$ . If $A_{m}$ is not of full column rank or the model is not identifiable, the intersection is only a sufficient family, not a full characterization. For a non-degenerate $p_{Z}$ , the example $\Sigma(z)=\operatorname{diag}(e^{z_{1}},e^{2z_{2}},e^{3z_{3}})$ has $H_{\Sigma}=\{I\}$ ; under the identifiability assumption its residual set is trivial, so calibrated $z$ -dependent noise can remove the continuous gauge in this example. Whether the heteroscedastic model is identifiable in general is a separate question, which we do not settle. The numerical check is L2; Proposition 3 itself remains L0. Constant isotropic noise leaves $O(k)$ . If $H_{\Sigma}=O(k)$ but $p_{Z}$ has a finite stabilizer, the intersection is finite rather than continuous. 

Constraint sets are analyzed through $G_{\theta}$ . The setwise stabilizer $H_{\rm set}=\{Q:\mathcal{C}_{m}Q\subseteq\mathcal{C}_{m}\}$ is only a subgroup. A trivial $H_{\rm set}$ does not imply identifiability. Partial anchor rows spanning $r_{a}$ dimensions give $O(k-r_{a})$ . Two different sparse supports can intersect to a finite sign group. Nonnegativity alone generally leaves a continuous family and becomes a finite permutation group only in special cases such as $A_{m}=I$ . 

### 4.4 The discrete gauge: permutations 
The second gauge is discrete, namely the ordering of latent coordinates. Let $d$ be the number of latent coordinates. Suppose the observations are $X_{m}=A_{m}P_{m}Z+N_{m}$ , where $P_{m}\in S_{d}$ is an unknown permutation, identified with its permutation matrix. 

Proposition 4 (Permutation gauge, L0) . If $A_{m}$ is free and of full column rank, the observation depends only on the product $B_{m}=A_{m}P_{m}$ , and for any $P_{0}\in S_{d}$ the transformation $(A_{m},P_{m})\mapsto(A_{m}P_{0},P_{0}^{-1}P_{m})$ leaves $B_{m}$ unchanged. An absolute permutation is therefore not identifiable from the data. With $A_{m}$ free and of full column rank, the decomposition $B_{m}=A_{m}P_{m}$ has exactly $d!$ solutions, differing by such a $P_{0}$ . 

When each $A_{m}$ is square and invertible, with the frame fixed, paired data determine only the composite $M_{ml}=A_{l}P_{l}P_{m}^{-1}A_{m}^{-1}$ . Its decomposition has exactly $S_{d}$ ambiguity, that is, $d!$ solutions, and $m_{e}\to\infty$ does not remove it. If $p_{Z}$ is exchangeable, the absolute $S_{d}$ is an exact gauge even asymptotically. Pairing fixes the relative part of the continuous gauge. It does not fix the permutation gauge. 

Relative permutations can be recovered from component semantics. Suppose $Z$ has independent non-Gaussian components with pairwise distinguishable shape fingerprints, such as skewness, kurtosis or quantile shape. Scale alone is normalized away by whitening and is not a fingerprint. With $m_{e}=0$ pairs but $n\to\infty$ unpaired samples per view, single-view independent component analysis (ICA) plus fingerprint matching identifies the relative permutation up to signs in the noiseless case (L2, synthetic here) [ 14 , 15 , 19 , 20 ] . This is a population statement; finite-sample error is not analyzed here. If components are exchangeable, matching fails. With $r$ correspondence anchors, the residual is a signed-permutation subgroup (a semidirect product in general; at $d-r\leq 1$ it is a direct product); correspondence anchors do not remove signs. A value anchor is the known value of one latent coordinate of an observation; once the frame is pinned, that value, if nonzero, fixes the coordinate’s sign. 

### 4.5 The ledger 
Table 2 records which resource fixes which gauge. Component semantics also fixes the continuous frame, up to signed permutations. Value anchors can fix the signs once the frame is pinned; sparse constraints can break both gauges, and nonnegative constraints the continuous one, in special cases. Correspondence anchors fix labels but not the frame. An absolute permutation remains a gauge under free factorization. 

| Resource | Continuous $O(k)$ ? | Discrete $S_{d}$ ? |
|---|---|---|
| Paired samples | relative frames only (at effective rank $k$ ); global $O(k)$ remains | no |
| Homoscedastic known noise | no (whitening-neutral) | no |
| Heteroscedastic calibrated noise | exact under identifiability: yes if (4) has no continuous part | no (absolute $S_{d}$ remains a gauge under free factorization) |
| Correspondence anchors | no (labels only) | yes, up to a signed-permutation subgroup |
| Value anchors (known coordinate values) | no (the frame must already be pinned) | yes, for nonzero anchored coordinates |
| Sparse or nonnegative constraints | only if rotation symmetry is broken | sparse: yes; nonnegative: no |
| Component shape fingerprints | yes, up to signed permutation | relative permutation, up to signs |
| Exchangeable $p_{Z}$ | no | no (absolute $S_{d}$ is a gauge) | 
Table 2: The resource–gauge ledger. No resource fixes both gauges exactly in general under free factorization; heteroscedastic calibration is exact under the identifiability assumption of Proposition 3 and only sufficient otherwise, and value anchors require a pinned frame. Absolute canonical alignment requires at least one continuous-gauge source and one discrete-gauge source. 

## 5 What the numbers say 
This section checks the claims on small CPU experiments. None of these checks is evidence for or against the PRH itself. Table 3 contains two L2 estimated rows. A separate joint-covariance invariance check (L2) is reported in Appendix A . The $2k$ construction is in Section 2.2 , not in the table. A reader who accepts the construction can skip this section on a first reading. 

| Test | Type | Result | Statement |
|---|---|---|---|
| Partial pairing, $m_{e}=0,1,2,3,64$ | L2 estimated | $m_{e}=0$ : $1.14$ (no-information gauge), $m_{e}=1$ : one gauge dimension, $m_{e}=2$ : discrete, $m_{e}=3$ : $0.089$ , $m_{e}=64$ : $0.012$ | effective-rank threshold |
| ICA and component fingerprints, $m_{e}=0$ | L2 estimated | relative-permutation accuracy $1.00$ ( $n=2\times 10^{3}$ – $5\times 10^{4}$ ); same-shape control $0.31$ mean ( $0.08$ – $0.50$ ), component-level chance $1/3$ | discrete gauge needs semantics | 
Table 3: Synthetic checks. The 2k construction is in Section 2.2 ; the table reports the two estimated rows. The pairing and fingerprint rows locate the two gauges: effective rank fixes the relative part of the continuous gauge (a global $O(k)$ remains), and shape fingerprints fix the relative discrete one up to signs. 

## 6 What changes for PRH and JEPA 
The reading of the paper changes in three places; a note on sources follows. 

What can be claimed. The controlled ordering, good views better than bad views or next-token, remains evidence that positive-pair quality affects alignment. It is not a test of the theorem: the experiments leave the injective-rendering premise, and the paper states that no experiment meets the theorem’s hypotheses exactly, “since our runs use LeJEPA and the image side mostly uses crops as positives,” while its Known limitations section adds that real modalities are lossy. In the same-state limit of the theorem’s hypothesis class, the kernel is the identity and the conclusion is vacuous. The paper’s Theorem 3 remains a valid diagnostic for alignment error, not a good-view certificate. 

Two boundaries. The theorem is conditional: we do not claim its implication is false, only that for $1\leq k 1 ). If the general $\pi$ reading of Appendix A.4 of [ 2 ] is intended, the theorem remains conditional and the experiments still fall outside its premises. The soft Gaussian extension is a different failure mode, analyzed by Xu [ 4 ] , and is not covered here. 

What would change the picture. A non-vacuous identifiability statement for same-state data would need additional structure, not a spectral gap. It could use paired samples of effective rank $k$ , anchors, calibrated heteroscedastic noise, component fingerprints, or temporal and three-view structure. Even value anchors require a pinned frame; component semantics pins each frame up to signed permutations and the relative permutation up to signs, while the other resources fix at most one gauge. None is supplied by the JEPA objective itself. If future work measures a pair kernel that is not the identity on real views, the vacuous-domain objection would not apply to that setting. 

What remains open. The theory here is stated for linear or whitened encoders and for Gaussian or known-noise models. Nonlinear JEPA encoders and real modalities are not covered. The permutation results assume non-Gaussian independent components with distinguishable shapes, which is hard to verify on real embeddings. Two published comparisons remain data-limited rather than erroneous: the unlabeled-data exponent fit in Fig. 11 of [ 2 ] , because recall-at-1 is bounded and the fit cannot distinguish among exponents consistent with the reported slope, and the single-checkpoint $42\times$ comparison in Fig. 1 of [ 2 ] , which confounds repeated data and sample definitions. We mark them as data-limited and do not use them as quantitative support. 

Sources. The identifiability tools used here are classical: factor-analysis indeterminacy [ 11 , 12 ] , independent component analysis and label switching [ 14 , 15 , 21 ] , mixture identifiability [ 13 ] , permutation synchronization and graph matching [ 25 , 24 ] , rotation synchronization [ 26 , 27 , 28 ] , Procrustes [ 23 ] , and tensor identifiability [ 22 ] . 

A JEPA-based proof of the PRH can be correct in its algebra and still fail to reach its evidence. Its experiments leave the injective-rendering premise; within that premise, same-state positives make the world kernel the identity, and the minimizer set is a Stiefel manifold, not a rotation orbit. The failure is orbit-level: when $d_{z}-1\geq 2k$ , two global minimizers can have best-rotation squared residual $2k$ . One lower bound survives, but it bounds alignment error without certifying good-view alignment. What would make alignment identifiable is additional information: pairs of effective rank $k$ for the continuous gauge, and component semantics or anchors for the permutation gauge. The identifiable formulation of PRH is orbit alignment with an explicit gauge source. An absolute canonical representation is not supplied by the JEPA objective alone. 

## Appendix A Proofs 
This appendix verifies the statements in the main text. The notation is that of Sections 2 and 4 ; all operators on $L^{2}(P_{X})$ act on the centered subspace. Lemma 1 and Proposition 1 are proved in the main text; the proofs below cover the remaining claims. 

### A.1 Top- $k$ spectral theorem (Theorem 1 ) 
Let $P_{X}$ be the marginal law of $X$ and let $f=(f_{1},\dots,f_{k})$ be centered and whitened, so $\mathbb{E}f=0$ and $\mathbb{E}ff^{\top}=I_{k}$ . Write $T_{s}=AA^{*}$ , with $A\varphi(x)=\mathbb{E}[\varphi(Z)\mid X=x]$ and $A^{*}f(z)=\mathbb{E}[f(X)\mid Z=z]$ . For $(X,X^{\prime})\sim P_{s}$ , conditional independence given $Z$ gives 

$\mathbb{E}\bigl[f(X)^{\top}f(X^{\prime})\bigr]=\sum_{j=1}^{k}\mathbb{E}\bigl[\mathbb{E}[f_{j}(X)\mid Z]\,\mathbb{E}[f_{j}(X^{\prime})\mid Z]\bigr]=\sum_{j=1}^{k}\langle A^{*}f_{j},A^{*}f_{j}\rangle_{L^{2}(p_{Z})}=\sum_{j=1}^{k}\langle f_{j},T_{s}f_{j}\rangle_{L^{2}(P_{X})}.$ 
For $(X,X^{\prime})\sim P_{X}\otimes P_{X}$ the same cross term is $\|\mathbb{E}f\|^{2}=0$ , so $\mathbb{E}\|f(X)-f(X^{\prime})\|^{2}=2k$ . Since $P_{+}^{\varepsilon}=\varepsilon P_{s}+(1-\varepsilon)P_{X}\otimes P_{X}$ , 

$L_{\varepsilon}(f)=2k-2\varepsilon\sum_{j=1}^{k}\langle f_{j},T_{s}f_{j}\rangle.$ (5) 
The operator $T_{s}$ is self-adjoint and positive semidefinite; let $\lambda_{1}\geq\lambda_{2}\geq\cdots$ be its eigenvalues on the centered subspace, with orthonormal eigenfunctions $u_{i}$ . For orthonormal $f_{1},\dots,f_{k}$ , let $P_{f}$ be the orthogonal projection onto their span. Then 

$\sum_{j=1}^{k}\langle f_{j},T_{s}f_{j}\rangle=\operatorname{tr}(P_{f}T_{s}).$ 
Ky Fan’s maximum principle states that for every orthogonal projection $P$ of rank $k$ , 

$\operatorname{tr}(PT_{s})\leq\sum_{i=1}^{k}\lambda_{i},$ 
with equality if and only if the range of $P$ is a $k$ -dimensional subspace of the top eigenspace of $T_{s}$ that contains every eigenvector whose eigenvalue exceeds $\lambda_{k}$ . Therefore, for $\varepsilon>0$ , every minimizer of ( 5 ) has this property. If $\lambda_{k}>\lambda_{k+1}$ , the top- $k$ eigenspace is the unique such subspace; the span is unique, and the encoder is unique up to right multiplication by $O(k)$ . For $\varepsilon>0$ , if $\operatorname{rank}(T_{s}) , the top- $k$ sum is the sum of all positive eigenvalues; every minimizer contains the positive eigenspace and an arbitrary $(k-\operatorname{rank}T_{s})$ -dimensional subspace of $\ker T_{s}$ , and every such subspace occurs as a minimizer; no direction in the kernel is identified. At $\varepsilon=0$ , ( 5 ) is identically $2k$ and no direction is identifiable. 

### A.2 Pairing (Theorem 2 ) 
Write the rows of $\mathbf{X}$ as $x_{i}^{\top}$ and those of $\mathbf{Y}$ as $y_{i}^{\top}$ ; the relation $y_{i}=Qx_{i}$ is $\mathbf{Y}=\mathbf{X}Q^{\top}$ . 

Exact case. If $r=\operatorname{rank}(\mathbf{X})=k$ , the rows of $\mathbf{X}$ span $\mathbb{R}^{k}$ . A candidate rotation $R$ satisfies $\mathbf{X}R^{\top}=\mathbf{Y}$ ; the exact solution therefore obeys $\mathbf{X}(R-Q)^{\top}=0$ . Since the rows of $\mathbf{X}$ span $\mathbb{R}^{k}$ , $R=Q$ . Thus the synchronized map is unique, and it is the orthogonal Procrustes solution. 

If $r , choose an orthonormal basis of $\mathbb{R}^{k}$ whose first $r$ vectors span the row space of $\mathbf{X}$ . In this basis, $\mathbf{X}R^{\top}=\mathbf{X}Q^{\top}$ holds if and only if $R=Q(I_{r}\oplus S)$ with $S\in O(k-r)$ . Hence the solution set is $Q\,(I_{r}\oplus O(k-r))$ , of dimension $(k-r)(k-r-1)/2$ . At $r=k-1$ , $O(1)=\{\pm 1\}$ ; the nontrivial element is a reflection on the one-dimensional complement. 

Noise. Assume $\mathbf{Y}=\mathbf{X}Q^{\top}+\mathbf{E}$ , where the rows of $\mathbf{E}$ are independent, zero mean, with covariance $\sigma^{2}I_{k}$ , independent of $\mathbf{X}$ , with iid sub-Gaussian rows satisfying $\mathbb{E}[x_{i}x_{i}^{\top}]=I_{k}$ and $m_{e}\geq c_{0}k$ for a sufficiently large fixed constant $c_{0}>1$ . The unconstrained least-squares matrix satisfies 

$\hat{Q}^{\top}-Q^{\top}=(\mathbf{X}^{\top}\mathbf{X})^{-1}\mathbf{X}^{\top}\mathbf{E}.$ 
Matrix concentration [ 29 ] gives $\|\mathbf{X}^{\top}\mathbf{X}/m_{e}-I_{k}\|=O_{P}(\sqrt{k/m_{e}})$ and $\|\mathbf{X}^{\top}\mathbf{E}\|_{\rm op}=O_{P}(\sigma\sqrt{km_{e}})$ ; hence 

$\|\hat{Q}-Q\|_{\rm op}=O_{P}\!\left(\sigma\sqrt{k/m_{e}}\right).$ 
Let $\hat{R}$ be the orthogonal Procrustes estimate; equivalently, $\hat{R}^{\top}$ is the orthogonal polar factor of $\mathbf{X}^{\top}\mathbf{Y}$ . The unperturbed matrix $\mathbf{X}^{\top}\mathbf{X}Q^{\top}$ has polar factor $Q^{\top}$ . The standard polar-factor perturbation bound gives 

$\|\hat{R}^{\top}-Q^{\top}\|_{\rm op}\lesssim\frac{\|\mathbf{X}^{\top}\mathbf{E}\|_{\rm op}}{\sigma_{\min}(\mathbf{X}^{\top}\mathbf{X})}=O_{P}(\sigma\sqrt{k/m_{e}}),$ 
because $\sigma_{\min}(\mathbf{X}^{\top}\mathbf{X})=\Omega(m_{e})$ when $m_{e}\geq c_{0}k$ and $c_{0}$ is sufficiently large; hence $\|\hat{R}-Q\|_{\rm op}=O_{P}(\sigma\sqrt{k/m_{e}})$ . Setting this bound equal to $\tau$ gives the sufficient sample cost $m_{e}\gtrsim k\sigma^{2}/\tau^{2}$ ; no lower bound is needed here. 

Pairing graph. Fix a spanning tree of one connected component. Choose a frame at one vertex; each edge determines the relative frame by the exact-case argument; composing along the tree determines a frame at every vertex. Only one common $O(k)$ remains per component. With $c$ components the residual group is $O(k)^{c}$ , so paired data fix relative frames but never a global one. 

### A.3 The surviving bound and its limits (Proposition 2 ) 
For centered, whitened $f_{1},f_{2}$ , and any $Q\in O(k)$ , 

$\mathbb{E}\|f_{1}-Qf_{2}\|^{2}=2k-2\operatorname{tr}(Q\Sigma^{\top}),\hskip 18.49988pt\Sigma=\mathbb{E}[f_{1}f_{2}^{\top}].$ 
Given $Z$ , the two views are independent, so $\Sigma=\mathbb{E}[u(Z)w(Z)^{\top}]$ with $u=\mathbb{E}[f_{1}(X_{1})\mid Z]$ and $w=\mathbb{E}[f_{2}(X_{2})\mid Z]$ . Let $C_{1},C_{2}$ be the covariances of $u,w$ , and set $\rho_{m}=\operatorname{tr}(C_{m}^{1/2})/k$ . Since $f_{m}$ is whitened, $C_{m}\preceq I_{k}$ . Factor $u=C_{1}^{1/2}\tilde{u}$ and $w=C_{2}^{1/2}\tilde{w}$ on the ranges of $C_{m}$ (the orthogonal complements are annihilated by $C_{m}$ ), so $\Sigma=C_{1}^{1/2}RC_{2}^{1/2}$ with $\|R\|_{\rm op}\leq 1$ by Cauchy–Schwarz. Schatten Hölder gives 

$\|\Sigma\|_{*}\leq\|C_{1}^{1/2}\|_{*}\|R\|_{\rm op}\|C_{2}^{1/2}\|_{\rm op}\leq\operatorname{tr}(C_{1}^{1/2})=k\rho_{1},$ 
and exchanging the roles gives $\|\Sigma\|_{*}\leq k\rho_{2}$ . Von Neumann’s trace inequality gives $\min_{Q}\mathbb{E}\|f_{1}-Qf_{2}\|^{2}=2k-2\|\Sigma\|_{*}\geq 2k(1-\min\{\rho_{1},\rho_{2}\})$ . This is the bound ( 2 ). 

At $\rho_{1}=\rho_{2}=1$ the bound ( 2 ) is zero. The construction of Proposition 1 supplies state functions $f,g$ with $\rho(f)=\rho(g)=1$ and $\mathbb{E}\|f-Qg\|^{2}=2k$ for every $Q$ ; hence the bound cannot certify good-view alignment. 

### A.4 Noise symmetries (Proposition 3 ) 
Proof of Proposition 3 . If $Q\in\operatorname{Stab}(p_{Z})\cap\operatorname{Stab}(\eta)\cap G_{\theta}$ , then $A_{m}Q(Q^{\top}Z)+N_{m}=A_{m}Z+N_{m}$ and the conditional law of $N_{m}$ given $Q^{\top}Z$ agrees with the conditional law given $Z$ ; hence the joint law of the $X_{m}$ is unchanged. Conversely, let $Q\in O(k)$ be admissible ( $A_{m}Q\in\mathcal{C}_{m}$ for all $m$ ) and leave the joint law of the observations unchanged. Apply the identifiability hypothesis to the parameter pairs $(A_{m}Q,\eta_{m})$ and $(A_{m},\eta_{m})$ : there is a common orthogonal $R\in\operatorname{Stab}(p_{Z})$ with $A_{m}Q=A_{m}R$ and $\eta_{m}(\cdot\mid z)=\eta_{m}(\cdot\mid Rz)$ for all $m$ and $p_{Z}$ -a.e. $z$ . Full column rank gives $Q=R$ , so $Q$ stabilizes $p_{Z}$ and $\eta$ ; $Q\in G_{\theta}$ by admissibility. Thus the residual set is exactly ( 4 ). Without full rank or identifiability, the intersection is only a sufficient family. 

For homoscedastic known noise, $\Sigma_{m}$ is constant and invertible. Block-whitening each view is an invertible reparameterization; it left-multiplies the mixing matrices by an invertible matrix and whitens the noise, but leaves the set of admissible $Q$ unchanged. Constant isotropic noise therefore leaves $O(k)$ , and known constant covariance is neutral. 

For the example $\Sigma(z)=\operatorname{diag}(e^{z_{1}},e^{2z_{2}},e^{3z_{3}})$ and a non-degenerate $p_{Z}$ , the identity $\Sigma(Q^{\top}z)=\Sigma(z)$ for $p_{Z}$ -a.e. $z$ forces $(Q^{\top}z)_{1}=z_{1}$ , $(Q^{\top}z)_{2}=z_{2}$ , and $(Q^{\top}z)_{3}=z_{3}$ by comparing the three positive diagonal entries (the exponents have distinct weights), so $Q^{\top}z=z$ for $p_{Z}$ -a.e. $z$ ; when $Q\neq I$ the set $\{z:Q^{\top}z=z\}$ is a proper linear subspace, which cannot carry a non-degenerate $p_{Z}$ , so $Q=I$ and $H_{\Sigma}=\{I\}$ ; under the identifiability hypothesis the residual set is therefore trivial. 

The joint-covariance invariance check for view-heterogeneous but state-independent known covariance (L2) gives maximum deviation $1.1\times 10^{-15}$ on the synthetic worlds; it confirms that known constant covariance is neutral. The check is included in verify_L4.py (first row of results/l4_exp1.csv ); the $z$ -dependent case is handled by the example above. 

### A.5 Permutation gauge (Proposition 4 ) 
The first claim is immediate: $B_{m}=A_{m}P_{m}=(A_{m}P_{0})(P_{0}^{-1}P_{m})$ for every $P_{0}\in S_{d}$ , so the observation is unchanged. For the second claim, if $B_{m}=A_{m}P_{m}=A^{\prime}_{m}P^{\prime}_{m}$ , put $P_{0}=P_{m}(P^{\prime}_{m})^{-1}$ ; then $A^{\prime}_{m}=A_{m}P_{0}$ and $P^{\prime}_{m}=P_{0}^{-1}P_{m}$ . There are $d!$ choices of $P_{0}$ , and different choices give different pairs $(A^{\prime}_{m},P^{\prime}_{m})$ when $A_{m}$ is full column rank. 

When each $A_{m}$ is square and invertible, with the frame fixed, paired data determine the composite $M_{ml}=A_{l}P_{l}P_{m}^{-1}A_{m}^{-1}$ ; its decomposition retains the $S_{d}$ ambiguity above, and $m_{e}\to\infty$ does not remove it because every pair of decompositions is related by a global $P_{0}$ . If $p_{Z}$ is exchangeable, absolute labels remain an exact gauge asymptotically. 

With $r$ correspondence anchors, the anchored coordinates are fixed up to signs; the remaining $d-r$ coordinates may be permuted and every coordinate may be sign-flipped, so the residual is a signed-permutation subgroup (a semidirect product in general; at $d-r\leq 1$ it is a direct product). Value anchors give known coordinate values and remove the signs. For component semantics, in the noiseless case population ICA identifies independent non-Gaussian components up to permutation and sign [ 14 , 15 ] ; matching scalar shape fingerprints then identifies the relative permutation up to signs. This is a population statement; finite-sample error is not analyzed here. 

## Appendix B Reproducibility 
All numbers come from fixed-seed NumPy scripts, run on CPU. The scripts are verify_review.py (review checks), verify_K4.py (partial pairing), verify_L4.py (noise and anchors), verify_M4.py (permutation and fingerprints), and verify_N1.py (noise stabilizer and orbit checks). Outputs are in the accompanying results/ directory (the development repository keeps them under theory/results/ ). Each script fixes its own world size and embedding dimension; see the CSV headers. The protocol uses hard whitening. The scripts report different quantities, named in the CSV headers: verify_review.py and verify_N1.py report Procrustes residuals $\min_{Q\in O(k)}\mathbb{E}\|f-Qg\|^{2}$ (bounded by $2k$ ) and auxiliary spectra, verify_K4.py reports the normalized frame error $\|\hat{R}-R_{\rm true}\|_{F}/\sqrt{2d}$ with classification and ambiguity statistics for partial pairing, verify_L4.py reports joint-covariance invariance deviations and residual gauge dimensions for known-noise and constrained models, and verify_M4.py reports permutation-recovery accuracy, composite-frame error, and sign/permutation ambiguity counts. Seed ranges: K4 exp1 uses $0$ – $7$ , K4 exp2 and exp4 use $0$ – $4$ ; L4 exp1 and exp2a use $0$ – $5$ , exp2c uses $0$ – $2$ ; M4 exp1 uses $0$ – $4$ , exp2 uses $0$ – $3$ (a --quick path uses fewer); verify_review.py and verify_N1.py use default_rng(0) . verify_N1.py prints its checks and writes no CSV. The numbers quoted from verify_review.py and verify_N1.py are their printed values; the remaining quoted numbers are the corresponding CSV rows. 

#### Code and data. 
The five scripts, the CSV outputs, and a README with the exact commands and seeds are included as ancillary files with this submission. The three cited files map as follows: k4_exp1.csv ( exp,d,m,gauge_dim,err,err_se,ambiguity,rand_base,note ); l4_exp1.csv ( exp,test,value,se,note ; this run uses $d=3$ , $k=3$ ); and m4_exp2.csv ( exp,mode,n,d,acc,acc_se,ambiguity,note ).