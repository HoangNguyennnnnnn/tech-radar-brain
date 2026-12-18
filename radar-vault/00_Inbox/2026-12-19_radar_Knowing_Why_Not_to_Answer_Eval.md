---
type: rss-capture
created: 2026-12-19
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.27759
published: "Fri, 18 Dec 2026 00:00:00 -0500"
---

# Knowing Why Not to Answer: Evaluating Diagnostic Abstention of Video Agents over Long Egocentric Recordings

> Nguồn: https://arxiv.org/abs/2612.27759 · 📅 Fri, 18 Dec 2026 00:00:00 -0500

arXiv:2612.27759v1 Announce Type: new 
Abstract: Wearable AI glasses continuously record hours of first-person video, enabling personal memory assistants that answer questions about a wearer's past. Because users query their history from fallible memory across recurring daily routines and under limited camera field of view, their questions frequently contain false premises, referential or temporal ambiguities, or unverifiable details. Existing video QA benchmarks and memory agents focus almost exclusively on finding an answer or making a binary refusal decision, leaving untested whether agents can explain why a question cannot be answered as asked. We introduce EgoDIA, a diagnostic abstention benchmark over 211 long egocentric recordings totaling 503 hours from Ego4D and EgoLife. EgoDIA provides 2,340 human-verified queries comprising 1,638 unattested queries across three defect families and seven categories alongside 702 paired attested queries, scoring fine-grained defect diagnosis separately from binary refusal. We evaluate 14 video-agent and abstention methods on three shared multimodal large language model backbones, alongside 19 standalone models. The best method reaches only 34.4% diagnosis recall averaged over the three backbones. Providing annotated evidence windows to memory agents yields minimal diagnostic gains, pointing to post-retrieval query verification as a major bottleneck. Finally, test-time thinking mainly suppresses false refusals, while fine-tuning on EgoDIA raises diagnosis recall to 69.5% on seen defect types. Controlled ablations suggest reliance on question priors under mismatched evidence and poor transfer to a held-out defect family.
