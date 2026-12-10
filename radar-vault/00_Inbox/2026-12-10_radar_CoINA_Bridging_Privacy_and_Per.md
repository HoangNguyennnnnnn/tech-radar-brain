---
type: rss-capture
created: 2026-12-10
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.14070
published: "Thu, 10 Dec 2026 00:00:00 -0500"
---

# CoINA: Bridging Privacy and Performance in Multi-Domain Service Function Chain Partitioning with Communication-Native Attention

> Nguồn: https://arxiv.org/abs/2612.14070 · 📅 Thu, 10 Dec 2026 00:00:00 -0500

arXiv:2612.14070v1 Announce Type: new 
Abstract: Service function chain partitioning (SFCP) is a fundamental orchestration problem in multi-domain 6G networks. High-quality deployment strategies are easiest to find with full visibility into each domain's detailed information, including real-time resource utilization, topology, and local policies. However, domains are independently operated and, due to business confidentiality and administrative autonomy, do not disclose this information to external orchestrators. Orchestrators must therefore operate on coarse or aggregated information, which creates partial observability and often leads to suboptimal decisions. Existing multi-agent reinforcement learning approaches learn from limited observations, while Split Learning (SL) transforms private states into intermediate features. Nevertheless, a performance gap remains under limited information exchange, and split representations may still be vulnerable to reconstruction attacks. We propose Communication-Native Attention (CoINA), a privacy-preserving framework that distributes cross-attention computation between the orchestrator and participating domains. Each domain locally extracts request-conditioned information, while the orchestrator receives only the resulting attention logits for decision-making. By baking communication directly into the neural architecture, CoINA preserves decision-relevant information without exposing private domain states. Experiments on real-world topologies show that CoINA achieves performance close to the full-information reference while substantially improving resistance against private-information reconstruction attacks, effectively balancing orchestration accuracy and privacy in multi-domain 6G networks.
