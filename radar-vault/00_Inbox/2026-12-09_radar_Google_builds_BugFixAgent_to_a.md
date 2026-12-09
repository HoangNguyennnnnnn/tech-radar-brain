---
type: rss-capture
created: 2026-12-09
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://digestai.news/story/google-builds-bugfixagent-to-auto-patch-code-with-bi-directional-tests?utm_source=rss
published: "Tue, 08 Dec 2026 17:00:00 GMT"
---

# Google builds BugFixAgent to auto-patch code with bi-directional tests

> Nguồn: https://digestai.news/story/google-builds-bugfixagent-to-auto-patch-code-with-bi-directional-tests?utm_source=rss · 📅 Tue, 08 Dec 2026 17:00:00 GMT

BugFixAgent generates patches and bi‑directional unit tests using Gemini models. 
A verification gate checks tests forward and reverse to catch vacuous passes. 
Curated knowledge store and repository bindings reduced fix time from 17 minutes to under 5 minutes on a sample bug. 
Google’s AI & Infrastructure team described an internal system called BugFixAgent that uses Gemini models to turn security findings, sanitizer crashes, and production crash reports into review‑ready code changes. The agent generates a patch together with a unit test, then runs a bi‑directional verification gate: the test must pass on the patched code and fail on the original code, preventing vacuous tests. A curated knowledge store captures lessons from past runs, and repository bindings let teams supply local rules so patches respect team‑specific conventions. The approach has already cut resolution times on several bugs—for example, an input‑validation issue was fixed in under five minutes after retrieving a single knowledge entry, a 78% reduction in steps. Google notes that while BugFixAgent is tailored to its monorepo, similar verification‑driven workflows can be built on Google Cloud using CodeMender or the open‑source Agent Development Kit with Gemini models. 
Sources: Google Cloud AI & Machine Learning
