---
type: rss-capture
created: 2026-12-30
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.41872
published: "Tue, 29 Dec 2026 00:00:00 -0500"
---

# Materialist: From Baked Appearance to Editable 3D Assets

> Nguồn: https://arxiv.org/abs/2612.41872 · 📅 Tue, 29 Dec 2026 00:00:00 -0500

arXiv:2612.41872v1 Announce Type: new 
Abstract: Native 3D generators produce detailed textured meshes within minutes, but their baked textures lack the material regions artists need for local edits. Turning these meshes into editable assets requires deciding which surface components to separate, at what granularity, where they lie on the mesh, and how to shade them. In a six-asset pilot, general-purpose coding agents driven by frontier closed-source vision-language models (VLMs) can write their own labeling code, but open-source backbones are generally slower and less accurate. We introduce Materialist, an agent workflow that delegates segmentation and multi-view geometry to specialized tools while leaving semantic decisions to the VLM. We fine-tune SAM 3.1 with a dense competition head to jointly decode point-text prompts in a single rendered view into mutually exclusive material masks. The prompts determine segmentation granularity, allowing the agent to revise regions for the editing task. We train the segmenter on automatically generated point-mask pairs and public material and part datasets. On 99 artist-authored TexVerse assets with ground-truth material regions, Materialist achieves an oracle mIoU of 0.732 versus 0.636 for the strongest 3D part segmentation baseline, while producing fewer than half as many regions. It also scales to generated assets with millions of faces. With open-source VLMs, Materialist matches the quality of general coding agents driven by closed-source VLMs. Compared with the same open-source VLMs in stock Codex, it uses 4.7x less time and 6.8x fewer tokens.
