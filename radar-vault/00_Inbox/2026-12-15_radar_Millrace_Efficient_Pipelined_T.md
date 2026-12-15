---
type: rss-capture
created: 2026-12-15
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.17468
published: "Mon, 14 Dec 2026 00:00:00 -0500"
---

# Millrace: Efficient Pipelined Training for Speculative Decoding

> Nguồn: https://arxiv.org/abs/2612.17468 · 📅 Mon, 14 Dec 2026 00:00:00 -0500

arXiv:2612.17468v1 Announce Type: new 
Abstract: Speculative decoding accelerates large language model inference by using a smaller draft model to propose tokens for the larger model to verify in parallel. Modern drafts learn from the larger model's intermediate features, making their training cost depend on how these features are prepared and delivered. Storing all features for 250B tokens requires 7.68 PB with a 92B model, yet preparing them during training can leave trainers waiting for complete inputs. We present Millrace, a streaming system based on the observation that record selections and reuse can be known before expensive feature computation. Replaying the configured sampler ahead of execution exposes immediate demand and retention value while preserving its selections. This lets the system prepare features for upcoming inputs and retain frequently reused features in fast memory, reducing repeated reads and recomputation. An independent pool of high-bandwidth memory (HBM) Relay workers decouples shared features from producer buffers and delivers the required feature ranges into training inputs. Using this demand, Millrace chooses retention versus reconstruction, schedules contending operations jointly, and compares device partitions as training stages change. For Qwen3-8B, Millrace reduces the time spent on feature preparation and draft training by 40.5-57.6% across 8K-32K compared with the fastest baseline. A 4,432-step production run with a 92B feature producer demonstrates sustained draft training.
