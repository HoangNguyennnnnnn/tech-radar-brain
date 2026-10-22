---
type: rss-capture
created: 2026-10-22
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2610.27066
published: "Wed, 21 Oct 2026 00:00:00 -0400"
---

# BUMP: Body-driven Unified Multi-object Physics for HOI Synthesis

> Nguồn: https://arxiv.org/abs/2610.27066 · 📅 Wed, 21 Oct 2026 00:00:00 -0400

arXiv:2610.27066v1 Announce Type: new 
Abstract: Generating human-object interactions (HOIs) with multiple objects is challenging because the resulting motions arise from different underlying causes. Human motion reflects semantic intent, intentionally manipulated objects must remain coordinated with the human, while surrounding objects move primarily as physical consequences of contact and collision. We present BUMP, a text-driven framework for multi-object HOI generation based on a simple principle: learn intentional motion and simulate physical consequences. Our method first generates full-body human motion from text and scene context, then predicts trajectories for a small number of intentionally manipulated driver objects conditioned on the human motion. We then obtain responder object motions through physics simulation, allowing the framework to handle varying numbers and configurations of surrounding objects without expanding the learned trajectory output space. To address the scarcity of paired full-body multi-object HOI data, we combine heterogeneous supervision from human-only motion, full-body HOI, and hand-centric manipulation data augmented with plausible body motion. We further introduce outcome-conditioned interaction editing, which infers a local modification of the causal driver object trajectory from a desired responder object behavior without requiring an explicit target driver object trajectory. Experiments demonstrate strong performance on both single-object and multi-object HOI benchmarks. Qualitative results showcase diverse scenarios involving inter-object relationships and edits, highlighting the advantage of our unified model formulation.
