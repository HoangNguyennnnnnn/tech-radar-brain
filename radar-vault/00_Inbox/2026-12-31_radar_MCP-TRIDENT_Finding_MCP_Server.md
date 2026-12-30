---
type: rss-capture
created: 2026-12-31
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.46434
published: "Wed, 30 Dec 2026 00:00:00 -0500"
---

# MCP-TRIDENT: Finding MCP Server Vulnerabilities through Repository-Adaptive Query Synthesis

> Nguồn: https://arxiv.org/abs/2612.46434 · 📅 Wed, 30 Dec 2026 00:00:00 -0500

arXiv:2612.46434v1 Announce Type: cross 
Abstract: Model Context Protocol (MCP) connects AI agents to external systems, but vulnerabilities in otherwise trusted server code can expose sensitive operations to untrusted inputs. Detecting such flaws is challenging because inputs arrive through multiple MCP capabilities and server interfaces, while their paths to sensitive operations depend on each repository's implementation. We present MCP-TRIDENT, a repository-adaptive approach to detecting vulnerabilities in MCP servers. It identifies externally influenced inputs in MCP capabilities and server-facing interfaces, combines reusable CodeQL models with repository-specific query generation to recover candidate data flows, and assesses each flow against capability intent and security checks. We also construct MCP-RepoCVE, a benchmark of 129 disclosed CVEs organized into 114 vulnerable-patched version pairs. On this benchmark, MCP-TRIDENT achieves a best-observed recall of 91.47% and F1 score of 79.46%, while avoiding false positives on patched versions for up to 90 of the 129 CVEs. An ablation study shows that repository-adaptive query generation improves detection, and further analysis shows strong performance across diverse MCP entry points and code-flow complexities.
