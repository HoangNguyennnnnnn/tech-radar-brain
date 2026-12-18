---
type: rss-capture
created: 2026-12-19
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.27729
published: "Fri, 18 Dec 2026 00:00:00 -0500"
---

# The Jacobian Energy Deficit in Generative Modeling

> Nguồn: https://arxiv.org/abs/2612.27729 · 📅 Fri, 18 Dec 2026 00:00:00 -0500

arXiv:2612.27729v1 Announce Type: new 
Abstract: Why are noise-to-image generative models hard to train? Why do the best ones need many sampling steps? Why does guidance help so much? We argue that these questions are connected through a single quantity, the Jacobian Energy (JE), which measures how much the noise-to-image map stretches. For a given noise, JE indicates how typical (close to the training set) the resulting image will be. Measured across many noises, a model's JE tracks how good the model is. JE rises when a model is trained for longer, made larger, sampled with more steps or guided. A model's JE also indicates how difficult one generative task is relative to another. The reason behind these connections is that generative modeling demands high JE. Turning a smooth, typically unimodal noise distribution into a multimodal data distribution demands a map that stretches sharply, such that nearby noises may need to map to very different images. The neural network that implements this map must meet that demand, but due to their smoothness bias, neural networks tend to prefer solutions with low JE. In other words, neural networks have a JE deficit, the difference between the JE the task demands and the JE the network supplies. This JE deficit applies to all push-forward generative models, and we observe it across one-step and multi-step diffusion, GANs, and Drifting models. We demonstrate that one can reduce the JE deficit and improve generation by 1) choosing low-JE noises, which repairs broken images; 2) using models that supply more JE, which generate better images; and 3) using data that demands less JE, which is easier to generate. Finally, by estimating how much stretch a latent space demands, we can predict which latent spaces will give better FID before any generator is trained.
