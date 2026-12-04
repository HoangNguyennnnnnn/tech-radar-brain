---
type: rss-capture
created: 2026-12-04
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2611.40372
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# Suppressed or Absent? A Statistical Test for Language Model Unlearning

> Nguồn: https://arxiv.org/abs/2611.40372 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2611.40372v2 Announce Type: replace 
Abstract: An unlearned language model may no longer produce the forgotten answers, but with a little fine-tuning, it often does. How much of this is actually retained by the model? If the model's information about forgotten answers does not exceed what is implied in the rest of the training data, then this knowledge is called absent. The resulting test allows auditors to fine-tune the model with a small number of forgotten facts and then see how many other forgotten facts are correctly answered. We show that when knowledge is absent, the average accuracy of any auditor does not exceed the chance level calculated from the rest of the data and the facts shown to the auditor, so the false alarm rate does not exceed a chosen level. As long as there are enough forgotten answers that the rest of the data does not imply, the test can detect suppression that can be reversed with a short edit. We also show that audits of outputs, internal representations and edits form a strict hierarchy, and in key-value memories, gradient unlearning first hides knowledge and then deletes it much later. Simulation experiments confirm these results. On Gemma 3 and Llama 3.2 (one to four billion parameters) trained with fictional medical facts, the test flagged every unlearned model, including those whose answers did not reveal the knowledge, while models that had never seen these facts were rarely flagged. On real-world facts from Wikidata, where chance levels must be estimated, the conclusion is the same.
