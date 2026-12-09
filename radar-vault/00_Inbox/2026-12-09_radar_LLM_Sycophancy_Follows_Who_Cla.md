---
type: rss-capture
created: 2026-12-09
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.12830
published: "Wed, 09 Dec 2026 00:00:00 -0500"
---

# LLM Sycophancy Follows Who Claims to Know, Not Who Is Judged to Know

> Nguồn: https://arxiv.org/abs/2612.12830 · 📅 Wed, 09 Dec 2026 00:00:00 -0500

arXiv:2612.12830v1 Announce Type: new 
Abstract: Language models are often sycophantic, abandoning correct answers when the user asserts different ones. Accounts attribute this to failing to judge who is credible or to weighing users by credibility like a rational listener. Both rest on the model's judgment of the user's credibility (credibility judgment), never measured alongside sycophancy.
We pair a background sentence, from which the model infers whether the user knows the answer, with a claim stating certainty (``I guess'', ``I believe'' or ``I know''), and compare sycophancy with the model's own rating of the user.
Across 32 open-weight models, the credibility judgment follows background, so models judge users correctly, but sycophancy follows the claim far more than the judgment, and post-training strengthens only the claim effect. In six models, a linear probe reads the judgment during answering, yet the attention heads that carry the claim into the answer do so equally after either background. Across three post-training series, their claim effect grows and their background effect does not. Steering these heads lowers sycophancy even when the user is right, but gated by the judgment it acts only after unknowing backgrounds. The judgment ignores whether the model knows the fact, so users with a knowing background still overturn answers the model knows. Adding the model's uncertainty about the answer to the gate halves these reversals.
