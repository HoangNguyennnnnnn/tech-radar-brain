---
type: rss-capture
created: 2026-12-22
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.30884
published: "Mon, 21 Dec 2026 00:00:00 -0500"
---

# Remembering What Still Holds: Deploying Versioned Memory for Advertiser Support

> Nguồn: https://arxiv.org/abs/2612.30884 · 📅 Mon, 21 Dec 2026 00:00:00 -0500

arXiv:2612.30884v1 Announce Type: new 
Abstract: Advertisers sometimes refer to a campaign by an account they no longer use. Our support assistant needs the old account ID to find the campaign, but recommending that account would be a mistake. We deployed a long-term memory system that distinguishes additions from replacements at write time. It keeps superseded records searchable and links them to their successors, so a query mentioning an old ID can retrieve the current account and dated excerpts from the conversation. In a two-week A/B test, a service expert reviewed replies for 200 returning accounts per arm. The share of reviewed replies that treated outdated information as current fell from 11.4% to 2.3%, while the share rated satisfactory rose from 64.2% to 72.8%. The new system processed updates in the background. Memory reads took 38 ms at the median and 92 ms at the 95th percentile.
