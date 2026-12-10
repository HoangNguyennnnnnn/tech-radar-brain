---
type: rss-capture
created: 2026-12-10
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.14300
published: "Thu, 10 Dec 2026 00:00:00 -0500"
---

# STRATA: Certified Per-Subpopulation Privacy Bounds for Long-Tail Vision under Differential Privacy

> Nguồn: https://arxiv.org/abs/2612.14300 · 📅 Thu, 10 Dec 2026 00:00:00 -0500

arXiv:2612.14300v1 Announce Type: new 
Abstract: Vision models trained on sensitive, long-tailed data are protected by differential privacy, which reports a single privacy level for the whole dataset. Whether that protection reaches the rare classes as tightly as the common ones is not checked, although those classes are often the ones that matter most. We introduce STRATA, a stratified one-run audit that certifies a privacy lower bound for each subpopulation, and a detection-power theory that states when that certificate is informative. The fewer examples a group has, the less power the audit has, so a weak result on the rare tail can reflect the audit's limited power rather than the tail's safety. The certificate is a per-decile privacy bound, valid across all deciles at once under arbitrary dependence. STRATA pairs it with a cheap, reference-free proxy that shows the direction of leakage. The tail memorises more than the head, a 2.4x gap on CIFAR-100-LT that holds across four DP optimizers and exceeds the certified privacy disparity. The certified bound shows how much, wherever the audit has the power to measure it. On the small tail it starts low and rises toward the proxy's ordering as more shadow models are added, on CIFAR-100-LT and Tiny-ImageNet-LT, with ImageNet-100-LT as a larger-scale feasibility check. STRATA thereby finds, at a given shadow budget, the privacy level below which the audit can no longer certify the rarest classes, the ones that most need protection.
