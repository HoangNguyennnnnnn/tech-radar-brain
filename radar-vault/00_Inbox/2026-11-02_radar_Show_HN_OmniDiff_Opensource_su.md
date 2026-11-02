---
type: rss-capture
created: 2026-11-02
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://github.com/ivankovic/omnidiff
published: "Sun, 01 Nov 2026 13:02:30 +0000"
---

# Show HN: OmniDiff – Opensource, super fast, content aware Git difftool, in Rust

> Nguồn: https://github.com/ivankovic/omnidiff · 📅 Sun, 01 Nov 2026 13:02:30 +0000

I have been researching what the ultimate diff tool would look like, based on actual diffs in open source repositories. OmniDiff can diff: code (25 languages), config, images, PDFs, archives, cursors, fonts... It's fast. It can diff C++ files of tens of thousands of lines in under 100ms, on a 2023 ThinkPad T14s. It's open source. AGPLv3. It's based on real diffs. I looked at the 7400 repositories that are listed in Gentoo packages, sampled 2000 diffs and solved them manually to get a good understanding of what is needed, before putting together the diff pipelines for each content type. Incidentally, this also forms the basis of the CI pipeline, so the robustness of the codebase is quite high. I'm still developing it. It's v0.3.0 at this time. But I have been using it daily as my git difftool for months now, and it works well. AI Disclosure: Yes, I do use AI. No, I do not vibecode. 
 Comments URL: https://news.ycombinator.com/item?id=50325253 
 Points: 159 
 # Comments: 41
