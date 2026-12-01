---
type: rss-capture
created: 2026-12-01
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2611.35760
published: "Tue, 01 Dec 2026 00:00:00 -0500"
---

# CommitQuant: Commitment-Aware Quantization for Multimodal Diffusion Language Models

> Nguồn: https://arxiv.org/abs/2611.35760 · 📅 Tue, 01 Dec 2026 00:00:00 -0500

arXiv:2611.35760v1 Announce Type: new 
Abstract: Multimodal diffusion language models (MDLMs) incur substantial inference costs from long visual contexts and iterative denoising. Low-bit quantization can reduce inference costs, but its errors can alter position--token decisions (i.e., commitments), thereby changing subsequent denoising states. Loss gradients used to estimate modality sensitivity in autoregressive multimodal quantization are insufficient to guarantee the stability of these commitments. Our analysis shows that, within the same MDLM, visual-token features exhibit smaller loss-gradient magnitudes but greater quantization-induced commitment discrepancy than textual-token features. This mismatch motivates CommitQuant, a two-stage post-training quantization framework that targets full-precision (FP) commitment preservation. Our proposed method first calibrates decoder blocks using reconstruction weighted by modality-specific commitment discrepancies. To further align the predictions that drive commitments, we then jointly refine quantization parameters across blocks by minimizing KL divergence between FP and quantized token distributions at masked response positions under identical inputs. Across three MDLMs and seven benchmarks, CommitQuant outperforms evaluated W4A4 baselines on average, improving MMMU by up to 1.33 percentage points over FlatQuant and achieving a $1.73\times$ generation speedup over FP for LLaDA-V-8B on an NVIDIA A100 GPU.
