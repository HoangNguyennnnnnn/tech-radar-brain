---
type: rss-capture
created: 2026-08-19
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2608.18039
published: "Wed, 19 Aug 2026 00:00:00 -0400"
---

# The Polyglot's Dilemma: Conformance Testing a Dozen Specs in as Many Languages

> Nguồn: https://arxiv.org/abs/2608.18039 · 📅 Wed, 19 Aug 2026 00:00:00 -0400

arXiv:2608.18039v1 Announce Type: new 
Abstract: MongoDB maintains client libraries in a dozen programming languages, used by tens of thousands of organizations and millions of developers. Most are implemented natively rather than as wrappers around a shared core. Ensuring consistent behavior across these libraries, comprising millions of lines of code, is hard but essential. Over eleven years, we developed a specification-based testing approach: tests are written once in YAML and executed by language-specific interpreters for each library. We describe the evolution from many ad-hoc formats to a Unified Test Format, which allowed us to delete over 22,000 lines of test code. The rate of nonconformance bugs fell up to 86% in drivers that adopted YAML tests (though results varied). We report lessons learned about declarative test design, test architecture, schema evolution, and the limits of unification.
