---
type: rss-capture
created: 2026-12-31
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.45990
published: "Wed, 30 Dec 2026 00:00:00 -0500"
---

# rustspots: Finding the Code to Change in Real Rust Bugs

> Nguồn: https://arxiv.org/abs/2612.45990 · 📅 Wed, 30 Dec 2026 00:00:00 -0500

arXiv:2612.45990v1 Announce Type: new 
Abstract: We present rustspots, a dataset for training and testing one step of bug fixing in Rust: finding the code to change. It covers 1,468 repositories, more than five times as many as the Rust part of SweLocMulti. Given a bug report and file paths or code from before the fix, a model names the files, functions or lines that the fix changed. A script scores all 862 benchmark questions in under a second, with no builds and no model as judge. The 2,513 training questions come with answers and reasoning from an open model, and share no repository, owner or fix with the benchmark. Three open-weight models solve 56.3% to 60.2% of the benchmark, against 20.1% for word matching, and 29.1% of the questions beat all three. Of the right first answers we saved, 59.5% used phrases such as "I recall" or "the actual fix", and we removed them.
