---
type: rss-capture
created: 2026-12-15
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.17853
published: "Mon, 14 Dec 2026 00:00:00 -0500"
---

# CaliDoc: Calibrated Field-Level Risk and Annotation Auditing for Document Information Extraction

> Nguồn: https://arxiv.org/abs/2612.17853 · 📅 Mon, 14 Dec 2026 00:00:00 -0500

arXiv:2612.17853v1 Announce Type: new 
Abstract: Conformal prediction for document information extraction is typically evaluated at the token or representative-token level. We show that such proxy-level guarantees can hide failures at the level of complete fields consumed by downstream applications: on SROIE, a LayoutLMv3-Large tagger achieves nominal token coverage at a 90% target, yet not a single complete field span is fully covered, because marginal calibration is dominated by the majority background class. We introduce CaliDoc, a calibration-and-audit framework that makes the complete field--not the token--the unit of reliability. Treating documents as exchangeable units, CaliDoc applies conformal risk control to max-token span scores at the complete-field level, bounding the expected fraction of missed fields per document. Without retraining the extractor, it improves full-span coverage and reduces span-level CovGap, at a prediction-set cost that varies across datasets. The same calibration doubles as an annotation audit: a boundary-escape test--with a conditional-randomization null, Holm familywise-error control, and document-blocked bootstrap corroboration--asks whether field escapes concentrate near boundaries, localizes annotation defects, and confirms their repair through independent re-alignment. Controlled corruption experiments characterize its detection behavior and its blind spot on short fields.
