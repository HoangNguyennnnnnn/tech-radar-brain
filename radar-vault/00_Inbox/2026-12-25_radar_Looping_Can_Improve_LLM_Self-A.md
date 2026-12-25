---
type: rss-capture
created: 2026-12-25
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.36998
published: "2026-12-23T00:00:00.000Z"
---

# Looping Can Improve LLM Self-Assessment

> Nguồn: https://arxiv.org/abs/2612.36998 · 📅 2026-12-23T00:00:00.000Z

👍 38 (Hugging Face Daily Papers) · code: https://github.com/ShiyuNee/LoopConf — Accurate self-assessment is essential for trustworthy large language models (LLMs), yet the models tend to be overconfident. While the extra computation involved in explicit reasoning can benefit self-assessment, the generated reasoning content may also interfere with it. Looped LLMs offer a way to increase reasoning computation without generating more intermediate tokens. However, how such computation affects self-assessment remains largely unexplored. We systematically investigate self-assessment in looped LLMs and compare the effects of increasing recurrent depth and explicit reasoning effort. Our experiments across six knowledge-intensive and reasoning-intensive benchmarks reveal four main findings. (1) The looped LLM still remains overconfident, typically more so after answering. (2) More recurrent computation improves accuracy and reduces confidence primarily in incorrect responses. This generally improves confidence calibration and discrimination. (3) In contrast, extending explicit reasoning can raise confidence in both correct and incorrect responses, limiting its benefits for self-assessment. (4) Allocating extra compute to recurrence is generally more cost-effective than extending explicit reasoning.
