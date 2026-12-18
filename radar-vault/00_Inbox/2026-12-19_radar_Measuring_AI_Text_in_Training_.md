---
type: rss-capture
created: 2026-12-19
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.28223
published: "Fri, 18 Dec 2026 00:00:00 -0500"
---

# Measuring AI Text in Training Data Without a Detector: The D\'ej\`a Vu Method

> Nguồn: https://arxiv.org/abs/2612.28223 · 📅 Fri, 18 Dec 2026 00:00:00 -0500

arXiv:2612.28223v1 Announce Type: new 
Abstract: The share of LLM-generated text on the web is growing, and this text ends up in the training data of new models. Yet we cannot measure this percentage reliably: detectors classify one document at a time, need a threshold, and make mistakes. This leaves open how much AI text a corpus contains and how it changes the models trained on it. We propose the d\'ej\`a vu method, which measures the share of AI text using the trained model itself instead of a detector. We continue pretraining the same model on web crawls from 2021 and 2025 and compare how well each version predicts paired human and ChatGPT answers to the same questions. After the 2025 crawl, the model predicts ChatGPT text better while human text barely changes (+0.02-0.03 bits per byte on HC3 and M4). The effect grows with the share of 2025 data, holds across seeds and model sizes, and is not explained by genre shifts. Calibrating this shift turns it into a meter: hidden shares of 5% and 20% are recovered as 6.0% and 20.7%. Applied to FineWeb snapshots of Common Crawl, the meter estimates 0.2% AI text in 2022, 1.9% in 2023, 9.0% in 2024, and 12.4% in 2025, in line with the Binoculars detector.
