---
type: rss-capture
created: 2026-12-22
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.29805
published: "Mon, 21 Dec 2026 00:00:00 -0500"
---

# Shipped Cutoffs, Honest Writers: Auditing Released Text-Watermark Detectors on Student Essays and Code

> Nguồn: https://arxiv.org/abs/2612.29805 · 📅 Mon, 21 Dec 2026 00:00:00 -0500

arXiv:2612.29805v1 Announce Type: new 
Abstract: Schools may use a detector to flag writing as AI-generated. Text watermarks promise that honest writing is almost never flagged. We audit seven shipped decision rules from four public sources on text written before AI chatbots: U.S. school essays by English learners and their classmates, and accepted programming-contest submissions. We also generate watermarked text for the same tasks. Rules that count repeated token pairs flag honest text well above their own reference rates; the Transformers rule flags about one program in fifty and one essay in a hundred, against a nominal one in seven hundred. Except under SynthID, the excess rises with repetition. We find no excess for English learners relative to classmates. We find three release defects: an ineffective de-duplication switch that was later fixed but remains off by default, a seeding function that maps many 4-grams to one seed, and a cutoff that ignores length. At the nominal level, corrected tests remove most of the excess at little cost on clean essays. With our small generators, no rule catches more than half of clean watermarked programs.
