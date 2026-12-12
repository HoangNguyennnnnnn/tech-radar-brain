---
type: rss-capture
created: 2026-12-12
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://www.aiaffairs.com/technology/baai-peking-university-release-streamdlm-streaming-video/
published: "Sat, 12 Dec 2026 05:15:55 +0000"
---

# BAAI and Peking University release StreamDLM for live video questions

> Nguồn: https://www.aiaffairs.com/technology/baai-peking-university-release-streamdlm-streaming-video/ · 📅 Sat, 12 Dec 2026 05:15:55 +0000

The Beijing Academy of Artificial Intelligence (BAAI) and Peking University released 4B and 8B versions of StreamDLM that answer questions as video arrives, Pandaily reported on 11 December. 
StreamDLM uses block diffusion to generate parts of an answer in parallel. It keeps incoming video and questions in one history, separate from earlier answers, so new frames can arrive while it responds. 
In single-GPU tests at native BF16 precision without quantisation, the team reported 97.5 milliseconds to first output and 194.4 tokens per second for StreamDLM-4B. StreamDLM-8B scored 66% on StreamingBench-PO, 16 percentage points above MOSS-VL-Realtime. The team also reported under 100 milliseconds from video input to first output on individual Huawei Ascend 910B and 910C, MetaX C550, T-Head and Nvidia A100 chips.
