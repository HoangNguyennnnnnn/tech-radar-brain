---
type: rss-capture
created: 2026-12-10
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.14253
published: "Thu, 10 Dec 2026 00:00:00 -0500"
---

# Variance-Aware Sequence Policy Optimization

> Nguồn: https://arxiv.org/abs/2612.14253 · 📅 Thu, 10 Dec 2026 00:00:00 -0500

arXiv:2612.14253v1 Announce Type: new 
Abstract: Eliciting complex visual reasoning capabilities in VLMs via Reinforcement Learning is uniquely challenging due to the extreme heterogeneity of multimodal prompts. Existing policy optimization algorithms such as DAPO and GSPO fundamentally rely on static mechanisms to constrain policy updates. We identify this as a critical \textit{Static Dilemma}: applying the exact same clipping range across all prompts completely ignores the drastic variations in task difficulty. Consequently, this rigid boundary truncates valuable exploration on complex tasks, while failing to suppress noisy updates on simpler ones. To address this, we propose Variance-Aware Sequence Policy Optimization (VA-SPO), a dynamic RL framework that replaces rigid constraints with a variance-aware, asymmetric clipping mechanism. Utilizing Policy Ratio Variance ($\sigma_r$) as a real-time confidence monitor, VA-SPO dynamically expands the upper clipping bound for positive advantages to secure rare, correct reasoning paths during high-variance exploration. Conversely, it strictly compresses the lower bound for negative advantages to rigidly filter out incorrect reasoning. Extensive experiments on Qwen3-VL models (2B and 8B) across challenging benchmarks (MathVision, MathVista, DynaMath, and WeMath) demonstrate that VA-SPO significantly outperforms standard static baselines, including DAPO and GSPO, establishing a new algorithmic paradigm for visual reasoning. Our code is publicly available at https://github.com/shufangxun/vaspo
