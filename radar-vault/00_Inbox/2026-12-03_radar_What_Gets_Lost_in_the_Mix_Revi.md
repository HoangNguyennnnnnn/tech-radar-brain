---
type: rss-capture
created: 2026-12-03
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.02865
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# What Gets Lost in the Mix: Revisiting the Universal Refusal Direction under Multilingual Blending

> Nguồn: https://arxiv.org/abs/2612.02865 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2612.02865v1 Announce Type: new 
Abstract: Safety-aligned large language models (LLMs) are thought to share a universal refusal direction across languages, but its robustness to multilingual blending attacks remains unclear. These attacks mix several languages token by token, potentially disrupting harmful-intent recognition. We investigate whether an English-derived refusal direction remains effective on blended prompts and compare it with a direction extracted from the blends themselves. Across 17 pools of four-language mixtures and three instruction-tuned models (Qwen2.5-7B, Llama-3.1-8B, and Aya-Expanse-8B), both directions causally increase refusal rates by 14-35 percentage points, with neither direction consistently outperforming the other. Their positive alignment (mean middle-layer cosine similarity 0.66-0.72) suggests that refusal steering retains a shared functional component across blended inputs. What gets lost is not the ability to refuse, but the separation between harmful and harmless inputs: blending reduces harmful-harmless separation along the English direction (Cohen's d from approximately 5.5 to 2), despite strong probe ranking performance (AUC $\geq0.92$), indicating that a fixed decision threshold becomes unreliable. Moreover, instructing models to respond in the language blend roughly doubles harmful compliance (29.9% to 62.7% for Qwen2.5-7B) and reduces the measured harm signal across all 51 model-blend pairs. These findings suggest a dissociation between transferable refusal steering and harmful-intent recognition: refusal-related directions remain functionally effective even as blending degrades harmfulness separation. Robust multilingual defenses must therefore account for representation shifts and response-language instructions rather than rely solely on fixed English-derived thresholds
