---
type: rss-capture
created: 2026-12-16
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.19555
published: "Tue, 15 Dec 2026 00:00:00 -0500"
---

# A Multi-Agent Prover-Verifier Framework for Root Cause Analysis in Semiconductor Manufacturing

> Nguồn: https://arxiv.org/abs/2612.19555 · 📅 Tue, 15 Dec 2026 00:00:00 -0500

arXiv:2612.19555v1 Announce Type: new 
Abstract: Root Cause Analysis (RCA) in semiconductor manufacturing is a time-critical process: engineers must trace a downstream yield or metrology excursion back to the upstream tool and sensor that caused it, across many process steps and large volumes of equipment telemetry. Single-pass Large Language Models (LLMs) can reason over such data, but they are prone to logical hallucinations during multi-step reasoning, degrade when long telemetry fills their context, and cannot verify their own conclusions.
This paper introduces a Multi-Agent Prover-Verifier Framework for automated RCA, inspired by interactive proof systems and built with the Google Agent Development Kit (ADK). A Prover agent formulates a root-cause hypothesis from equipment telemetry and checks it with code it generates and executes. An independent Verifier agent re-tests the hypothesis against the raw telemetry with deterministic statistical tools (ANOVA, control charts, correlation analysis and chi-square tests) and classifies it as Accept, Reject or Challenge, returning challenged hypotheses to the Prover for refinement. We evaluate the framework on a synthetic benchmark of 1,000 lots (182 with an injected root cause) across seven process steps and 55 equipment sensors. With Gemini 3.1 Pro as both Prover and Verifier, the framework is correct on 99.2% of the 1,000 cases for the tool and 98.9% for the sensor, with no false alarms on the 818 nominal lots. In the 182 cases with an injected root cause, it identifies the faulty tool in 95.6% and the faulty sensor in 94.0%, compared with 94.5% and 87.9% for the same model as a single-pass baseline. Gemini 3.5 Flash reaches 94.0% and 70.9% (single-pass: 91.8% and 56.6%), and Gemma 4 reaches 61.5% and 51.6% (single-pass: 41.8% and 38.5%). Every conclusion is recorded with the Verifier's test outputs, giving process engineers an auditable trail to review before acting.
