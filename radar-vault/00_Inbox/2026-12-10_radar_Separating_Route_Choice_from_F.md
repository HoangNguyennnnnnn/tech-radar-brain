---
type: rss-capture
created: 2026-12-10
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.14134
published: "Thu, 10 Dec 2026 00:00:00 -0500"
---

# Separating Route Choice from Feasibility in Graph-Constrained Path Prediction

> Nguồn: https://arxiv.org/abs/2612.14134 · 📅 Thu, 10 Dec 2026 00:00:00 -0500

arXiv:2612.14134v1 Announce Type: new 
Abstract: Graph-constrained path predictors often mask infeasible next nodes during training and decoding. This guarantees feasible predictions, but removes excluded nodes from softmax normalization and therefore leaves their logits without direct task supervision. We study how this design choice separates estimation of route choice conditional on a feasible set from learning the feasible set itself. Across three road networks and three architectures, masked and full-vocabulary objectives attain high accuracy when decoding is constrained. Without the mask, however, masked-trained models assign their highest scores predominantly to infeasible nodes, whereas full-vocabulary models preserve substantially greater feasibility and predictive accuracy. Graph-agnostic reference models and objective-level controls, including gradient diagnostics, structural pretraining, tied decoders, and soft masks, attribute this contrast to which logits enter the learning objective rather than to access to graph topology. Autoregressive rollouts expose the corresponding dependence on a decoding-time constraint. These results concern identification in the output scores, not all information encoded in hidden representations. Feasibility must therefore remain in the objective when deployment requires meaningful scores beyond a complete and current feasible set; constrained decoding can still enforce hard validity.
