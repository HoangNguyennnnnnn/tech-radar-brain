---
type: rss-capture
created: 2026-12-19
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.28359
published: "Fri, 18 Dec 2026 00:00:00 -0500"
---

# Old-Unit Tool Histories and First-Call Encoding Errors After a Contract Upgrade

> Nguồn: https://arxiv.org/abs/2612.28359 · 📅 Fri, 18 Dec 2026 00:00:00 -0500

arXiv:2612.28359v1 Announce Type: new 
Abstract: A tool can change the unit of a numeric argument without altering its function name or parameter fields, leaving earlier valid calls in context with obsolete numeric encodings. We investigate whether retaining verified old-unit conversation histories after an explicit contract upgrade induces first-attempt encoding errors on subsequent requests. Across a frozen 240-task English benchmark spanning eight unit-conversion directions and seven history conditions, we evaluate Qwen2.5-3B-Instruct and Llama-3.1-8B-Instruct when every target request explicitly states its quantity in the upgraded unit alongside an upgrade notice. Retaining three old-unit exchanges triggers high rates of exact old-encoding first-attempt errors in both models (72.3% on Qwen2.5-3B-Instruct and 83.3% on Llama-3.1-8B-Instruct), whereas clearing history or substituting length-matched unrelated exchanges eliminates these errors entirely (0.0%). Paired tests confirm highly significant carryover in both models, with error rates rising from one to three retained exchanges and concentrating most severely in fine-to-coarse unit upgrades. Appending expiration annotations to obsolete receipts proves unreliable, leaving substantial carryover in Qwen2.5-3B-Instruct and offering no reduction in Llama-3.1-8B-Instruct. By contrast, normalizing prior tool calls into schema-consistent new-unit views eliminates errors completely on Qwen2.5-3B-Instruct and reduces them by nine-tenths on Llama-3.1-8B-Instruct.
