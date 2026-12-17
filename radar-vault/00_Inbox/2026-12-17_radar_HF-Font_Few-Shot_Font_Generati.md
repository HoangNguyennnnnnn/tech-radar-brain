---
type: rss-capture
created: 2026-12-17
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.23702
published: "Wed, 16 Dec 2026 00:00:00 -0500"
---

# HF-Font: Few-Shot Font Generation via High-Frequency Style Enhancement and Fusion

> Nguồn: https://arxiv.org/abs/2612.23702 · 📅 Wed, 16 Dec 2026 00:00:00 -0500

arXiv:2612.23702v1 Announce Type: new 
Abstract: Few-shot font generation aims to create new fonts with a limited number of glyph references. It can be used to greatly reduce the workload of manual font design. However, although existing methods have achieved satisfactory performance, they still struggle to capture delicate glyph details, thus resulting in stroke errors, artifacts, and blurriness. To address these problems, we propose HF-Font, a novel framework that generates fonts with higher structural fidelity. Specifically, inspired by the observation that high-frequency information of character images often contains distinct style patterns (\textit{e.g.}, glyph topology and stroke variation), we develop a novel style-enhanced module to improve the style extraction by incorporating high-frequency features from reference images using a high-pass filter. Then, for guiding the generation process, we design a Style-Content Fusion Module (SCFM), which integrates the style features with a component-wise codebook that encodes content semantics. Moreover, we also introduce a style contrastive loss to better transfer high-frequency features. Extensive experiments show that our HF-Font outperforms the state-of-the-art methods in both qualitative and quantitative evaluations, demonstrating its effectiveness across diverse font styles and characters. Our source code can be found at \textcolor{blue}{\href{https://github.com/wrchen2001/HF-Font}{https://github.com/wrchen2001/HF-Font}}.
