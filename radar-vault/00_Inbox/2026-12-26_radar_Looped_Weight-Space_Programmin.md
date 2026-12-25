---
type: rss-capture
created: 2026-12-26
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.41432
published: "2026-12-25T00:00:00.000Z"
signal: hf 8
---

# Looped Weight-Space Programming: LLM-Written Transformers for Long Algorithmic Reasoning

> Nguồn: https://arxiv.org/abs/2612.41432 · 📅 2026-12-25T00:00:00.000Z

👍 8 (Hugging Face Daily Papers) · code: https://github.com/mbzuai-oryx/LoopedWSP — Large language models (LLMs) can explain an algorithm far better than they can execute it themselves in text. Instead, we ask the LLM to write a single step of the algorithm into the weights of a block, and a looped transformer repeats the block as many times as the input needs. We call this looped weight-space programming. On Maze-Hard, a written transformer with 20K weights solves 100% of the test mazes, yet gradient descent on the same architecture solves 0%. Even with a 16x wider variant, trained with more computation than the strongest trained baselines, it still solves 0%. Because the loop repeats a single deterministic step, the written weights generalize far beyond the sizes they were checked on, up to a 100,000 x 100,000 maze. The same recipe carries to eight more benchmarks, where the written transformers reach 100% for only 1 to 37 US dollars in tokens each. We hope this work will encourage the use of written transformers as known solutions for testing optimization and interpretability methods. Code and weights are available at https://github.com/mbzuai-oryx/LoopedWSP.
