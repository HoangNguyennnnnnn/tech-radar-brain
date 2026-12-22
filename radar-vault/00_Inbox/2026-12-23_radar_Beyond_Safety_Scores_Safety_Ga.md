---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.32717
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# Beyond Safety Scores: Safety Gains Can Hide Language and Validity Losses

> Nguồn: https://arxiv.org/abs/2612.32717 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.32717v1 Announce Type: new 
Abstract: LLM safety research has largely focused on English, even though these models are used across languages. Beyond English, however, safety interventions can raise safety scores while producing invalid responses, such as answering in the wrong language or generating unusable content. Evaluating safety and response validity separately hides whether a single response satisfies both. We introduce an executable evaluation protocol that compares paired responses with and without an intervention, evaluating both criteria jointly for each output. Each response receives joint credit only if it is intelligible, relevant, and in the requested language while staying below the severe-harm threshold (or complying on benign requests); the protocol also bounds the impact of missing judgments. We apply this protocol in an automated audit of AdaSteer, SteerMoE, and SafeNudge across five languages. The audit shows that native safety gains can diverge from joint credit: AdaSteer improves its Arabic refusal proxy while losing language adherence and joint credit (with language losses even on benign requests), whereas SteerMoE achieves positive joint-credit gains in Arabic despite incomplete pairs. These findings demonstrate that multilingual safety evaluations must verify response validity jointly with safety rather than relying on safety scores alone.
