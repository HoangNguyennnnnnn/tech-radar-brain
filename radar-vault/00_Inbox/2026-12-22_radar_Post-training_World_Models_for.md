---
type: rss-capture
created: 2026-12-22
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.29520
published: "Mon, 21 Dec 2026 00:00:00 -0500"
---

# Post-training World Models for Control

> Nguồn: https://arxiv.org/abs/2612.29520 · 📅 Mon, 21 Dec 2026 00:00:00 -0500

arXiv:2612.29520v1 Announce Type: new 
Abstract: The premise of Joint Embedding Predictive Architecture World Models (JEPA WMs) is to enable planning by predicting dynamics in latent space. Yet JEPA WMs are never trained for planning itself, so prior works focusing on downstream performance rely on hand-engineered modifications deemed useful for control, such as using expert demonstrations, auxiliary loss terms, or more sophisticated planners. In contrast, we present a recipe to directly train WMs for planning: first, learn environmental dynamics from offline data via a standard JEPA objective; then, post-train for downstream performance using zeroth-order optimization. On new, challenging control tasks, post-training raises the average success rate across four simulated environments from 67\% to 88\% under the reference planning budget, and from 28\% to 55\% under \(30\times\) more restricted planning. In both settings, post-trained WMs outperform many methods that rely on hand-engineered heuristics: a Bitter Lesson for training world models for control.
