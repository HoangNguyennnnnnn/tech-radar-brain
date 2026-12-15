---
type: rss-capture
created: 2026-12-15
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.17610
published: "Mon, 14 Dec 2026 00:00:00 -0500"
---

# CoMask: Collaborative Masking in Cluster-based Decentralized Learning

> Nguồn: https://arxiv.org/abs/2612.17610 · 📅 Mon, 14 Dec 2026 00:00:00 -0500

arXiv:2612.17610v1 Announce Type: new 
Abstract: Two fundamental challenges in Federated Learning (FL) are handling non-IID data and reducing communication overhead. To address these, we introduce CoMask (Collaborative Masking), a decentralized FL framework that combines autonomous client clustering with collaborative cluster-level model pruning. Clients self-organize into clusters based on the semantic dissimilarity of local data embeddings and elect a cluster leader via decentralized protocols. Within clusters, CoMask collaboratively constructs a pruning mask to derive a unified, communication-efficient cluster model, significantly reducing the size of transmitted model updates. Extensive experiments on HARBox, FEMNIST, and CIFAR-10 show that CoMask improves the accuracy-communication trade-off across heterogeneous settings. In its default configuration, CoMask reduces communication costs substantially with limited accuracy degradation, and in some settings it also improves global accuracy over standard baselines. The benefits are particularly evident when client data exhibit meaningful semantic clusters, highlighting the potential of cluster-level collaborative masking for resource-constrained decentralized learning.
