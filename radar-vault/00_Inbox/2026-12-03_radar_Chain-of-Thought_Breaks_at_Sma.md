---
type: rss-capture
created: 2026-12-03
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.03969
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# Chain-of-Thought Breaks at Small Output Vocabularies While Direct Answers Survive

> Nguồn: https://arxiv.org/abs/2612.03969 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2612.03969v1 Announce Type: new 
Abstract: Vocabulary pruning makes language models smaller and faster, but it is tested with direct-answer metrics. We ask what a small output vocabulary does to chain-of-thought (CoT) reasoning. The intervention acts at decoding time only: the model reads the prompt normally, but a logit mask lets it generate from only the lowest-index token identifier fraction {\alpha} of its ordinary tokens, plus the few tokens needed to write the answer line. We test 21 checkpoints on MMLU, ARC-Challenge and GSM8K. First, with lowest-index kept sets, CoT performance degrades faster: on MMLU and ARC the median model-task pair keeps about half of its accuracy at {\alpha} = 0.05 and under a fifth at {\alpha} = 0.01, while direct letter answers of instruct checkpoints survive down to {\alpha} = 0.001 (a lower bound, because the answer letters stay in the kept set). Second, the floor varies substantially between checkpoints and follows model version and post-training, not size. Third, at the smallest {\alpha} most correct CoT answers are written before any reasoning is done. Fourth, at {\alpha} = 0.05 a random set of tokens of the same size gives almost no correct answers (Qwen3.5-2B and 9B), while a set of the most frequent tokens does as well as or better than the lowest-index set (2B and 9B; the size of its gain on 9B GSM8K depends on 536 always-kept tokens), so the floor depends on which tokens are kept and not only on how many. We draw out what this means for evaluating vocabulary pruning: test with chain of thought, compare more than one way of choosing the kept tokens, and check stopping and parse rates, not only accuracy.
