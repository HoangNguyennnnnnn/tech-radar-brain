---
type: rss-capture
created: 2026-12-09
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.12449
published: "Wed, 09 Dec 2026 00:00:00 -0500"
---

# ReCAT: Recalibrating LLM Confidence on African-Language Tasks

> Nguồn: https://arxiv.org/abs/2612.12449 · 📅 Wed, 09 Dec 2026 00:00:00 -0500

arXiv:2612.12449v1 Announce Type: new 
Abstract: Large language models (LLMs) often exhibit high confidence in incorrect answers, highlighting the need for reliable confidence estimation, particularly across diverse tasks and underrepresented languages. We introduce \textsc{ReCAT} (Recalibrating LLM Confidence on African-Language Tasks), a Bayesian framework that jointly models token-level confidence signals, self-evaluation, task identity, and answer length to estimate answer correctness and quantify epistemic uncertainty. Through an extensive evaluation across eight LLM checkpoints, 13 NLP tasks, and 65 language codes on AfroBench, \textsc{ReCAT} consistently outperforms individual confidence signals in correctness ranking, reduces Brier scores by 60.3\% to 92.2\% relative to self-evaluation, and preferentially attenuates confidence in incorrect answers. Leave-one-language-out experiments demonstrate strong cross-lingual calibration transfer, achieving a 78.4\% reduction in macro-average expected calibration error relative to self-evaluation without target-language calibration labels. This robustness extends to the joint exclusion of seven overlapping linguistic groups, with additional mean absolute changes of only 0.0021 to 0.0092 across four evaluation metrics. Furthermore, posterior epistemic uncertainty increases in 97.7\% of checkpoint-language pairs following language exclusion, demonstrating its sensitivity to missing calibration evidence. By jointly addressing confidence recalibration, cross-lingual transfer, and epistemic uncertainty, \textsc{ReCAT} provides a principled framework for improving and characterizing the reliability of LLM predictions across African-language tasks.
