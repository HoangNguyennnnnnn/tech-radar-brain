---
type: rss-capture
created: 2026-12-09
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.11837
published: "Wed, 09 Dec 2026 00:00:00 -0500"
---

# Architectural Verifiability in Agent-to-Agent Systems: Design and Evaluation of FORMA

> Nguồn: https://arxiv.org/abs/2612.11837 · 📅 Wed, 09 Dec 2026 00:00:00 -0500

arXiv:2612.11837v1 Announce Type: cross 
Abstract: Software agents can delegate and perform tasks on behalf of users or organisations. Architecting these collaborations requires decisions about what evidence participants provide, who may access it, and whose claims the verifier accepts. Successful communication alone does not establish whether the available evidence supports verification of a collaboration constraint. We introduce Formation-Oriented Reasoning for Multi-Agent Architectures (FORMA), an architectural assessment approach that distinguishes constraint checkability, evaluation, and collaboration formation. FORMA compares evidence tactics while retaining the constraint and underlying values, exposing verification effects, information disclosure, and trust dependencies. We evaluate its implementation using FORMA-Bench, which comprises 100 architectural contexts across five domains, 582 declared worlds, and 2,250 live agent-to-agent sessions across five language-model configurations. Restricted self-assertions and private evidence each supported verification in 13.9% of worlds. Disclosure, attestation, and certification supported full coverage under the stated evidence and trust assumptions. Matched tactic comparisons recovered every initially unavailable evaluation in their common population. Integrity checks prevented acceptance under the tested integrity faults, but correctly bound dishonest evidence caused 90.5% false acceptance in applicable single-issuer conditions. Live concordance ranged from 69.6% to 100.0%. Completed verifier receipts matched frozen references, while non-concordant sessions stopped before verification. The findings identify evidence arrangements as an architectural assessment concern and distinguish verification coverage from issuer honesty and execution reliability.
