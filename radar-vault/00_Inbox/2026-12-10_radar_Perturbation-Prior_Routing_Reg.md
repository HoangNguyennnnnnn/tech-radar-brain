---
type: rss-capture
created: 2026-12-10
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.14334
published: "Thu, 10 Dec 2026 00:00:00 -0500"
---

# Perturbation-Prior Routing Regularization for Sparse Visual Expert Adapters

> Nguồn: https://arxiv.org/abs/2612.14334 · 📅 Thu, 10 Dec 2026 00:00:00 -0500

arXiv:2612.14334v1 Announce Type: new 
Abstract: Sparse visual expert adapters can assign label-preserving views to different experts, yet prediction consistency alone does not specify how much clean-view computation should be retained. We introduce Ordered Conditional Expert Set Evolution (Ordered CESE), a layerwise routing regularizer conditioned on perturbation category. At each adapted block, the clean view supplies reference expert identities that are detached in the routing losses. The objective anchors appearance views to the highest-ranked clean expert, imposes a lower bound on clean-set probability mass for degradation and an upper bound for occlusion, and softly orders reference mass across these categories. The constraints act on full router probabilities before hard top-$k$ selection and are combined with balancing computed separately within each layer. They apply only during training; inference uses one image with the same architecture and active expert budget. In the primary five-seed CIFAR-100 comparison with ViT-B/16, Ordered CESE improves clean accuracy by 0.50 percentage points and mean accuracy over 95 CIFAR-100-C conditions by 0.96 points over matched multiview training. Routing analysis records changes in both reference mass and selected expert identities. Gains depend on expert budget and protocol; follow-up tests establish neither a uniquely preferred fixed order nor stable Tiny-ImageNet or held-out gains.
