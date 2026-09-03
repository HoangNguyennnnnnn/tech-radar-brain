---
type: rss-capture
created: 2026-09-03
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2609.00246
published: "Wed, 02 Sep 2026 00:00:00 -0400"
---

# Beyond Locks and Thread IDs: Static Data Race Detection Off The Beaten Path (Extended Version)

> Nguồn: https://arxiv.org/abs/2609.00246 · 📅 Wed, 02 Sep 2026 00:00:00 -0400

arXiv:2609.00246v1 Announce Type: cross 
Abstract: Maintaining an abstraction of the execution history of threads can improve the precision of data race detection in static analysis. Here, we extend the digest framework to handle concurrency constructs and synchronization mechanisms that have been ignored in static race detection. We introduce mechanisms for the commonly used thread barriers, as well as pthread_once, which allows to ensure that an action is executed only once. We also instantiate the framework with an abstraction of locksets held by ancestor threads. We propose a suite of litmus tests to evaluate analyses for these features and compare our implementation to state-of-the-art tools, finding that they lack support.
