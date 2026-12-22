---
type: rss-capture
created: 2026-12-22
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.30779
published: "Mon, 21 Dec 2026 00:00:00 -0500"
---

# Anchoring Meaning, Controlling Linguistic Realization: Healthy-Control Mixing for Wernicke-Associated Transcript Generation

> Nguồn: https://arxiv.org/abs/2612.30779 · 📅 Mon, 21 Dec 2026 00:00:00 -0500

arXiv:2612.30779v1 Announce Type: new 
Abstract: Controlled pairs of healthy and aphasic responses to the same question are useful for testing clinical NLP tools and building teaching examples in speech-language pathology (SLP), without recording new patients for every scenario. However, making a language model merely sound aphasic is not real control. A model can fake disfluency simply by dropping key facts or drifting off topic. To evaluate both meaning and style separately, we formulate paired conditional control: given one interviewer question, the model generates both a healthy-control (H) response and a Wernicke-labeled (W) response. Under strictly matched LoRA training budgets, we find a counterintuitive result: replacing 20% of W training data with H data (W:H=4:1, the strongest of our three tested ratios) outperforms 100% W-only training on W generation itself. On held-out speakers, Mix 4:1 raises W BERTScore F1 by +.044, paired content preservation by +.038, and condition separation by +.107. It also beats a matched-budget W/W control and replicates across LLaMA 3 8B, Qwen3.5-9B, and Ministral-8B. Blinded SLPs likewise rate Mix 4:1 outputs higher in semantic accuracy, closer to authentic W speech patterns, and lower in potential harm. These findings support semantic anchoring as a working hypothesis, where H and W denote text-only corpus streams rather than personal diagnoses.
