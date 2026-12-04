---
type: rss-capture
created: 2026-12-04
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2601.14172
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# Measuring Human Values in Text With Classifiers: Decision Rules, Bias, and Group Comparisons

> Nguồn: https://arxiv.org/abs/2601.14172 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2601.14172v5 Announce Type: replace 
Abstract: Text classifiers are used to measure the human values that parties and news media appeal to, by counting how often each value is detected and comparing the counts across groups. They are tuned and ranked by how well they label single sentences (macro-F1), which does not show whether their counts and comparisons are right. We test a classifier comparable to the best shared-task runs on English text as a measuring instrument. The reference consists of expert labels for 14,569 held-out news and manifesto sentences (ValueEval'24 at CLEF), coded with the 19 values of Schwartz's value theory. First, the threshold that turns probabilities into labels decides the counts. The default threshold finds 39% too few value mentions, and thresholds tuned for macro-F1 find 28% too many. Thresholds that label each value as often as the annotators did get the corpus total within 1% with the same macro-F1, but not the totals of single languages. Second, correct totals do not guarantee correct comparisons. Averaging calibrated probabilities shrinks differences between manifestos and news, counts adjusted for the classifier's error rates inflate them up to 3.9-fold, and differences between languages shrink under every threshold. Third, correcting each group's estimate with its own annotated documents finds 86% of the significant language differences, against 49% for counts. Labels from Gemma-2-9B, the best large language model we tested, get the corpus total wrong by 54% to 86%. The decision rule is part of the measuring instrument, and group comparisons should be checked against annotated data.
