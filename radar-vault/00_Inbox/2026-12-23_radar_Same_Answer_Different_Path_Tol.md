---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.32694
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# Same Answer, Different Path: Tolerance-Free, Single-Device Oracles for Silent Data Corruption on AI Accelerators

> Nguồn: https://arxiv.org/abs/2612.32694 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.32694v1 Announce Type: new 
Abstract: A GPU with a defect can return wrong numbers without any error signal, and the stress tests that fleets run before deployment miss most such devices. Screening for this silent data corruption is a testing problem whose hard part is the oracle: floating-point kernels are not exact, so a check needs a healthy peer device or a tolerance, which either raises false alarms or hides small corruptions, and re-running a test on the same device cannot see a fault that corrupts every run alike. We screen with qualified exact transformations: changes to a test's input, such as permuting or duplicating rows or shifting exponents along the reduction dimension, that alter where and on which bit patterns a kernel computes but, on healthy hardware, not a single output bit. Because this depends on the library's kernels, each transformation is admitted per operator and data type only after it has held on healthy GPUs. On A100, H100 and L40S GPUs, where the textbook error bound raised false alarms, the admitted oracles stayed silent on 12,810 held-out healthy tests and, after a soak withdrew one oracle from two (operator, data type) cells, on 865,280 fresh tests of the deployable suite. With faults injected into the machine code of library kernels, re-running caught almost none of the corrupt outputs, while the exact single-device oracles caught three in four. A frozen test suite built from them detected all 21 instruction-level fault scenarios it was run on.
