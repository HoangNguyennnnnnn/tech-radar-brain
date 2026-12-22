---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.31920
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# Breaking Ties for Free: Probability Read-Outs of Open Multimodal Judges for Best-of-N Text-to-Image Selection

> Nguồn: https://arxiv.org/abs/2612.31920 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.31920v1 Announce Type: new 
Abstract: In best-of-N text-to-image generation, a multimodal judge keeps the best of several images by its Yes or No answer or probability of Yes. Probabilities are known to help, but for judges without fine-tuning we found no measure of how much, why, or at what cost. Qwen3-VL-8B and Gemma-3-12B choose among 16 SANA-1.6B images for each of 400 GenEval style prompts. GenEval's detector grades but never selects. Tests are pre-registered. At no extra call, the probability raises the pick's detector accuracy by a modest 3.2 and 4.0 points with four candidates, on a scale from a random pick's 58.4 percent to an oracle pick's 78.1. Gemma-3-12B's larger gain reflects its excess Yes answers. On our images, the answer is this probability cut at one half, so several images usually share the top answer. The gain comes from breaking these ties. Per-element questions (2.44 calls), a tie-breaking score question or another judge add no confirmed gain over the better judge's single call. One rater, an author, checked only Qwen3-VL-8B: where its read-outs keep images with opposite detector verdicts, the rater mostly gives both the same verdict, supporting the gain's direction, not its size.
