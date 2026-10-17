---
type: rss-capture
created: 2026-10-17
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2505.11016
published: "Fri, 16 Oct 2026 00:00:00 -0400"
---

# GoLeash: Mitigating Golang Software Supply Chain Attacks with Runtime Policy Enforcement

> Nguồn: https://arxiv.org/abs/2505.11016 · 📅 Fri, 16 Oct 2026 00:00:00 -0400

arXiv:2505.11016v2 Announce Type: replace-cross 
Abstract: Modern software supply chain attacks consist of introducing new, malicious capabilities into trusted third-party software components, in order to propagate to a victim through a package dependency chain. These attacks are especially concerning for the Go language ecosystem, which is extensively used in critical cloud infrastructures. We present GoLeash, a novel system that applies the principle of least privilege at the package-level granularity, by enforcing distinct security policies for each package in the supply chain. This finer granularity enables GoLeash to detect malicious packages more precisely than traditional sandboxing that handles security policies at process- or container-level. Moreover, GoLeash remains effective under obfuscation, can overcome the limitations of static analysis, and incurs acceptable runtime overhead.
