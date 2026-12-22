---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.31614
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# A Problem-Level View of Perturbation Robustness Prediction in Reasoning Models

> Nguồn: https://arxiv.org/abs/2612.31614 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.31614v1 Announce Type: new 
Abstract: Reasoning models now solve olympiad mathematics, yet their answers can change when a problem is reworded or padded with irrelevant text. The AIMO Interpretability Challenge asks whether such fragility can be predicted for a given model and problem from a single pass over the problem. Top-leading solutions, including the organisers' baseline, read the hidden states of a model on the problem and train a probe, presuming that the probe captures how the evaluated model processes the problem. As our experiments reveal, a probe can solve the task without reading the model. Different models break on the same problems, so the label is largely a property of the problem, and most of what the probe learns comes from the problem itself, chiefly its length and related surface properties. This signal does not carry over to new problems, since the link between length and fragility depends on how each dataset was assembled and even reverses across the organisers' datasets. To solve this problem, we rethink the task: instead of building a more accurate probe, we ask what the label depends on, and present a problem-level audit that takes the problem, rather than the pair of a model and a problem, as the unit of analysis. The audit i) disentangles the label into a problem effect, a model effect and an accuracy floor, ii) tests the probe against surface features of the problem, such as its length and text, and iii) evaluates every predictor on unseen problems from the Codabench validation and three organiser datasets. It shows that the probe adds no reliable predictive value beyond simple problem features and scores at chance level on unseen problems, while the accuracy floor alone rules out a non-robust label for one in five to one in three labelled pairs. The audit also informs how robustness benchmarks should be labelled and white-box predictors validated; code, labels and features are released.
