---
type: rss-capture
created: 2027-01-01
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.48290
published: "Thu, 31 Dec 2026 00:00:00 -0500"
---

# Teaching Video Agents When and Where to Look with Counterfactual Information Gain

> Nguồn: https://arxiv.org/abs/2612.48290 · 📅 Thu, 31 Dec 2026 00:00:00 -0500

arXiv:2612.48290v1 Announce Type: new 
Abstract: Video agents that actively retrieve fine-grained visual evidence during reasoning have shown strong potential for long video understanding. However, frame retrieval can incur high context token costs, and irrelevant retrieval can introduce noise that reduces model performance. An efficient agent must decide when to look (whether to retrieve more evidence or answer directly) and where to look (which video segment to retrieve). Existing methods for training video agents typically reward tool calls based on answer correctness, annotation matching, or judge scores; these rewards do not directly capture the marginal benefit of an additional tool call over answering directly, given what the agent already knows. We propose Counterfactual Information Gain Policy Optimization (CIGO), a reinforcement learning framework that teaches video agents when and where to look. From the same reasoning prefix, we sample counterfactual rollouts in which the agent either (1) reasons and answers directly or (2) issues a single retrieval tool call before answering. CIGO rewards each continuation based on its counterfactual information gain, measured by comparing the log-probability of the ground-truth answer relative to the other continuations from the same prefix. CIGO achieves the highest performance on four of six benchmarks among compared open-source methods, using only 4.8K training samples and no supervised fine-tuning. Agents trained with CIGO adapt their tool use to the available visual evidence, making 1.3-4.4x more tool calls when the video overview is insufficient to answer the question than when it is sufficient, whereas existing agents show similar tool-calling rates across both groups. CIGO also retrieves evidence that improves answer correctness more and demonstrates competitive performance-cost trade-offs compared to open-weight baselines. Our code is at https://github.com/Jamesding000/CIGO.
