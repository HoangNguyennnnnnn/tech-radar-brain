---
type: rss-capture
created: 2026-12-31
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.45585
published: "Wed, 30 Dec 2026 00:00:00 -0500"
---

# From Segmentation to Downstream Tasks: Agentic 3D Segmentation, Refinement, and Application in 3D Slicer

> Nguồn: https://arxiv.org/abs/2612.45585 · 📅 Wed, 30 Dec 2026 00:00:00 -0500

arXiv:2612.45585v1 Announce Type: new 
Abstract: Biomedical imaging tasks, ranging from anatomical modeling to surgical planning, often require accurate 3D segmentations tailored to their specific objectives. Existing segmentation agents primarily focus on mask generation and provide limited support for combining task-specific refinement with downstream operations. We present SlicerAgentKit, an open-source toolkit that enables large language model (LLM) agents to perform 3D segmentation, refinement, and downstream tasks within a unified workflow. We develop four complementary tools for generating initial segmentations from free-text requests, removing disconnected artifacts, trimming unwanted regions, and recovering missing anatomy. The framework connects external LLM agents to 3D Slicer through an extensible interface, allowing users to combine these tools with existing imaging functions in reusable workflows. On Pediatric-CT-SEG, island removal followed by filling increased mean Dice from 76.18 to 78.59. Under simulated user input, refinement improved the mean Dice across all five evaluation datasets, with the largest relative gain of 15.43% on AortaSeg24. The framework was evaluated through four workflows involving cardiac modeling, lung tumor assessment, catheter navigation simulation, and liver resection planning. Distinct LLM agent frameworks executed the workflow, with all 80 runs satisfying predefined task-specific criteria. The four agentic tools supported task-specific segmentation and refinement across datasets, and different agent frameworks successfully completed representative biomedical imaging tasks. SlicerAgentKit bridges the gap between automated segmentation and downstream biomedical imaging applications, enabling LLM agents to orchestrate segmentation, refinement, and task-specific operations within a unified imaging environment. The source code is available at https://github.com/BM2Lab/SlicerAgentKit.
