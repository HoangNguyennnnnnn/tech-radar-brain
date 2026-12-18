---
type: rss-capture
created: 2026-12-19
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.27998
published: "Fri, 18 Dec 2026 00:00:00 -0500"
---

# Decoupling Medical LLM Reasoning with AgentTool Reinforcement Learning

> Nguồn: https://arxiv.org/abs/2612.27998 · 📅 Fri, 18 Dec 2026 00:00:00 -0500

arXiv:2612.27998v1 Announce Type: new 
Abstract: Large language models (LLMs) have achieved strong performance on medical question answering, yet single-number accuracy obscures where they fail. We introduce a diagnostic framework that decomposes static medical QA into three complementary, operationally measured abilities: Knowledge, recognition of question-relevant facts; Recall, spontaneous retrieval of those facts; and Inference, answering when relevant knowledge is provided. We instantiate this framework on MedQA, MedMCQA, and MMLU-Med. Across six LLMs, recall tracks downstream accuracy most consistently, whereas recognized knowledge has a weaker and sometimes negative association with correctness. A within-question intervention further shows that higher-scoring model-generated recall improves answer accuracy by 2.4-6.5 points over lower-scoring recall under matched knowledge-point counts. Standard GRPO, meanwhile, improves mainly medium- and high-recall questions in our setting. Motivated by these findings, we propose AgentTool RL, which makes parametric recall an on-demand tool running in an isolated context. Reasoning and recall trajectories receive separate group-wise objectives, using final-answer correctness and length-regularized recall coverage, respectively. AgentTool RL increases mean measured recall after training and improves five-benchmark average accuracy over standard GRPO from 66.2% to 69.2% on Qwen3-8B and from 71.4% to 73.8% on Qwen3.5-9B. Matched-SFT and same-context controls support the contribution of recall-specific optimization and adaptive execution.
