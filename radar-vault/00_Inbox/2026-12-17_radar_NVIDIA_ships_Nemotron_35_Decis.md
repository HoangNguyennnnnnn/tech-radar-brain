---
type: rss-capture
created: 2026-12-17
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://digestai.news/story/nvidia-shows-how-companies-can-posttrain-nemotron-models-for-better-co?utm_source=rss
published: "Mon, 14 Dec 2026 17:00:57 GMT"
---

# NVIDIA ships Nemotron 3.5 Decision for structured agent decisions

> Nguồn: https://digestai.news/story/nvidia-shows-how-companies-can-posttrain-nemotron-models-for-better-co?utm_source=rss · 📅 Mon, 14 Dec 2026 17:00:57 GMT

Nemotron 3.5 Decision returns JSON decisions (e.g., routing, urgency) without text generation, using 8.49B parameters 
Throughput mode speeds up inference by encoding evidence once but may reduce accuracy; accuracy mode prioritizes precision 
Independent benchmarks on NVFP4 checkpoint scored 66 (Artificial Analysis) and 56.53 (Decision Index 0.4.1) in throughput mode 
NVIDIA released Nemotron 3.5 Decision on December 15, 2026, as an open-weight model and API tool for developers. The 8.49-billion-parameter model specializes in structured decisions—routing, tool selection, and urgency scoring—returning JSON outputs without text generation. It supports two checkpoints: BF16 (17 GB) for Ampere/Hopper GPUs and NVFP4 (7.09 GB) for Blackwell, both licensed under OpenMDW 1.1. Throughput mode processes evidence once for multiple questions, boosting speed but potentially reducing accuracy, while accuracy mode handles one question per read. NVIDIA warns confidence scores are not calibrated probabilities and that the model complements—not replaces—dedicated safety systems. The model was trained on 19 million+ rows from NVIDIA’s datasets, public sources, and synthetic examples, with decontamination against decision benchmarks. Independent benchmarks on the NVFP4 checkpoint in throughput mode scored 66 on Artificial Analysis Decision Index v2.1 and 56.53 on Decision Index 0.4.1. NVIDIA provides NeMo AutoModel recipes for LoRA fine-tuning (1.04% of parameters) and backbone tuning on eight-GPU nodes, emphasizing customization for specific workloads. 
Sources: MarkTechPost , TechCrunch AI , Unite.AI , NVIDIA Blog
