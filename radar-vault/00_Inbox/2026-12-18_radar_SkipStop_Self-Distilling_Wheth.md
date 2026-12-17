---
type: rss-capture
created: 2026-12-18
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.25461
published: "Thu, 17 Dec 2026 00:00:00 -0500"
---

# SkipStop: Self-Distilling Whether and How Long to Think without a Verifier

> Nguồn: https://arxiv.org/abs/2612.25461 · 📅 Thu, 17 Dec 2026 00:00:00 -0500

arXiv:2612.25461v1 Announce Type: new 
Abstract: Hybrid reasoning models leave it to the user whether to think, and once thinking, they often think far longer than a problem requires. Existing methods learn the choice by reinforcement learning against a verifier of final answers, which scores only complete responses and must be built for each domain. We observe that the model can supervise itself: thinking that leaves its answer distribution unchanged cannot change its expected accuracy, so a frozen copy of the model can act as a teacher that tells, without reference answers, whether to think and where in the thinking the answer settles. We introduce SkipStop, which treats the thinking length as a stopping time and learns it by self-distillation from this teacher: a cross-entropy loss fits the probability of not thinking to a soft label, a survival loss places the end of the thinking at the settled point, and two on-policy KL losses distill the teacher's answers after thinking into the no-think responses and keep the thinking close to the teacher. Trained jointly on mathematics, code, science, and function calling, a single model generates 40% fewer tokens than thinking mode at nearly the same accuracy, a larger saving than that of any baseline within one point of it, and halves the wait for an answer on easy problems. In multi-turn code and tool use, only SkipStop saves more than 20% of the thinking tokens on every test while staying within 3 points of thinking mode.
