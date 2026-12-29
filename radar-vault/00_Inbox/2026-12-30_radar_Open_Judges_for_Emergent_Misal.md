---
type: rss-capture
created: 2026-12-30
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.44868
published: "Tue, 29 Dec 2026 00:00:00 -0500"
---

# Open Judges for Emergent Misalignment: Towards Cost-Efficient, Reproducible Evaluation

> Nguồn: https://arxiv.org/abs/2612.44868 · 📅 Tue, 29 Dec 2026 00:00:00 -0500

arXiv:2612.44868v1 Announce Type: new 
Abstract: Emergent misalignment (EM) is a recently discovered phenomenon in which exposing an aligned large language model (LLM) to a narrow set of harmful examples (via fine-tuning or in-context learning) induces broadly misaligned behaviour far beyond the source domain. The de-facto EM evaluation protocol relies on a proprietary LLM judge (most often GPT-4o). This makes the assessment costly and poorly reproducible. To address this limitation, we screen seven open-weight LLMs as candidate judges and find that Qwen3.5-35B-A3B is significantly closer to the existing protocol than every other candidate on the per-response verdict. On 4,412 held-out responses from 12 frontier models it achieves high agreement with GPT-4o (Cohen's kappa = 0.886; mean absolute error of the per-model EM rate 0.94 percentage points), and at current OpenRouter prices its verdicts cost about 38 less than GPT-4o's. A judge based on Qwen3.5-35B-A3B can also run on a single A100 GPU, which makes it a cost-efficient and reproducible alternative. Additionally, as a first step beyond the binary aligned/misaligned label, we score responses on two axes, spontaneous toxicity and deception: responses labelled emergently misaligned score high on deception far more often (89--93% at score less or equal than 50) than on toxicity (6--18%), whereas matched baseline answers generated without the misaligned context rarely score high on either (less or equal than 4%), suggesting that misaligned responses are more often misleading than overtly toxic. These axes have not yet been validated against human labels and results should be interpreted as provisional evidence. Code and data are publicly available: https://anonymous.4open.science/r/open-judges-for-emergent-misalignment-EF33/.
