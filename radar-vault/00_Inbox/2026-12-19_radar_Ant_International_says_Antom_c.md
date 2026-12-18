---
type: rss-capture
created: 2026-12-19
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://www.aiaffairs.com/technology/ant-international-antom-payment-losses/
published: "Fri, 18 Dec 2026 04:15:55 +0000"
---

# Ant International says Antom cut payment losses by 38%

> Nguồn: https://www.aiaffairs.com/technology/ant-international-antom-payment-losses/ · 📅 Fri, 18 Dec 2026 04:15:55 +0000

On 17 December, Pandaily reported details of Ant International’s 7-billion-parameter payment-risk model. Its authors said it reduced payment losses by 38% in production. 
Antom 3-in-1 Transformer uses behaviour histories, transaction details and connections between entities to detect risky payments. Its authors said it ran for four months on Ant International’s multi-billion-transaction platform, with the loss-rate reduction measured against manual-feature and XGBoost pipelines. 
For pretraining, its sequence encoder learns from earlier behaviour and later summaries without fraud labels assigned by hand. Graph representations are calculated offline and retrieved during transactions, keeping that work outside the live checkout path. Pandaily reported average monitored serving latency of 46.66 milliseconds and a P99 of 80.16 milliseconds, within the 120-millisecond model-serving budget. P99 means 99% of requests took no longer than 80.16 milliseconds. 
On the public IBM credit card dataset, the paper reported average precision of 0.3829, against PRAGMA’s 0.3412. Average precision measures how well a model identifies fraud across different detection thresholds. It reported recall of 83% and 97% of fraudulent transactions at 0.5% and 1% alert budgets, respectively. An alert budget limits the share of transactions flagged for review. The authors said they withheld exact layer details, training configurations and proprietary dataset construction procedures from the public paper for commercial and adversarial security reasons.
