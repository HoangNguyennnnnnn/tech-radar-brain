---
type: rss-capture
created: 2026-12-04
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.03947
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# VolSDEFactor: Learning Symbolic Factors for Stochastic Volatility Forecasting

> Nguồn: https://arxiv.org/abs/2612.03947 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2612.03947v1 Announce Type: new 
Abstract: Accurate financial volatility forecasts help investors assess market risk and make informed investment decisions. While symbolic factor discovery has advanced stock return prediction, its integration with stochastic volatility modelling remains less explored. We propose VolSDEFactor, a framework that integrates symbolic factor discovery with stochastic volatility forecasting. A grammar masked policy uses a shared structure aware Transformer to generate formulas conditioned on partial expressions, retained factors, and their fitted decoder coefficients. The discovered factors parameterize a local Ornstein-Uhlenbeck process whose analytic conditional moments yield forward volatility forecasts. The policy learns from improvements in cross-sectional forecasting performance after refitting trial factor pools. Empirically, VolSDEFactor achieves the highest mean IC and ICIR and the lowest QLIKE across four Chinese equity universes compared with ten baselines, while using 97% fewer formula discovery attempts and a 60% smaller factor pool capacity compared with recent symbolic alpha discovery baselines.
