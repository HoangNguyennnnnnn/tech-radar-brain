---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.32260
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# Depth-Shallow Alignment: Diagnosing Safety Blind Spots in Recurrent-Depth Models

> Nguồn: https://arxiv.org/abs/2612.32260 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.32260v1 Announce Type: new 
Abstract: Recurrent-depth language models reuse one weight set across \textit{d} passes, turning inference-time depth into a deployment-time knob; whether safety alignment survives at every depth has not been measured. It does not: alignment edits concentrate in the first generated token (first-token KL is 3.1--7.0$\times$ the tail) and leave the shallowest, cheapest depth the least protected: depth-restricted DPO reaches 12.4\% mean ASR at \textit{d}=1 versus $\le$1.5\% at \textit{d}=2--4. A 2$\times$2 factorial over depth coverage and response-level safety supervision shows the two components are inseparable: either alone is worse than neither (over-refusal at \textit{d}=1 rises from 10.3\% to 17.8\% and 50.4\%), while together they collapse it to 3.8\%. Guided by this interaction, LoopSafeDPO applies DPO and a response-level safety loss at every depth plus a zero-initialised per-depth modulation, attaining the lowest worst-case ASR (4.3\%) and over-refusal (17.5\%); it refuses all 520 AdvBench behaviours at \textit{d}=1 where a published depth-alignment method refuses 501 (\textit{p} < 0.001) and keeps deep-layer coding ability that method loses. The effect is architecture-conditional; the token axis remains open.
