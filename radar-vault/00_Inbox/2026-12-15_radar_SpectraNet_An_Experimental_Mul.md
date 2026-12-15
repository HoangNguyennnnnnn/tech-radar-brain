---
type: rss-capture
created: 2026-12-15
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.17756
published: "Mon, 14 Dec 2026 00:00:00 -0500"
---

# SpectraNet: An Experimental Multimodal Spectroscopy Benchmark for Material Identification

> Nguồn: https://arxiv.org/abs/2612.17756 · 📅 Mon, 14 Dec 2026 00:00:00 -0500

arXiv:2612.17756v1 Announce Type: new 
Abstract: Spectroscopic material identification combines measured signals, reference libraries and chemical interpretation. Evaluating these capabilities requires experimental data with explicit material identities and reference spaces. We introduce SpectraNet, a multimodal resource containing 241,194 experimental Raman, X-ray diffraction (XRD), infrared and mass spectra across 50,046 release-level material identities. A curated Raman/XRD benchmark supports five retrieval tasks with independent query measurements and full reference galleries. Deterministic peak matching achieves Recall@1 of 60.12% for Raman, 63.67% for XRD and 66.53% for Raman+XRD fusion; Recall@10 reaches 81.91-89.96%. Lightweight CNNs perform substantially worse on material-disjoint test queries, and a Raman-XRD dual encoder retrieves near random expectation. We separately evaluate Claude Opus 4.5, Gemini 2.5 Pro and GPT-5.2 on 40 experimental spectra under seven open-ended identification conditions. Of 840 responses, identity adjudication confirms 19 (2.26%), all involving Quartz or Rutile from XRD input; 91 provide partial composition or family matches. Supplied peak lists and reasoning prompts leave identification accuracy low. SpectraNet provides a traceable experimental testbed for reference retrieval, multimodal alignment and foundation-model material identification.
