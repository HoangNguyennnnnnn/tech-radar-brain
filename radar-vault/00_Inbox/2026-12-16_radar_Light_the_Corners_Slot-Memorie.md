---
type: rss-capture
created: 2026-12-16
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.19736
published: "Tue, 15 Dec 2026 00:00:00 -0500"
---

# Light the Corners: Slot-Memories Control Information Highways over Loops

> Nguồn: https://arxiv.org/abs/2612.19736 · 📅 Tue, 15 Dec 2026 00:00:00 -0500

arXiv:2612.19736v1 Announce Type: new 
Abstract: Standard Transformers process every input through a fixed-depth stack, but harder problems or complex physical dynamics may require multiple iterations to reach a solution. Looped Transformers enable this by repeatedly applying shared layers to hidden states before making a final prediction. However, plain loops lack explicit control over what information to retain or update across iterations, leading to residual-state explosion. Moreover, they lack memory to preserve information and pointers to selectively access hidden representations. In theoretical computer science, memory, pointers, and control states form the fundamental components of a Turing machine's computational configuration. Recursive computation therefore needs not simply more depth but a new model configuration. We thus propose Spinner, a looped Transformer with (1) slot-based memory, updated through a GRU to selectively retain past information and incorporate new observations; (2) pointers, which use masked cross-attention to direct memory slots toward distinct representations; and (3) controllers, which learn layer-wise residual gates to regulate information flow across loops. We instantiate Spinner in LeWorldModel (LeWM) and evaluate it on 2D and 3D control tasks (+1.5%-4.3% SR). Our method remains stable as the planning horizon increases (5-20) or the visual conditions shift (noise, brightness, object colors, and backgrounds), while the baseline LeWM degrades substantially. We further extend Spinner to large language models (LLMs), freezing the pretrained LLMs and learning only the memory updates and control states. Our method consistently improves performance across three QA benchmarks, whereas plain looping degrades performance.
