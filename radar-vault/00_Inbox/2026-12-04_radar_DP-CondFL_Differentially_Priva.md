---
type: rss-capture
created: 2026-12-04
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.03728
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# DP-CondFL: Differentially Private Client-Conditional Federated Learning for Heterogeneous Data

> Nguồn: https://arxiv.org/abs/2612.03728 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2612.03728v1 Announce Type: new 
Abstract: In federated learning the data of the clients often follow different distributions, and a single model can fit them poorly. The usual remedy is one model per cluster of similar clients, or one per client. Each such model is trained on only part of the data, and forming the clusters requires information about individual clients; both are costly under differential privacy, and the second conflicts with secure aggregation. Client-conditional federated learning (CondFL) instead trains one model for all clients and gives it statistics of each client's own data as an additional input. We present DP-CondFL, which makes this approach differentially private at the level of the record. Each client computes a fingerprint of its data distribution from first and second moments and releases it once under a Gaussian mechanism (privacy budget $\epsilon_s$), the model is trained with DP-SGD (budget $\epsilon_g$), and the two guarantees are composed. The fingerprint needs a budget of its own although it never leaves the client. In a simulated federation on image data, at $\epsilon_g \le 10$ and $\epsilon_s = 10$, which compose to a total budget of about 16, DP-CondFL is 0.15 to 0.39 more accurate than a single model without conditioning on five testbeds. As a reference for clustered methods we use an oracle that trains one model per cluster and is assumed to recover the clusters without error from the same released fingerprints. At this budget DP-CondFL is within about 0.01 of the oracle on four testbeds with 2 to 20 clusters, and 0.09 more accurate on a testbed with 32 clusters. Accuracy is measured with fingerprints computed from held-out data, because a conditioned model can use a fingerprint merely to identify its clients: with random keys in place of fingerprints, a model can recover most of the oracle's accuracy on the keys seen in training and little or none of it on new ones.
