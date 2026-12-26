---
type: rss-capture
created: 2026-12-27
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.40128
published: "Sat, 26 Dec 2026 00:00:00 -0500"
---

# Coding rare failure modes in field reports when a fine-tuned classifier and a large language model agree

> Nguồn: https://arxiv.org/abs/2612.40128 · 📅 Sat, 26 Dec 2026 00:00:00 -0500

arXiv:2612.40128v1 Announce Type: new 
Abstract: Failures are counted by mode from codes on field reports, and a fine-tuned classifier seldom assigns the codes of rare failure modes. A large language model (LLM) given the code list can name rare codes without training reports, but also places them on many other reports. We propose an agreement rule: a rare code is placed only when it is the highest-ranked rare code within the classifier's top five and an LLM that answers without seeing this ranking names it. We test it with two open-weight LLMs on about 1.5 million cleaned medical device and aircraft service difficulty reports, filed from January 2025 to October 2026 under codes seen in training. The rule places 1.4 to 2.4 times as many rare codes correctly as the classifier, without more false placements, with LLM calls on 0.65% to 3.7% of reports. It finds more rare failure modes in three of four stream-years, with fewer false alarms in all four. For the reports without a rare code, a selection model that chooses among the coders' candidate codes raises accuracy over the classifier by 0.9 to 3.3 points when the LLM answers every report. Rare codes below the classifier's top five are not placed.
