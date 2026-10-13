---
type: rss-capture
created: 2026-10-13
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2603.17133
published: "Mon, 12 Oct 2026 00:00:00 -0400"
---

# Identity-Based Signing Shifts, Not Solves, Usability: Evidence from Five Identity-Based Signing Ecosystems

> Nguồn: https://arxiv.org/abs/2603.17133 · 📅 Mon, 12 Oct 2026 00:00:00 -0400

arXiv:2603.17133v2 Announce Type: replace 
Abstract: Identity-based software signing tools aim to make software artifact provenance verifiable while reducing the burden of long-lived key management. These tools are becoming critical infrastructure for secure software supply chains and are increasingly embedded in build, deployment, and release workflows. However, there is limited cross-tool, longitudinal evidence about which usability problems arise in practice and how reported concerns change over time. This gap matters because unusable signing and verification workflows can reduce adoption or lead to misconfiguration, undermining intended integrity guarantees.
 We conducted the first mining-software-repositories study of five identity-based signing ecosystems with public development repositories: Sigstore, OpenPubKey, HashiCorp Vault, Keyfactor, and Notary v2. We analyzed approximately 3,900 GitHub issue discussions from November 2021 to November 2025. We coded each issue for reported usability concerns and affected surfaces, comparing patterns across tools and over time. Across ecosystems, reported concerns are especially prominent around CLI tooling, policy/configuration, and verification workflows. Longitudinal Poisson trend analysis shows that reported issue counts decline substantially for several repositories, increase for OpenPubKey, and show no statistically detectable overall trend for the Keyfactor repositories, while trajectories vary across concern types. These results indicate that identity-based signing reduces direct key-management burdens while relocating complexity to policy configuration, verification, cross-component coordination, and workflow integration. Our findings motivate treating verification semantics, policy validation, cross-component observability, and deployment integration as first-class usability targets.
