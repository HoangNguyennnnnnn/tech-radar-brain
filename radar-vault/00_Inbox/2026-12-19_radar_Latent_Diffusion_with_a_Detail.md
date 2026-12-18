---
type: rss-capture
created: 2026-12-19
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.27968
published: "Fri, 18 Dec 2026 00:00:00 -0500"
---

# Latent Diffusion with a Detail Prior for Continuous Remote Sensing Super-Resolution

> Nguồn: https://arxiv.org/abs/2612.27968 · 📅 Fri, 18 Dec 2026 00:00:00 -0500

arXiv:2612.27968v1 Announce Type: new 
Abstract: Continuous super-resolution reconstructs a remote sensing image on a user-selected grid, where narrow gaps and repeated boundaries may occupy only a few pixels in the observation. A latent diffusion model can generate plausible detail at these scales, but the interpolated input provides little guidance about where individual edges should fall. We propose high-frequency prior-guided latent diffusion (HFPLD), which uses one learned detail prior to guide both latent generation and image reconstruction. A neural operator first predicts an image on the target grid from the low-resolution observation, and a lightweight adapter encodes this prediction to condition four reverse diffusion steps. The reconstruction branch receives the same prior on the input grid and combines its features with the decoded latent at the requested scale. Trained on AID and applied directly to DOTA and DIOR, HFPLD achieves the lowest learned perceptual image patch similarity (LPIPS) in all 24 dataset and scale combinations and the lowest Fr\'echet inception distance (FID) in 20 among the continuous methods evaluated. At eightfold magnification on AID, it reduces FID from 69.08 to 52.25 and LPIPS from 0.408 to 0.359 relative to the latent diffusion baseline LDCSR.
