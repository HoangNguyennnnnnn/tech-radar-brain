---
type: rss-capture
created: 2026-12-22
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.29703
published: "Mon, 21 Dec 2026 00:00:00 -0500"
---

# KAN Tables for Firmware: When to Replace Lookup Tables of Physics Models

> Nguồn: https://arxiv.org/abs/2612.29703 · 📅 Mon, 21 Dec 2026 00:00:00 -0500

arXiv:2612.29703v1 Announce Type: new 
Abstract: Firmware often evaluates physics models through multidimensional lookup tables, whose size grows exponentially with the number of inputs. We study Kolmogorov-Arnold networks stored as int16 tables with linear interpolation (KAN tables) as a replacement, and compare them at equal memory with uniform and anisotropic grids, CP-decomposed tables, GA2M, sparse grids and MLPs. On 12 noise-free physics models from six domains and three splits of the data, KAN tables with five or more inputs, at the tested budgets of 32 and 128 KB, are 1.6-4.1x more accurate than the grids, CP and GA2M tables of the same size on at least 7 of 8 models. A fitted, dimension-adaptive sparse grid is more accurate still on 4-6 of the 8 at 128 KB, depending on the split, and on 3 at 32 KB, but slower: against the KAN tables chosen at 16 and 32 KB on one split, the fastest sparse grid with no larger error takes 11-24x as long on a Cortex-A53, 4.6-26x on a Cortex-A7, an ESP32 and a Cortex-M4, and 3.3-6.6x against KAN tables on a scalar Cortex-A53 kernel; on two models none reaches that error. Timed against MLPs on the faster of our and vendor kernels, KAN tables reach the error of the most accurate MLP 21-56x faster on a Cortex-A53, 33-105x faster on an ESP32 and 38-123x faster on a Cortex-M4. With four or fewer inputs, at 4 KB, or on noisy measured data we find no consistent advantage.
