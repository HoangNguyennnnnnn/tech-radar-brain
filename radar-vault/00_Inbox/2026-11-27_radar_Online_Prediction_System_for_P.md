---
type: rss-capture
created: 2026-11-27
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2611.33332
published: "Thu, 26 Nov 2026 00:00:00 -0500"
---

# Online Prediction System for Proactive Autoscaling

> Nguồn: https://arxiv.org/abs/2611.33332 · 📅 Thu, 26 Nov 2026 00:00:00 -0500

arXiv:2611.33332v1 Announce Type: new 
Abstract: We present an online learning system for short-term time series forecasting that enables proactive autoscaling in large-scale distributed systems. Unlike traditional forecasting methods that focus on modeling seasonality and long-term trends, the system targets high-accuracy, low-latency predictions for immediate future intervals for dynamic resource management in internet-scale infrastructures. The system employs a two-stage architecture: a seasonality decomposition stage followed by a residual correction stage using lightweight linear models with engineered features. By retraining models on-the-fly for every prediction cycle, the online prediction system continuously adapts to changing demand patterns without requiring persistent model storage or feature drift monitoring. Deployed across many heterogeneous services, the system processes over 900K predictions per hour; in an offline evaluation on production traffic, its STL-based configuration reduces prediction error (MAPE) by 18.6\% relative to the previous production model. In production, the system has saved an estimated 118K servers daily.
