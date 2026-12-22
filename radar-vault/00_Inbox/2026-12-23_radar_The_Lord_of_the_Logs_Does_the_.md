---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.31623
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# The Lord of the Logs: Does the Choice of Logging Library Affect Energy Consumption in Python?

> Nguồn: https://arxiv.org/abs/2612.31623 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.31623v1 Announce Type: new 
Abstract: Computing's electricity use is growing quickly, and small implementation choices add to it: logging runs in almost every server, pipeline, and training loop, and its energy accumulates over millions of calls. Yet, to our knowledge, logging energy has so far been measured only in Android apps, and never compared across logging libraries. We measured the whole-system energy of seven Python logging libraries with a hardware power meter, across six logging rates and six message sizes in 5,290 runs, and then replaced the logging library in Hugging Face Transformers and TensorFlow workloads. In the benchmark, logging at 10 messages per second or less added at most 0.18 W, whichever library was used. At 100 and 1,000 messages per second, the libraries differed: Picologging used about half the energy per message of the standard library and Aiologger about eight times as much, and the logging rate generally mattered more than the message size. These savings also carried over to real applications: when configured to emit about two million log messages per run, the Hugging Face Transformers and TensorFlow workloads used 1,235 J and 828 J less energy with Picologging than the standard library. Library choice therefore matters for energy where logging is frequent and makes up a noticeable share of a program's work.
