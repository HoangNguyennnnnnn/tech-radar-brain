---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.32628
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# Beyond Recursion Depth: Understanding and Learning Update Strength in Token-Routed Recursive Transformers

> Nguồn: https://arxiv.org/abs/2612.32628 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.32628v1 Announce Type: new 
Abstract: Token-routed recursive Transformers vary how often each token traverses shared layers. How much should each additional pass change the token's representation? We study this question in token-choice Mixture-of-Recursions (MoR), where repeated layers apply their full updates. Load balancing can favor deeper routes even when extra passes disrupt features that support accurate next-token predictions. To mitigate representation shift and ease potential competition between the two objectives, we propose two ReZero-style residual gates that decouple update magnitude from recursion depth. Both preserve the first pass and initialize later passes to the identity. Layer-and-recursion-specific ReZero learns one scalar per layer and additional pass. Recursion-specific ReZero shares one scalar across layers on each additional pass. After 1.07 billion tokens, both achieve lower FineWeb negative log-likelihood (NLL) than Token-choice MoR, uniform scaling and normalized power-law scaling at maximum depths of three, four and six. Both yield smaller median relative updates on every extra pass and smaller pooled input-output angles in nine of ten comparisons. After 29.70 billion tokens at depth three, the two variants achieve NLLs of 2.8679 and 2.8615 and mean zero-shot accuracies of 41.0% and 41.2%, respectively, compared with the published Token-choice MoR results of 2.9163 and 40.0%.
