---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.31437
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# Does Where Matter? Understanding Positional Debias in Vision Foundation Models

> Nguồn: https://arxiv.org/abs/2612.31437 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.31437v1 Announce Type: new 
Abstract: Vision foundation models (VFMs) encode spatial information that supports geometric reasoning but may also induce undesirable positional shortcuts in semantic matching. Although several positional debiasing methods have been proposed, their effectiveness across architectures and downstream tasks remains insufficiently understood. We formalize positional decodability and systematically evaluate four representative debiasing methods (BFD, INSID3, RASA, and ALiBi-DINO) across five VFMs spanning four pretraining paradigms and three positional encoding schemes. We assess semantic segmentation and keypoint correspondence, and introduce PROPOSE, a controlled synthetic benchmark for jointly measuring positional decodability and geometric preservation. Our results reveal substantial model- and task-dependent trade-offs. At its best observed configuration, INSID3 improves DINOv3 by +3.4 mIoU and +5.7 PCK@0.10, while stronger positional removal can substantially degrade depth and orientation estimation. Linear and nonlinear probes further reveal distinct levels of residual positional information. Overall, our findings suggest that effective debiasing should suppress detrimental positional shortcuts without indiscriminately discarding spatial information.
