---
type: rss-capture
created: 2026-12-22
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.29802
published: "Mon, 21 Dec 2026 00:00:00 -0500"
---

# Safety Fragility Is a Routing Problem: The Attention Bottleneck Between Harm Detection and Refusal

> Nguồn: https://arxiv.org/abs/2612.29802 · 📅 Mon, 21 Dec 2026 00:00:00 -0500

arXiv:2612.29802v1 Announce Type: new 
Abstract: Aligned language models refuse harmful requests most of the time, yet that refusal is remarkably fragile. Two lines of research explain the fragility in ways that do not fit together: one localizes safety in a single residual-stream direction or a few attention heads, the other confines it to a narrow basin in weight space that fine-tuning drifts out of. We show that they describe different components of one mechanism. We decompose safety into detection of harm, routing of that signal through attention, and emission of a refusal. Detection and action are stable under weight perturbation. What breaks is the routing: a small, non-redundant set of attention heads, which we call the gate, on which safety depends causally. Causal tests show that the gate reads a harm-specific signal at the chat-template tokens after the user's message and relays it to the layers that decide to refuse. Direct feature attribution, a common way to rank heads, misranks this set in all three model families we test. Its top head is never causally necessary, because attribution scores how much a head writes toward refusal rather than whether the output depends on it. The bottleneck also explains the basin geometry that prior work observes without a cause: safety is narrow along the gate heads' weights because small perturbations there sever the link between two otherwise stable representations. If fragility comes from depending on a few heads, training the model to stop depending on them should remove that narrow direction. Noise-injected fine-tuning on the gate removes the dependence and widens the basin along that direction, at a cost in over-refusal. The same training on the top-attribution head leaves both unchanged, because that head is redundant.
