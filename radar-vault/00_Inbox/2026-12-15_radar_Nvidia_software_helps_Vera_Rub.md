---
type: rss-capture
created: 2026-12-15
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://www.aiaffairs.com/technology/nvidia-tensorrt-llm-mlperf-vera-rubin-training/
published: "Mon, 14 Dec 2026 19:35:57 +0000"
---

# Nvidia software helps Vera Rubin set fastest MLPerf times at three GPU sizes

> Nguồn: https://www.aiaffairs.com/technology/nvidia-tensorrt-llm-mlperf-vera-rubin-training/ · 📅 Mon, 14 Dec 2026 19:35:57 +0000

In a 14 December developer blog , Nvidia said its software helped Vera Rubin systems post the fastest times in a new MLPerf training test at 56, 64 and 1,024 GPUs. The systems generated attempts at software engineering problems during training. Nvidia’s run with 56 accelerators took 28.47 minutes. Nebius used the same software on 64 GPUs and finished in 24.82 minutes. 
MLCommons added the test to MLPerf Training v6.1 to measure reinforcement learning. The system scores each attempt and uses that score to improve. The test measures how long it takes to reach a set accuracy score over approximately 10 training steps; validation time does not count. Nvidia said Vera Rubin submissions using TensorRT LLM, software that runs large language models to generate answers, were fastest at 56, 64 and 1,024 GPUs. 
In Nvidia’s 64-GPU setup, each attempt takes about 140 seconds. Generating the model’s answer takes more than half that time. At 56 and 64 GPUs, separate servers split the work. At 1,024 GPUs, those parts run together.
