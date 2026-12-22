---
type: rss-capture
created: 2026-12-22
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.29828
published: "Mon, 21 Dec 2026 00:00:00 -0500"
---

# Contrastive Robustness for Genome Language Models

> Nguồn: https://arxiv.org/abs/2612.29828 · 📅 Mon, 21 Dec 2026 00:00:00 -0500

arXiv:2612.29828v1 Announce Type: new 
Abstract: Genome language models (gLMs) like DNABERT-2 offer promising applications such as identifying whether a DNA sequence encodes an antibiotic-resistance protein. However, these models should be robust to nucleotide-level edits that leave the protein unchanged before they are safe for practical use. We use properties of the genetic code to construct synonymous, missense, nonsense, frameshift, and random variants of each gene. Fine-tuned DNABERT-2 reaches 97% accuracy on antibiotic-resistance gene classification. For both DNABERT-2 and Nucleotide Transformer v2, we find no statistically clear difference in flip rates between synonymous and missense edits of the same size. We contrastively fine-tune DNABERT-2 with synonymous positives and missense negatives and show that this roughly halves the synonymous flip rate. However, a DeepFool-inspired targeted search remains effective even after contrastive fine-tuning, and the edits it finds transfer to other models only weakly. Through ablation, we find that missense negatives substantially increase the gap between missense and synonymous flip rates. We also analyze sensitivity to nucleotide position within a codon and find that integrated gradients do not provide a useful explanation at that resolution. Our study builds on prior work on gLM robustness and shows both strengths and weaknesses of existing trustworthy-ML methods for gLMs.
