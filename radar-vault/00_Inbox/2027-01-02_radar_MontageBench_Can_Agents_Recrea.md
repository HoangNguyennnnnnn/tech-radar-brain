---
type: rss-capture
created: 2027-01-02
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.49163
published: "Fri, 01 Jan 2027 00:00:00 -0500"
---

# MontageBench: Can Agents Recreate Applications from Screen Recordings Alone?

> Nguồn: https://arxiv.org/abs/2612.49163 · 📅 Fri, 01 Jan 2027 00:00:00 -0500

arXiv:2612.49163v1 Announce Type: new 
Abstract: Coding agents now build complete applications; recreating one tests whether they also understand software. Existing benchmarks, however, either let agents query a reference or rebuild one page from one video; neither tests recreation from screen recordings alone. Each recording shows only a fragment of the model behind the interface: its functions, states, and data flows. We introduce and release MontageBench, a benchmark of 57 closed-source web, SaaS, and desktop applications with 25 to 379 recordings each. With the original application blocked, agents must recreate the demonstrated functions as one runnable application from the recordings alone. MontageForge, our agent skill, models each application by probing the original, records tasks until they cover the model, and writes held-out tasks that recombine demonstrated functions. It also freezes a driver that runs them on every rebuild: structure checks test the interface, and outcome checks compare results with answers frozen on the original. Across seven frontier agents in their six official native harnesses, the best agent attains only 37.6% TaskPass (61.9% FuncPass), and the four lower-tier agents fail largely because required functions are never built. The three leading agents recover the interface but only part of the model behind it: their failures are mostly wrong results, not unbuilt functions. Recreating an application from screen recordings alone thus depends less on rebuilding the interface than on inferring the model behind it. Code and benchmark are available at: https://github.com/Zeo-Xu/MontageBench.
