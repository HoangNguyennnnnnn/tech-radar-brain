---
created: 2026-06-22
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://huggingface.co/blog/zai-org/glm-52-blog
published: "Wed, 17 Jun 2026 09:01:25 GMT"
---

# GLM-5.2: Built for Long-Horizon Tasks

> Nguồn: https://huggingface.co/blog/zai-org/glm-52-blog · 📅 Wed, 17 Jun 2026 09:01:25 GMT

Hugging Face 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 Back to Articles 
 GLM-5.2: Built for Long-Horizon Tasks 
 Team Article Published
 June 17, 2026 
 
 
 Upvote 92 
 
 
 
 
 
 
 
 +86 
 
 
 
 
 Z.AI zaiorg Follow 
 
 
 
 zai-org 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 We're introducing GLM-5.2, our latest flagship model for long-horizon tasks. It marks a substantial leap in long-horizon task capability over its predecessor GLM-5.1 and, for the first time, delivers that capability on a solid 1M-token context . GLM-5.2's new capabilities include: 
 Solid 1M Context: A solid 1M-token context that stably sustains long-horizon work 
 Advanced Coding with Flexible Effort : Stronger coding capabilities with multiple thinking effort levels to balance performance and latency 
 Improved Architecture : We propose IndexShare , which reuses the same indexer across every four sparse attention layers, reducing per-token FLOPs by 2.9× at a 1M context length. We also improve GLM-5.2’s MTP layer for speculative decoding, increasing the acceptance length by up to 20% 
 Pure Open : An MIT open-source license — no regional limits, technical access without borders 
 Supporting long-horizon tasks starts with making long context engineering-usable: the model must maintain quality across long, messy coding-agent trajectories, not just accept more tokens. A 1M context is easy to claim, but much harder to keep reliable under real engineering pressure. To this end, we substantially expanded 1M-context training for coding-agent scenarios, covering large-scale implementation, automated research, performance optimization, and complex debugging. The result is a long-context system that is not only wide in scope, but solid in execution: a practical substrate for sustained engineering work. 
 This capability is reflected in GLM-5.2's performance on three long-horizon coding benchmarks. FrontierSWE measures whether an agent can complete open-end
