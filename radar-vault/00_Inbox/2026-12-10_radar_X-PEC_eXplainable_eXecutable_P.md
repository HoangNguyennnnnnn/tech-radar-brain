---
type: rss-capture
created: 2026-12-10
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.14257
published: "Thu, 10 Dec 2026 00:00:00 -0500"
---

# X-PEC: eXplainable & eXecutable Pairwise Embedding Comparison

> Nguồn: https://arxiv.org/abs/2612.14257 · 📅 Thu, 10 Dec 2026 00:00:00 -0500

arXiv:2612.14257v1 Announce Type: new 
Abstract: Assessing whether two representation spaces are structurally consistent is critical for multilingual retrieval, clustering, and data auditing. Conventional measures such as cosine similarity, CCA, and CKA summarize pairwise correspondence or global dependence but do not test whether two spaces preserve local neighborhood topology, allowing localized or distributed misalignment to hide behind strong aggregate scores. We introduce X-PEC (eXplainable and eXecutable Pairwise Embedding Comparison), a graph-spectral framework that unifies mismatch detection, localization, and alignment. X-PEC constructs q-nearest neighbor graphs over paired instances and compares their normalized Laplacians, aggregating multiple spectral directions via a Ky-Fan discrepancy to capture structural disagreement dispersed across semantic regions. Further, the leading eigendirections of the Laplacian difference yield spectral attribution scores that localize corrupted instances and improve detection under distributed mismatch. Finally, we show that under matched training budgets, augmenting standard alignment objectives with X-PEC reduces cross-lingual discrepancy and improves neighborhood-level retrieval.
