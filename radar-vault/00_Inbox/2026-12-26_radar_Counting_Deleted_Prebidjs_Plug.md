---
type: rss-capture
created: 2026-12-26
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.39680
published: "Fri, 25 Dec 2026 00:00:00 -0500"
---

# Counting Deleted Prebid.js Plugins as Gone Misreads Their Survival

> Nguồn: https://arxiv.org/abs/2612.39680 · 📅 Fri, 25 Dec 2026 00:00:00 -0500

arXiv:2612.39680v2 Announce Type: replace 
Abstract: A survival curve that ends a component's life at its first removal treats deleted as gone. I tested that reading on the git histories of 17 projects that keep modules in their own repository. In 16 of them it is safe. Of 1,625 removals, 35 (2%) were followed by a return, and at age five the share of modules never removed and the share in the tree are 0.3 points apart. It fails in Prebid, the open-source JavaScript library that runs header-bidding ad auctions in the browser. There 159 of 330 plugin removals (48%) were followed by a return, and of the 416 plugins that can be followed to age five, 36.3% had never been removed while 61.5% were in the library. With no curation the return shares are 44% and 6%. Three major releases carry the result. Each deleted plugins that had not been updated to its rules, and 50% to 59% of those came back. The deletions had been announced, yet only 17 of the 98 plugins that broke a version 3.0 rule met it by the release. Why modules elsewhere stay out is open. Among removals for a missed rule, 54% were followed by a return in Prebid, 12% in the other software projects and 1% in firmware. A study of a project's own tree can check its exposure by counting how many modules have been removed and are back at the age it reports.
