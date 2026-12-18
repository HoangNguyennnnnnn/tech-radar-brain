---
type: rss-capture
created: 2026-12-19
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.27251
published: "Fri, 18 Dec 2026 00:00:00 -0500"
---

# AnchorNav: Long-Horizon 3D Game Navigation with Persistent Memory and Waypoint-Conditioned Control

> Nguồn: https://arxiv.org/abs/2612.27251 · 📅 Fri, 18 Dec 2026 00:00:00 -0500

arXiv:2612.27251v1 Announce Type: new 
Abstract: Recent advances in multimodal agents have steadily improved autonomous game-playing, yet reliable long-range navigation in photorealistic 3D games remains challenging due to open terrain, extended horizons, and the absence of privileged localization. Here we present AnchorNav, a Vision-Language-Navigation framework built around two complementary anchors: a local visual anchor for grounding route-level decisions into short-horizon actions, and a persistent global anchor for maintaining spatial consistency over time. The local anchor projects the next navigation target into the current view as a 2D waypoint, which guides a waypoint-conditioned visuomotor controller together with the language instruction. The global anchor is provided by a persistent topological memory, where visual place recognition periodically re-anchors visual odometry to previously established locations. In photorealistic 3D games, AnchorNav effectively completes long-horizon navigation and remains competitive on RxR under the VLN-CE protocol. A demonstration website is available at https://tencent.github.io/AnchorNavPage/.
