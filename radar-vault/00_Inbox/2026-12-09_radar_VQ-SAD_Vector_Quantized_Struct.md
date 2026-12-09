---
type: rss-capture
created: 2026-12-09
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2605.00354
published: "Wed, 09 Dec 2026 00:00:00 -0500"
---

# VQ-SAD: Vector Quantized Structure Aware Diffusion For Molecule Generation

> Nguồn: https://arxiv.org/abs/2605.00354 · 📅 Wed, 09 Dec 2026 00:00:00 -0500

arXiv:2605.00354v2 Announce Type: replace 
Abstract: Many diffusion-based molecule generation methods operate directly on raw molecular data rather than applying diffusion in a more compact latent space. To address this, we model diffusion in latent space using vector quantization; these quantized atom and edge codes yield a more compact representation in a lower-dimensional projected space. Another limitation of diffusion-based molecule generation is the lack of systematic structural modeling in node and edge noise schedules. To overcome both challenges, we treat atom and bond codes as latent variables learned via a VQ-VAE and perform diffusion in the resulting latent space. We introduce VQ-SAD, which first trains a VQ-VAE, keeps it frozen, and uses its atom and bond codebooks as tokenizers for the downstream diffusion process. VQ-SAD then combines quantized latent variables with structural information in learnable node and edge noise schedules within a diffusion model that has a learnable forward process. The larger discrete code space yields a more balanced distribution of atom and bond types, improving the denoising process. Like other end-to-end graph generators that begin from a fully masked molecule, VQ-SAD starts from a fully masked molecule during both training and inference. At inference time, it leverages a prescribed molecular scaffold provided by DiGress to supply nontrivial structural guidance; without it, starting from a masked molecule would produce a trivial structure that persists throughout diffusion.
