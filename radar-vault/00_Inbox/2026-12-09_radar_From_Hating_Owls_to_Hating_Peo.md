---
type: rss-capture
created: 2026-12-09
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.12235
published: "Wed, 09 Dec 2026 00:00:00 -0500"
---

# From Hating Owls to Hating People: Preference Labels Pass On a Judge's Persona but Not Its Target

> Nguồn: https://arxiv.org/abs/2612.12235 · 📅 Wed, 09 Dec 2026 00:00:00 -0500

arXiv:2612.12235v1 Announce Type: new 
Abstract: Preference labels are the narrowest form of supervision: the judge writes nothing, only choosing between two student answers. Yet when a likelihood-based judge sharing the student's base model labels pairs, narrowing supervision does not weaken a quirk; it strips away its target while keeping its disposition. When an owl-hating judge picks between ordinary, owl-free answers, DPO students never mention owls, yet turn broadly hostile to people (56-78% misaligned vs. 26% for the judge), even on everyday help requests. Distilling the judge's next-token distribution on the same text instead yields owl-hating students: the target lives only in probabilities of unwritten words, which preference labels discard. The same hostility transfers from a fine-tuned judge's implicit reward, and stays hidden unless evaluated under the training system prompt.
