---
type: rss-capture
created: 2026-11-21
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://github.com/Apakottur/unref
published: "Mon, 16 Nov 2026 13:30:30 +0000"
---

# Show HN: Unref – A Python dead code finder built on Ruff's parser

> Nguồn: https://github.com/Apakottur/unref · 📅 Mon, 16 Nov 2026 13:30:30 +0000

I wanted a good Python dead code finder that just works, with minimal config, until Ruff adds support for that ( https://github.com/astral-sh/ruff/issues/872 ). None of the newer alternatives to Vulture worked out of the box on my codebases, so I decided to build one. The first version was in Python, then I switched to Rust for speed and to reuse Ruff's parser. It checks all of CPython in under a second. It found lots of interesting dead code in my team's codebases, and it's the first time in years we've had a Python dead code finder in our CI. Feedback is very welcome, especially dead code it misses. 
 Comments URL: https://news.ycombinator.com/item?id=50517410 
 Points: 63 
 # Comments: 18
