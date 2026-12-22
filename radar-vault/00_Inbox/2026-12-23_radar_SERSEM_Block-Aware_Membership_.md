---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.32520
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# SERSEM++: Block-Aware Membership Inference in Code Language Models

> Nguồn: https://arxiv.org/abs/2612.32520 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.32520v1 Announce Type: new 
Abstract: Training data contamination compromises the reliability of code language model evaluations, motivating membership inference methods that determine whether a source file was included in the training corpus. One approach to membership inference is to average token representations across a source file to obtain a file-level representation. If membership evidence is concentrated in a single code block, averaging it together with the rest of the file may weaken that signal. We present SERSEM++, a white-box membership inference method that combines whole-file and block-level representations from a frozen target model. It trains membership probes on layer-wise averages of token representations and block-level representations aggregated through single-head attention, syntactic role pooling, and diversity-regularized multi-head attention. Combining these scores allows SERSEM++ to exploit both global and localized membership signals. With probes retrained for each target, evaluation on 2,500 labeled files from The Poisoned Chalice benchmark yielded ROC-AUCs of 0.8914 on StarCoder2-3B (up from 0.8226 for retrained SERSEM) and 0.8909 on Mellum-4B, outperforming whole-file only probes on both targets. True-positive rates at a 1% false-positive budget were 24.2% and 25.5%, respectively. The results support combining global and local representations, while the additional benefit of syntactic boundaries remains uncertain.
