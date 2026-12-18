---
type: rss-capture
created: 2026-12-19
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.27728
published: "Fri, 18 Dec 2026 00:00:00 -0500"
---

# Don't Judge an Answer by Its Phrasing: Atomic Supervision Makes a 0.8B Multimodal Judge General-Purpose

> Nguồn: https://arxiv.org/abs/2612.27728 · 📅 Fri, 18 Dec 2026 00:00:00 -0500

arXiv:2612.27728v1 Announce Type: new 
Abstract: Evaluating free-form answers requires accepting changes in phrasing while detecting changes in meaning. We introduce OffByOne-Act, a diagnostic benchmark built from EPIC-KITCHENS-100, GTEA Gaze, GTEA Gaze+ and Charades that tests correct paraphrases against closely related errors. Our central idea is that supervising these atomic distinctions can support judging beyond activity recognition. We introduce VANTAJ (Versatile Atomic Nuance Training for Answer Judging, pronounced "vantage"), a 0.8B multimodal judge trained with atomic supervision from 31 public datasets. We organize answers into comparison sets and train a shared scoring head to preserve scores across valid rewordings while distinguishing errors that change individual facts. At inference, one scalar score supports correctness decisions, preference rankings and correlation with human ratings, without task-specific heads or generated rationales. On OffByOne-Act, whose failure modes informed this supervision, VANTAJ largely resolves the tested distinctions, including on three activity datasets unseen during training. Across 24 established benchmarks, including 12 evaluated zero-shot, it supports image and video caption evaluation, caption error detection, question answering, reasoning verification and preference evaluation. VANTAJ achieves state-of-the-art results on benchmarks including LongCap-Arena, multi-reference VATEX-EVAL and EVOUNA, as well as zero-shot MOCHA and FactVC-ANet, and ranks among the top five on 16 of 24 benchmarks. On CapArena, where both judges are evaluated zero-shot, VANTAJ comes within 3.0 points of LLaVA-Critic-72B despite being 90 times smaller and requiring about 940 times fewer FLOPs on matched inputs. Atomic supervision improves performance on 23 benchmarks over matched training on raw data while keeping one shared score competitive with separate task-specific scores.
