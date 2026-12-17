---
type: rss-capture
created: 2026-12-17
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.23676
published: "Wed, 16 Dec 2026 00:00:00 -0500"
---

# Unsupervised LSTM-Autoencoder for Credit Card Fraud Screening under a Fixed Review Budget

> Nguồn: https://arxiv.org/abs/2612.23676 · 📅 Wed, 16 Dec 2026 00:00:00 -0500

arXiv:2612.23676v1 Announce Type: new 
Abstract: Card issuers can review only a small fraction of transactions manually, while fraud is rare and confirmed late. We ask how much fraud an unsupervised detector can place within such a review budget. An LSTM autoencoder is trained on normal transactions only and flags those it reconstructs poorly; input features are pre-selected with training labels, but no labels are needed at scoring time. On a public card dataset, with the most recent period held out for testing and the alarm threshold fixed on earlier validation data, reviewing about 1\% of transactions catches nearly four in five frauds, and a flagged transaction is roughly 80 times more likely to be fraudulent than one picked at random. Tighter budgets concentrate fraud further: at about one transaction in a thousand, roughly two-thirds of frauds are caught and more than half of the alerts are genuine. Isolation Forest, a One-Class Support Vector Machine and a dense autoencoder catch a similar share of frauds; the dense autoencoder, about ten times smaller, ranks frauds as well as the LSTM model, and adding preceding transactions as context makes ranking worse. Reconstruction error is thus a practical triage signal, but recurrence adds no measurable value on this benchmark.
