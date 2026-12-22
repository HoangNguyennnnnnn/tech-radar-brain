---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.32943
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# A Shared Causal Interface for Variable Binding Across Language Model Architectures

> Nguồn: https://arxiv.org/abs/2612.32943 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.32943v1 Announce Type: new 
Abstract: Independently trained language models share compatible geometry for static factual knowledge, yet dynamic working memory (binding entities to mutable contextual roles) relies on low-rank representations whose underlying circuits vary across architectures. We ask whether independent models still converge on a shared causal interface for updating contextual state. Using role-contrast Procrustes alignment ($\Phi_{\mathrm{bind}}$), a closed-form scaled-orthogonal map fitted to residual differences for the same entity across roles, we test whether a mapped donor edit substitutes for a recipient's native counterfactual intervention. Across five 7B-12B families and 1.7B-30.5B scales spanning 2.5x residual width, $\Phi_{\mathrm{bind}}$ matches recipient-native edits across four core binding tasks (53-77% flip rates), tracks logical roles over surface order, and generalizes zero-shot to updating a seen role with an unseen fourth role. This binding subspace saturates by rank 32, survives erasing the top-128 semantic directions, and exhibits a functional double dissociation from entity-key alignment on factual versus contextual two-hop tasks. Transfer holds without self-attention (Mamba, RWKV-7), across sparse MoE (Qwen3-30B-A3B), across weight-tied looped depth (Ouro-2.6B) and their combination (Inkling-2-Mini), and without rotation across autoregressive post-training lineages. Finally, comparing from-scratch (LLaDA-1.5) and autoregressive-initialized (Dream-7B) masked-diffusion models shows that iterative denoising retains a compatible interface once edits persist across steps instead of being overwritten after a single pass. Representational convergence extends from static knowledge to a shared causal interface for dynamic working memory across modern sequence-modeling paradigms.
