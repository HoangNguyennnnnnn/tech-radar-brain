---
type: rss-capture
created: 2026-12-26
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.41448
published: "Fri, 25 Dec 2026 00:00:00 -0500"
---

# Motion World Models for Robot Control

> Nguồn: https://arxiv.org/abs/2612.41448 · 📅 Fri, 25 Dec 2026 00:00:00 -0500

arXiv:2612.41448v1 Announce Type: new 
Abstract: We introduce Motion World Models (MWMs), a framework for language-conditioned robot control that jointly predicts future RGB frames, dense pixel motion, and relative depth with RGB-only visual conditioning. MWMs adapt a pretrained image-text-to-video diffusion model into a Motion Dreamer. Given the current RGB observation and a language instruction, the Motion Dreamer predicts a video using view tiling to combine camera views and all three modalities in each frame. The predicted motion and geometry make future scene changes explicit, providing richer cues for robot control than RGB alone. Then a transformer Action Expert maps the Motion Dreamer's internal features to robot action chunks in one forward pass. Our joint training design makes effective use of the pretrained diffusion model, enabling adaptation with limited data and modest fine-tuning. Joint motion and depth prediction also improves the quality of predicted RGB frames. Across multiple robot learning benchmarks, MWMs achieve higher task success rates than strong baselines, including RGB-only world models. We release the code and models at https://lostxine.github.io/MWMs/.
