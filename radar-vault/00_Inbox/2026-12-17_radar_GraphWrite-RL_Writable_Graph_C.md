---
type: rss-capture
created: 2026-12-17
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.23703
published: "Wed, 16 Dec 2026 00:00:00 -0500"
---

# GraphWrite-RL: Writable Graph Control with Source-Admissible Reinforcement Learning

> Nguồn: https://arxiv.org/abs/2612.23703 · 📅 Wed, 16 Dec 2026 00:00:00 -0500

arXiv:2612.23703v1 Announce Type: new 
Abstract: In multi-hop question answering, a relation in one passage can help a retrieval agent find the next. GraphWrite-RL trains a policy to build a temporary graph for each question. The graph starts empty. As the policy reads passages, it chooses which candidate relations to add. An edge added at one step can guide the next search. To prevent the policy from earning credit by citing its own graph, an Evidence Ledger restricts answer evidence to original passages read before answering. Positive reward requires token overlap with a reference answer and a passing support check on the cited passages. Across 2WikiMultiHopQA, HotpotQA and MuSiQue, the 7B policy averages 45.33 exact match and 54.13 F1, outperforming GraphRAG-R1, Search-R1 and prompt-driven KGEIR. On single-hop PopQA, it trails Search-R1 by 1.58 F1 points. Matched ablations show that exposing candidate relations together with validation feedback improves F1. With candidate exposure, validation and write feedback held fixed, making accepted relations available for later retrieval improves F1 by 10.43 points. A blinded evaluator judged 35.83% of answers fully supported by their cited passages under source-admissible training, compared with 23.17% under an F1-only reward. With the Ledger checks enabled, none of the 36 trap trajectories in our stress suite earned positive reward.
