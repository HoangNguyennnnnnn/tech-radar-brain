---
type: rss-capture
created: 2026-12-17
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.23374
published: "Wed, 16 Dec 2026 00:00:00 -0500"
---

# Argonaut: Evidence-Aware Multimodal Scenario Mining for Autonomous Driving

> Nguồn: https://arxiv.org/abs/2612.23374 · 📅 Wed, 16 Dec 2026 00:00:00 -0500

arXiv:2612.23374v1 Announce Type: new 
Abstract: Scenario mining retrieves events of interest from large collections of multimodal autonomous vehicle (AV) driving logs. Existing methods struggle to identify and evaluate the evidence required by open-ended natural-language queries with sufficient accuracy and efficiency. To address this limitation, we present Argonaut, an evidence-aware framework for natural-language scenario mining. In Argonaut, a large language model planner identifies the evidence required by each query and selects the appropriate retrieval pathway. For queries defined by structured evidence such as actor motion and map geometry, the symbolic matching pathway translates open-ended descriptions into logical combinations of predefined atomic functions and evaluates them deterministically. For queries requiring visual evidence such as object appearance or scene context, the visual reasoning pathway uses a vision-language model to localize events directly in camera footage and link the observed actors to their 3D tracks. In the CVPR 2026 Argoverse 2 Scenario Mining Challenge, Argonaut ranks first in log-level retrieval (80.75 Log Balanced Accuracy) and actor-level tracking (55.11 HOTA-Track), and second in timestamp-level localization (75.50 Timestamp Balanced Accuracy) and temporal actor tracking (37.04 HOTA-Temporal), substantially outperforming existing code-generation baselines across all four metrics. Ablation studies show that evidence-aware routing improves all four retrieval metrics over relying on either pathway alone, enabling Argonaut to retrieve diverse driving scenarios with high accuracy and low inference cost. These results establish Argonaut as a practical framework for building targeted collections of real-world driving events for AV development and evaluation. Our code will be available at https://michigan-traffic-lab.github.io/Argonaut/.
