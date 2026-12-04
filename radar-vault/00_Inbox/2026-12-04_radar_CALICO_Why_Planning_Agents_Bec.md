---
type: rss-capture
created: 2026-12-04
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.03945
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# CALICO: Why Planning Agents Become Overconfident When Composing Heterogeneous World Models

> Nguồn: https://arxiv.org/abs/2612.03945 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2612.03945v1 Announce Type: new 
Abstract: The real world involves many mechanisms that are difficult for a single world model to capture comprehensively. Consequently, planning agents increasingly compose separately trained heterogeneous world models, each specialising in a different mechanism. However, composing these models through point predictions makes the planner overconfident. Point predictions ignore the residual errors that remain even between accurate models, so search selects exactly the plans whose failure risk is most underestimated. We propose pairwise-calibrated distributional composition (CALICO), which composes error distributions instead of point predictions. It calibrates the error of each connection from pairwise data alone. By propagating these errors through the frozen experts, it predicts each plan's expected return and failure probability. Thus, its risk estimates include these residual errors, so search no longer favours underestimated plans and regret grows only logarithmically in the number of candidates. Experiments on simulated composites and real production-line and wind-farm data show that it largely removes overconfidence and lowers regret on every data set. Code is available at https://github.com/Nihe404/CALICO.
