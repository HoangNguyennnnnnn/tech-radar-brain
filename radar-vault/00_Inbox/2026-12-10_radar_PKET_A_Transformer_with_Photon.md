---
type: rss-capture
created: 2026-12-10
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.13788
published: "Thu, 10 Dec 2026 00:00:00 -0500"
---

# PKET: A Transformer with Photonic Kernel Self-Attention for Rotating Machinery Fault Diagnosis

> Nguồn: https://arxiv.org/abs/2612.13788 · 📅 Thu, 10 Dec 2026 00:00:00 -0500

arXiv:2612.13788v1 Announce Type: new 
Abstract: Rotating-machinery fault diagnosis is challenged by interference and noise that mask weak fault signatures, speed-dependent changes that increase intra-class variability, and differing operating conditions between training and test data that can induce distribution shifts. To address this problem, a Photonic Kernel Self-Attention Mechanism (PKSAM) is proposed and incorporated into a Transformer encoder to construct a Photonic Kernel Enhanced Transformer (PKET). PKSAM uses a shared query/key projection and a trainable photonic feature map. The photonic kernel self-attention score is the photonic query-key inner product, with the return-event probability defining each scalar kernel value; the pairwise values form a kernel Gram matrix that is positive semidefinite under exact kernel probabilities. PKSAM row-normalizes the kernel Gram matrix to produce nonnegative attention weights and applies them to value vectors for aggregation. Five experiments on CWRU, JNU, MFPT, SEU, and UConn comprise a parameter-matched comparison, a held-out operating-condition evaluation, a noise-robustness evaluation under additive signal noise and photonic phase perturbation, different proportions of labeled training groups, and component ablations. In the parameter-matched comparison, PKET achieves the highest average macro-F1 of $0.9284\pm0.0689$, whereas the quantum self-attention baseline obtains a higher average macro-F1 in the held-out operating-condition evaluation, $0.6433\pm0.2728$ versus $0.6191\pm0.3198$ for PKET. PKET also achieves the highest macro-F1 at signal-to-noise ratios of 20 dB and 10 dB and across proportions of labeled training groups from 10\% to 100\%. These results demonstrate that PKSAM provides a new research and practical approach for fault diagnosis of rotating machinery.
