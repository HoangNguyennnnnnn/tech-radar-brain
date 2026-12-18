---
type: rss-capture
created: 2026-12-19
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.27918
published: "Fri, 18 Dec 2026 00:00:00 -0500"
---

# Beyond Motion Style Similarity: Camera Motion Plagiarism Detection and Localization in Generative Videos

> Nguồn: https://arxiv.org/abs/2612.27918 · 📅 Fri, 18 Dec 2026 00:00:00 -0500

arXiv:2612.27918v1 Announce Type: new 
Abstract: Camera motion is a fundamental technique in filmmaking and video production that conveys the artistic intent of creators, yet remains an overlooked high-value copyright asset. With the rapid development of generative video models, distinctive camera motions can now be easily reproduced through simple prompts, raising new concerns about camera motion plagiarism. However, CineGuard, the first method for camera motion plagiarism detection, still suffers from an unclear plagiarism criterion, limited motion representation, and inadequate temporal localization. To address these limitations, we extend CineGuard in three aspects. First, the original method mainly groups camera motions based on style similarity, we therefore adopt a stricter plagiarism criterion that further considers motion direction, speed, and trajectory. Second, we augment its original motion representation, which combines optical flow and vorticity, with divergence to more comprehensively characterize translation, rotation, and zoom motions. Third, we extend the original global detection to temporal localization, enabling precise identification of reused motion segments. To support these extensions, we further expand CineFlow dataset into CineFlow++, providing pairwise samples of varying difficulty together with temporal annotations. Extensive experiments across diverse open-source and closed-source video generation models demonstrate the effectiveness and generalization of our method in both plagiarism detection and temporal localization. Code is available at https://github.com/charles335cs/CineGuard++
