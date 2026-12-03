---
type: rss-capture
created: 2026-12-03
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.03043
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# Axolotl: Generation of Area Forecast Discussions From AI Weather Models

> Nguồn: https://arxiv.org/abs/2612.03043 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2612.03043v1 Announce Type: new 
Abstract: AI weather models produce increasingly high-dimensional forecasts spanning many variables, atmospheric levels, locations, and lead times. For downstream use, these numerical forecasts often need to be interpreted and transformed into concise, application-relevant information such as area forecast discussions (AFDs). Large language models (LLMs) provide a natural mechanism for this transformation, but require an effective means to connect to the rich forecast state produced by the weather model. We introduce Axolotl, a parameter-efficient framework that connects an AI weather model to an LLM through the weather model's internal latent state. Latent forecast embeddings for the region of interest are projected into the LLM's input embedding space and processed alongside the text prompt. Both model backbones remain frozen, with only lightweight projection and adaptation parameters learned. We compare this latent interface with alternatives based on text summaries of selected variables and the native gridded spatial fields output by weather models. We train and evaluate our system using more than 800,000 paired weather states and forecast targets derived from National Weather Service Area Forecast Discussions. The latent interface achieves the strongest aggregate performance on a multiple-choice meteorological interpretation task, outperforming a frontier model by a margin of 21.8 percentage points. It also performs strongly on open-ended forecast generation where nearly 60% of the generated forecasts receive a score of 6 or 7 on a seven-point scale from an LLM-as-a-judge, while a novel learned weather-state-text evaluator classifies 93.6% of the generations as consistent with the provided weather state.
