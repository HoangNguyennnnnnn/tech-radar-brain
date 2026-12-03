---
type: rss-capture
created: 2026-12-03
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.03541
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# Schema-Mem: Structured and Evolving Memory for Long-term Conversational Knowledge

> Nguồn: https://arxiv.org/abs/2612.03541 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2612.03541v1 Announce Type: new 
Abstract: Long-term conversational agents require memory systems that continuously acquire and maintain user-specific knowledge from unstructured dialogue histories. Existing LLM memory solutions often rely on flat text storage or coarse summaries, which suffer from redundancy and weak factual grounding, making it difficult to reason over evolving information in long-term interactions. To address this issue, we propose \textit{Schema-Mem}, a structured and evolving memory framework inspired by Schema Theory in cognitive psychology, which represents conversational knowledge as fact-level schema units. Schema-Mem incrementally builds a connected memory graph by extracting key facts from each dialogue turn, linking related historical units through hybrid lexical-semantic search, and refining memory via LLM-based verification to resolve conflicts and incorporate new details. For response generation, it performs multi-source retrieval to provide grounded evidence for reliable answers. Extensive experiments on LoCoMo and LongMemEval show the efficacy of Schema-Mem in maintaining long-term memory and producing reliable responses during extended interactions.
