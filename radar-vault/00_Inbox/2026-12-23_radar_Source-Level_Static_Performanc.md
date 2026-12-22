---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.34470
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# Source-Level Static Performance Estimation Through Assembly-Supervised Learning

> Nguồn: https://arxiv.org/abs/2612.34470 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.34470v1 Announce Type: new 
Abstract: AI coding agents write a growing share of code, and the code they generate is suspected to have performance problems more often than human-written code. Benchmarking every candidate an agent produces is too slow, and static analyzers such as llvm-mca, which estimate instructions per cycle (IPC) from compiled assembly, need code that compiles, which an agent's drafts often do not. We ask whether a model can estimate the static IPC that llvm-mca reports from C source alone, as a fast performance signal for coding agents. Our approach uses assembly only during training: a contrastive loss aligns the representation of each function's source with that of its own compiled assembly, and a regression loss links the representation to IPC. An instruction-aware tokenizer keeps each assembly opcode as one token, so more of each function fits into the encoder, and training on copies of functions with their declarations removed prepares the model for code that does not compile. On 344,364 C functions built from AnghaBench, assembly supervision raises the coefficient of determination $R^2$ (on log-transformed IPC) of a compact encoder from 0.593 to 0.759 compared with training on IPC labels alone, and it also improves the pretrained CodeBERT and UniXcoder encoders. The gains remain after test functions that nearly duplicate training functions are removed. On functions without their declarations, of which only 2.8% compile, the model reaches $R^2 = 0.660$. The compact encoder is about five times faster than the pretrained encoders and needs a tenth of their memory, making it cheap enough to call on every candidate.
