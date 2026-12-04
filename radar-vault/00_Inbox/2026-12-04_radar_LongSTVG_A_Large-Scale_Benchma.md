---
type: rss-capture
created: 2026-12-04
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.03197
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# LongSTVG: A Large-Scale Benchmark for Long-Form Spatio-Temporal Video Grounding

> Nguồn: https://arxiv.org/abs/2612.03197 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2612.03197v1 Announce Type: new 
Abstract: In this paper, we introduce a large-scale benchmark, named LongSTVG, that aims to facilitate the development of long-form spatio-temporal video grounding (LF-STVG). Specifically, LongSTVG contains 8,695 videos with 105.7M frames and covers a wide selection of 301 object categories across diverse scenarios. The video sequences in LongSTVG range from 5 to 10 minutes, with an average length of 7.2 minutes, making it, to date, the longest benchmark for STVG in terms of average video duration. To ensure high quality, all videos in LongSTVG are manually labeled with careful inspection and refinement. To the best of our knowledge, LongSTVG is the largest benchmark dedicated to LF-STVG. To encourage future research, we present a simple yet effective framework, dubbed RET-STVG, that localizes the target in long videos through a retrieve-then-ground strategy. The retrieval stage first identifies the target-relevant temporal segment with the given textual query and mines additional textual cues. Then, the grounding stage performs spatio-temporal localization in the temporally expanded retrieved segment with provided query and supplementary textual information. By narrowing search space from a long video to a shorter segment and exploring additional target cues, RET-STVG enables more focused spatio-temporal localization, making it well suited for LF-STVG. In extensive experiments on LongSTVG, RET-STVG largely surpasses current models, evidencing its efficacy. Moreover, RET-STVG also achieves promising performance on short-form STVG, showing generalizability. Through LongSTVG and RET-STVG, we hope to advance further LF-STVG in future research and applications. Our benchmark, and code as well as results will be released at https://github.com/VAIL-Fan/LongSTVG.
