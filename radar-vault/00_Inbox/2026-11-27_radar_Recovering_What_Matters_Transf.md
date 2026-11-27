---
type: rss-capture
created: 2026-11-27
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2611.33455
published: "Thu, 26 Nov 2026 00:00:00 -0500"
---

# Recovering What Matters, Transferring Only What Is Reliable: Toward Precise Reference-Based Super-Resolution

> Nguồn: https://arxiv.org/abs/2611.33455 · 📅 Thu, 26 Nov 2026 00:00:00 -0500

arXiv:2611.33455v1 Announce Type: new 
Abstract: Reference-based super-resolution (RefSR) aims to recover missing details from high-quality references. However, existing methods face two fundamental challenges. First, perceptual plausibility does not guarantee content fidelity. Existing methods often produce visually convincing details without faithfully recovering reference-specific information, such as text, codes, and identity cues. Second, faithful reference reading does not guarantee reliable information transfer. Increasing reference utilization also exposes the restoration process to misleading content, as global semantic relevance does not necessarily imply local correspondence consistency. To address these challenges, we propose PreciseRef, a reference-aware generative framework for faithful and reliable RefSR. At its core, Asymmetric Twin-Attention (ATA) allows target and reference images to participate in a unified attention space while the reference keeps its own shape. By letting their image tokens interact directly through joint attention, ATA facilitates fine-grained reference information retrieval without explicit image alignment. To ensure reliable information transfer, we introduce Dual-Scale Reference Gating (DRG), which combines Semantic Relevance Gating (SRG) to filter globally irrelevant reference context and Bidirectional Consistency Gating (BCG) to suppress unreliable local correspondences. Furthermore, we establish VeriRef, a benchmark evaluating exact reference-dependent content recovery and robustness to mismatched references. Extensive experiments show that our method achieves 85.6% character accuracy and 76.3% exact code decoding, compared with 17.4% and 0% for existing methods, while effectively suppressing erroneous reference transfer. It also achieves state-of-the-art perceptual quality on CUFED5 and WR-SR.
