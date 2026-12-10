---
type: rss-capture
created: 2026-12-10
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.14004
published: "Thu, 10 Dec 2026 00:00:00 -0500"
---

# Asking Only When Necessary: Selective Human Intervention for Lab-Protocol-Aware VLA Adaptation

> Nguồn: https://arxiv.org/abs/2612.14004 · 📅 Thu, 10 Dec 2026 00:00:00 -0500

arXiv:2612.14004v1 Announce Type: new 
Abstract: Self-driving laboratories (SDLs) aim to reduce human effort through robotic automation, yet laboratory operation often involves site-specific safety protocols that require contextual human judgment unknown to a pretrained vision-language-action (VLA) policy. Continuous human supervision provides safeguards, but limits the autonomy and scalability that SDLs seek to achieve. We introduce ProtoAsk, a protocol-aware human-intervention framework that learns when a pretrained VLA-generated action chunk should request human review, therefore reducing the human effort in providing corrective demonstrations. ProtoAsk maintains a context-action graph representing relational patterns of candidate motion, objects, scene changes, interaction history, and implicitly captures information of protocols from online human intervention data. When intervention is requested, the corrective human demonstration is further used to finetune the underlying VLA, enabling progressive adaptation to meet the unknown protocols. We validate performance of ProtoAsk through experiments in chemical lab setups. Across three laboratory protocols, our algorithm achieves 0.921 +/- 0.009 ASK/EXECUTE AUROC and reduces human queries by 41.5% relative to random querying at the same 10% missed-intervention tolerance. The learned ASK decision also generalizes to unseen objects and scene configurations, achieving 0.915 +/- 0.013 AUROC. Project website https://sites.google.com/view/protoask
