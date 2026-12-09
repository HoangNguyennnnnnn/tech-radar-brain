---
type: rss-capture
created: 2026-12-09
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.12086
published: "Wed, 09 Dec 2026 00:00:00 -0500"
---

# HSGC-Explore: Incremental Hierarchical Scene Graph Completion for Embodied Exploration

> Nguồn: https://arxiv.org/abs/2612.12086 · 📅 Wed, 09 Dec 2026 00:00:00 -0500

arXiv:2612.12086v1 Announce Type: new 
Abstract: To explore unseen homes effectively, a service robot must reason beyond its current field of view (FoV). Hierarchical scene graphs (HSGs) compactly represent mapped spaces, yet relying only on already observed structure offers no guidance toward undiscovered rooms. Existing methods struggle in closed-loop exploration: dense semantic completion incurs heavy compute, while graph completion via diffusion or LLM queries introduces high latency, making both unsuitable for incremental online embodied exploration. We present \mbox{HSGC} and \mbox{HSGC-Explore}, an incremental hierarchical scene graph completion model and belief-guided exploration planner. At each step, \mbox{HSGC} updates room and furniture beliefs from single-view FoV graphs capturing visible structure, furniture, small objects and relations. Using the number of rooms as a coarse prior helps the model bound how many rooms remain and anticipate plausible furniture, without requiring floor plans or room layouts. By dropping cross-view graph association our approach avoids error-prone matching across frames, while within-view room groupings preserve local context. Our recurrent memory infers room context first and then predicts plausible room furniture. In evaluation, \mbox{HSGC} runs in 8.36\,ms per step, improves unseen furniture and room discovery over graph-merging baselines without cross-view tracking, and \mbox{HSGC-Explore} raises furniture-coverage AUC over observed-only exploration across 100 unseen apartments.
