---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.33162
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# VeriBRT: Plan-Guided, Evidence-Based Automated Bug Reproduction

> Nguồn: https://arxiv.org/abs/2612.33162 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.33162v1 Announce Type: new 
Abstract: Bug-reproducing tests (BRTs) provide executable evidence for localizing, understanding, and validating software defects. Recent large language model (LLM) agents have made substantial progress in generating BRTs directly from natural-language issue reports and source repositories. However, existing approaches largely treat bug reproduction as a sequential generation problem, repeatedly rediscovering behavioral information while uniformly using heterogeneous evidence despite its varying reliability. Consequently, behavioral information extracted early in the pipeline cannot consistently guide subsequent reasoning, and potentially valid BRTs may be discarded due to uncertain execution or LLM-based evidence. We present VeriBRT, an LLM-based framework that rethinks both behavioral representation and evidence utilization. VeriBRT represents issue-report behavior as a persistent Two-Axis Plan, with a Checklist specifying where the generated test should reach and an Intentlist specifying what behavior it should verify. It further introduces a reliability-aware evidence strategy and is the first approach to incorporate localization coverage into the BRT generation loop as a deterministic validity criterion, using deterministic evidence for diagnostic regeneration and uncertain evidence only for confidence-based ranking. We evaluate VeriBRT on SWT-Bench Verified. Under the same DeepSeek-V4-Flash model and evaluation protocol, VeriBRT reproduces 341 of 433 issues, outperforming the strongest baseline by 9.7 absolute percentage points. Ablation, evidence-quality, and human-agreement analyses further support the effectiveness of the proposed approach.
