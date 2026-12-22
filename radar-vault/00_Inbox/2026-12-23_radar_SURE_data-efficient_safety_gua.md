---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.31640
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# SURE: data-efficient safety guardrailing via internal representations and uncertainty-weighted pseudo-labels

> Nguồn: https://arxiv.org/abs/2612.31640 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.31640v1 Announce Type: new 
Abstract: Large language models (LLMs) can produce harmful content when prompted with unsafe inputs, yet inference-time safety interventions often degrade general-purpose performance through over-refusal. We propose SURE (Semi-supervised Uncertainty-weighted Representation-based External detection), a framework that trains a lightweight classifier on the LLM's hidden state representations to detect harmful inputs entirely outside the inference pipeline, preserving the model's original capabilities. To overcome annotation scarcity, SURE queries the target LLM to assess unlabeled inputs and weights each pseudo-label by the classifier's confidence, the LLM's uncertainty, measured as the perplexity of its single-token safety self-assessment, and their agreement. Experiments across three open-source LLMs (8B-70B parameters) show that SURE achieves average harmonic mean scores of 88-90% with only 80 labeled samples, surpassing both inference-time and representation-based baselines. Performance plateaus at 40 labeled examples, and cross-category generalization confirms over 90% accuracy on held-out categories, indicating that the learned representations capture general safety features. Code is available at https://github.com/Dby52-04/SURE.
