---
type: rss-capture
created: 2026-11-26
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://github.com/lsernau/grh-lean
published: "Wed, 25 Nov 2026 21:48:10 +0000"
---

# Much shorter version of GRH Lean verification from Anthropic

> Nguồn: https://github.com/lsernau/grh-lean · 📅 Wed, 25 Nov 2026 21:48:10 +0000

Branches Tags 
 
 
 
 
 
 
 
 Open more actions menu 
 
 
 
 Latest commit 
 
 
 History 
 1 Commit 
 1 Commit 
 
 
 
 
 Folders and files 
 Name Name Last commit message 
 Last commit date 
 
 grh-compact 
 
 
 
 grh-compact 
 
 
 
 
 
 
 
 grh 
 
 
 
 grh 
 
 
 
 
 
 
 
 LICENSE 
 
 
 
 LICENSE 
 
 
 
 
 
 
 
 README.md 
 
 
 
 README.md 
 
 
 
 
 
 
 
 
 
 
 
 Repository files navigation 
 
 
 
 
 
 
 
 GRH for Dirichlet L-functions, in Lean 4 
 
 Research artifact. Not maintained and not accepting contributions. 
 A Lean 4 proof of the Riemann Hypothesis and of the Generalized Riemann
Hypothesis for Dirichlet L-functions, built on Mathlib and using only the
axioms propext , Classical.choice and Quot.sound . 
 The proof is based on Levent Alpöge's, with Claude ( https://alpo.ge/remark.pdf ).
This repository is a shorter version, produced in collaboration with my
colleagues at Anthropic, and Claude. 
 Two editions 
 
 grh/ : readable edition, about 300,000 lines. Start at grh/GUIDE.md . 
 grh-compact/ : the same five theorems, about 76,000 lines. 
 Each folder is its own Lake project with its own README. 
 Build 
 
 Needs Lean v4.35.0 and Mathlib at commit 56a00585. In either folder: 
 lake exe cache get
lake build
lake env lean scripts/PrintAxioms.lean 
 A build takes one to two hours on 12 cores with 24 GB of memory (about
85 minutes more if the Mathlib cache is missing). 
 Status 
 
 The proof has passed machine checks only, listed in each folder's README.
No mathematician has read it through, and no paper comes with it. 
 License 
 
 Apache 2.0, Copyright 2026 Anthropic, PBC. See LICENSE , and NOTICE and ATTRIBUTION.md in each folder. 
 
 
 
 
 
 
 
 
 About 
 A short Lean 4 proof of the Generalized Riemann Hypothesis 
 Resources 
 Readme 
 Apache-2.0 license 
 Activity 
 
 Stars 
 443 stars 
 Watchers 
 2 watching 
 Forks 
 32 forks 
 
 
 Report repository 
 
 Releases 
 
 
 
 Packages 
 
 
 Contributors 
 
 
 Languages
