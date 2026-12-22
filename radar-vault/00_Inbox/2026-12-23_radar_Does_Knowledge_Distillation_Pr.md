---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.31878
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# Does Knowledge Distillation Preserve Explanation Faithfulness? A Capacity-Controlled Deletion-Based Audit on Two Intrusion-Detection Datasets

> Nguồn: https://arxiv.org/abs/2612.31878 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.31878v1 Announce Type: new 
Abstract: Knowledge distillation compresses a large teacher model into a small student, and a recent line of work claims the distilled student "retains the key feature attributions" of the teacher, usually shown only by SHAP ranking agreement rather than by whether the student's explanation is faithful to the student's own decisions. We test the stronger property with a deletion-based faithfulness test run independently on three models: a teacher, its distilled student, and a capacity-matched control of the student's exact size trained on hard labels with no distillation. The control separates the effect of distillation from the effect of the student simply being smaller. The test removes each model's own top-ranked features and measures its own log-odds drop, so a confident model is not mechanically pinned to zero. On two real intrusion-detection datasets (N-BaIoT, about 856k pooled rows; CIC-IDS2023, about 500k sampled rows), with 3,000 real attack instances each and paired Wilcoxon tests, the naive teacher-vs-student comparison is unreliable: the student is more faithful on N-BaIoT but the teacher is more faithful on CIC-IDS2023, a direct contradiction. The capacity-matched comparison is consistent: the distilled student is significantly more faithful than the equal-size non-distilled model on both datasets (1.44x higher mean logit drop, p about 1e-177; 3.08x higher, p = 1.3e-12), while the pure capacity effect flips direction between datasets. A naive teacher-vs-student faithfulness comparison is dataset-dependent and should not stand alone; once capacity is controlled, distillation has a real, replicating effect that makes the student's explanations more faithful. We also report that on CIC-IDS2023 both small models sit near the measurement floor, so that leg of the replication is significant but small in absolute terms.
