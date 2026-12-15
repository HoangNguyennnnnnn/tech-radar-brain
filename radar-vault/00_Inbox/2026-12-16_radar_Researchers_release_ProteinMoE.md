---
type: rss-capture
created: 2026-12-16
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://digestai.news/story/researchers-release-proteinmoe-a-16b-parameter-protein-language-model?utm_source=rss
published: "Tue, 15 Dec 2026 00:00:00 GMT"
---

# Researchers release ProteinMoE, a 16B-parameter protein language model

> Nguồn: https://digestai.news/story/researchers-release-proteinmoe-a-16b-parameter-protein-language-model?utm_source=rss · 📅 Tue, 15 Dec 2026 00:00:00 GMT

ProteinMoE scales to 16B parameters with 28% sparsity, cutting inference FLOPs by 67.7% and speeding up inference by up to 3× 
Trained on 1.2 trillion amino acids from UniRef90 and ColabFoldDB, covering eukaryotes, prokaryotes, viruses, and metagenomic sequences 
Achieves SOTA on 2,829 tasks, including mutation prediction (ProteinGym), protein property prediction (xTrimoPGLM), and de novo design benchmarks 
Scientists introduced ProteinMoE, a sparse-expert protein language model with 16 billion parameters, trained on 1.2 trillion amino acids from UniRef90 and ColabFoldDB. The model uses only 28% of its parameters per amino acid, reducing computation by 67.7% and running up to three times faster than dense models of the same size. It achieves state-of-the-art performance across 2,829 tasks, including mutation effect prediction, protein property prediction, and de novo sequence design, while offering intrinsic interpretability through expert specialization at multiple biological scales. ProteinMoE’s efficiency comes from a mixture-of-experts (MoE) architecture, where each token activates only two out of eight experts per layer. The team also developed ProteinMoE-RAG, an extension that incorporates multiple sequence alignments (MSAs) and structural inputs, improving mutation effect prediction further. The models are released on Hugging Face and via the ModelGenerator Python package, enabling replication and extension. The work challenges the traditional dense-scaling paradigm in protein modeling, balancing computational efficiency with predictive power. 
Sources: Nature Machine Learning
