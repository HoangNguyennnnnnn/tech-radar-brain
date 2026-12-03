---
type: rss-capture
created: 2026-12-03
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.02810
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# Track-It: An Open-Source Toolkit for Synchronized Multimodal Data Collection, Annotation, and Face Anonymization

> Nguồn: https://arxiv.org/abs/2612.02810 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2612.02810v1 Announce Type: new 
Abstract: This work presents Track-It, an open source toolkit for building high-quality multimodal datasets for Human Activity Recognition (HAR). Unlike prior work, which mostly releases only the collected dataset or a lightweight pre-processing script, the proposed toolkit integrates, in a single pipeline, a smartphone-based data acquisition application, a server-side backend for data synchronization, validation and processing, a face-masking anonymization application, a data labeling, and a visualization interface. To synchronize recordings across devices, the server provides a common time reference, and the acquisition app estimates each device's clock offset from that reference and applies it to the recorded timestamps. The toolkit has been used in a collection validation session with six smartphones, five recording accelerometer, linear accelerometer, and gyroscope data and one dedicated to video, producing 45 sensor channels at sampling rates of 10 and 100 Hz. Experiments with five synchronized smartphones show that inter-device lag, i.e., the offset with which the same movement appears in the recordings of different devices, remains below half a sampling period, with the largest absolute mean inter-device lag of 3.75 ms and no relative drift between devices throughout the collection. The face anonymization solution combines automatic computer-vision detection with human auditing, reaching 94.59% masking coverage at the automatic stage and improving with manual auditing to full agreement, evaluated on 25 annotated videos. These results demonstrate temporal consistency, data quality, and scalability, with an annotation pipeline enabling precise activity labeling on synchronized sensor signals and video.
