---
type: rss-capture
created: 2026-12-02
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://deepmind.google/models/gemma/cellgemma/
published: "Wed, 02 Dec 2026 08:41:23 +0000"
---

# CellGemma – Model built to help accelerate discovery of new cancer therapies

> Nguồn: https://deepmind.google/models/gemma/cellgemma/ · 📅 Wed, 02 Dec 2026 08:41:23 +0000

CellGemma 
 Google DeepMind's next-generation biological foundation model built to help accelerate discovery of new cancer therapies 
 
 
 
 
 Read the paper 
 
 Try in Google Colab 
 
 Download from Hugging Face 
 
 
 
 
 Designed to predict how human cells react to medicine, CellGemma helps researchers test thousands of treatment strategies virtually, accelerating the discovery of promising new cancer therapies before a drug ever enters a physical lab. 
 
 
 
 
 
 
 
 
 Model size 
 
 
 
 E4B 
 
 
 New 
 
 
 Built on the Gemma 4 E4B architecture, CellGemma’s small footprint means biological scientists around the world can run large-scale virtual screens quickly and affordably, directly on a single modern workstation GPU. 
 
 
 
 
 
 
 
 
 
 Capabilities 
 
 
 
 
 
 
 A built-in vocabulary of whole genes 
 Standard AI language models split unfamiliar gene names into smaller pieces. We gave CellGemma nearly 20,000 dedicated tokens for human genes. This preserves each gene's identity and compresses data, allowing CellGemma to hold much richer biological sequences in its memory and represent any cell as a "cell sentence"—an ordered sequence of its active genes. 
 
 
 
 
 
 
 
 Built-in biological context 
 To predict reactions to brand-new drugs, CellGemma pairs each "cell sentence" with rich biological context, reading the molecular structure for chemical drugs and local protein networks for gene and cytokine targets. 
 
 
 
 
 
 
 
 Focusing on true treatment-specific changes 
 Standard models waste capacity predicting thousands of unchanged background genes or generic cellular stress responses that look the same across drugs. Instead, CellGemma generates a compact list of only the genes that shift upward or downward relative to the expected average response, capturing how specific cells resist treatment or activate backup survival pathways. This makes CellGemma the only model in our study to beat the population average across all 32 benchmark evaluations. 
 
 
 
 
 
 
 
 
 Get started with CellGemma 
 
 
 
 
 
 
 
 
 
 
 Hugging Face 
 
 
 
 Download 
 
 
 
 
 
 
 
 
 
 
 
 
 Google Colab 
 
 
 
 Download 
 
 
 
 
 
 
 
 
 
 
 
 Google AI Edge 
 
 
 
 Access
