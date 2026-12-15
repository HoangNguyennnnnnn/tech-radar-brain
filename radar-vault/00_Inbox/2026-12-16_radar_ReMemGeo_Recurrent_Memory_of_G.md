---
type: rss-capture
created: 2026-12-16
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.20068
published: "Tue, 15 Dec 2026 00:00:00 -0500"
---

# ReMemGeo: Recurrent Memory of Geometry for UAV Navigation

> Nguồn: https://arxiv.org/abs/2612.20068 · 📅 Tue, 15 Dec 2026 00:00:00 -0500

arXiv:2612.20068v1 Announce Type: new 
Abstract: Language-guided UAV navigation requires integrating current observations with historical spatial information to plan flight paths that meet task requirements and environmental constraints. Existing methods often rely on pretrained vision language models (VLMs) with limited native support for geometry and continuous actions. Memory augmented approaches incorporate historical observations, but structured memory storage can grow with episode length, while sliding windows discard early observations. We propose ReMemGeo-Nav, which learns to retain navigation-relevant spatial information in fixed-size recurrent memory under joint depth reconstruction and navigation supervision. An action network uses this memory to predict continuous 4DoF actions. To strengthen the model's ability to use historical spatial information in complex navigation tasks, we further introduce ReMemGeo-Bench, a UAV navigation dataset with six task categories covering precise spatial control and history dependent tasks such as navigation under target occlusion and return navigation. ReMemGeo-Nav outperforms the compared models on indoor and outdoor benchmarks. Further training on ReMemGeo-Bench raises success rates on these datasets to 58.25% and 90.84%, respectively, while improving performance across all six ReMemGeo-Bench categories.
