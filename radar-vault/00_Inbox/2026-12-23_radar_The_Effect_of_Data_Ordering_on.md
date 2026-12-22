---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.31812
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# The Effect of Data Ordering on Encoder Pre-Training

> Nguồn: https://arxiv.org/abs/2612.31812 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.31812v1 Announce Type: new 
Abstract: A fixed pre-training corpus can be shuffled across domains or presented one domain at a time. We study how this choice affects what an encoder retains from each domain and its downstream performance. We train encoders with the ModernBERT architecture at three sizes for one epoch over one multi-domain corpus, varying only the chunk order, at a constant learning rate after warmup. At all three sizes, blocked runs forget the earlier domains, whereas shuffled runs end near their lowest held-out loss on every domain. Chunk order changes the final loss far more than domain rebalancing does. Downstream, ending on code lowers scores on several general-language tasks, with fine-tuning and a frozen encoder. Ending on a task's own source domain brings small gains on some tasks. We then extend code-ending runs with two short equal-length tails, one of more code and one of shuffled data. The shuffled tail removes most of the rise in held-out loss and brings mean scores on the affected tasks close to or above the shuffle baseline, whereas the code tail does not. These results suggest that briefly revisiting a mix of domains at the end of training limits the cost of blocked pre-training.
