---
type: rss-capture
created: 2026-12-09
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2605.24008
published: "Wed, 09 Dec 2026 00:00:00 -0500"
---

# CAFD: Concept-Aware DNN Fault Detection using VLMs

> Nguồn: https://arxiv.org/abs/2605.24008 · 📅 Wed, 09 Dec 2026 00:00:00 -0500

arXiv:2605.24008v2 Announce Type: replace 
Abstract: Fault detection for Deep Neural Networks (DNNs) has received increasing attention in recent years. While more advanced hybrid approaches combine multiple sources of information and outperform earlier techniques, they often incur substantial computational overhead, limiting scalability and practicality in real-world settings. In this paper, we introduce Concept-Aware Fault Detection (CAFD), a learning-based approach that achieves superior fault detection performance by effectively integrating multiple information sources while maintaining practical efficiency. Specifically, CAFD is trained using a carefully selected set of informative features, including model-based signals derived from the DNN's outputs, distance-based features, and a novel concept-based feature named Concept Failure Ratio (CFR). CFR captures the semantic characteristics of inputs by leveraging Vision-Language Models (VLMs) to extract textual concepts from images and quantifying the likelihood that each concept is associated with DNN failures. Our results demonstrate that CFR provides complementary semantic insight and serves as an effective indicator for DNN fault detection. We perform an extensive empirical evaluation of CAFD, comparing it against five state-of-the-art baselines across 10 pairs of subject DNN models and datasets, including both in-distribution (ID) and out-of-distribution (OOD) datasets. Our results on ID datasets, including ImageNet, across a wide range of constrained selection budgets show that CAFD consistently outperforms all baselines in Fault Detection Rate (FDR), particularly under highly constrained budgets. Furthermore, CAFD maintains its superior performance across OOD inputs, confirming its robustness and reliability. Specifically, CAFD achieves average FDR improvements of 10.5% over the second-best baseline in all investigated subjects with ID and OOD inputs and budget sizes.
