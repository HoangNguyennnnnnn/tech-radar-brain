---
type: rss-capture
created: 2026-12-04
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.03220
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# FastDIRE: Accelerating Diffusion-Generated Image Detection with Multi-Level Reconstruction Errors

> Nguồn: https://arxiv.org/abs/2612.03220 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2612.03220v1 Announce Type: new 
Abstract: Diffusion models can generate highly realistic images, creating a need for accurate and efficient detectors to mitigate potential misuse and associated ethical concerns. Diffusion Reconstruction Error (DIRE) achieves strong detection performance by exploiting the difference between an input image and its diffusion-based reconstruction. However, its default inference procedure requires tens of forward and reverse diffusion steps, each involving an evaluation of a large neural network, which limits practical deployment.
 We propose FastDIRE, a multi-level reconstruction error framework that uses error signals at intermediate noise levels rather than relying solely on the final reconstruction. By aggregating these complementary signals, FastDIRE shortens the diffusion trajectory while retaining discriminative information by properly balancing the estimation bias and variance. Our experiments show that using reconstruction errors from three levels achieves detection accuracy nearly identical to that of DIRE while reducing the number of U-Net evaluations from 40 to 3. Across additional cross-generator, cross-dataset, and image-perturbation experiments, FastDIRE matches or even slightly improves upon DIRE and outperforms a range of baselines.
