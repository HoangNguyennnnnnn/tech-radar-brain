---
type: concept
tags:
- type/note
- project/ercf
updated: '2026-12-05'
status: draft
aliases: []
summary: 'Bản đề xuất ERCF tiếng Anh (~450 từ, kế hoạch 7 ngày, đã duyệt): bài toán,
  kiến trúc hai nhánh ROI Align + cross-attention điều kiện hoá theo context + geometric
  injection, dataset MPIIFaceGaze/Columbia Gaze, ablation và lịch làm.'
---

# ERCF v2 — Planning Report

> Bản tiếng Anh (~450 từ), phù hợp quy định 7 ngày/người. Đã được duyệt.

## Problem & Motivation

[[Appearance-Based Gaze Estimation|Appearance-based gaze estimation]] aims to predict a person's 3D gaze direction from a single face image. This task is fundamental to applications such as driver attention monitoring, human-computer interaction, and assistive technology. Current CNN-based methods typically process the full face through a deep network, which captures head pose well but loses fine-grained eye detail as spatial resolution shrinks at deeper layers. Alternatively, methods that crop the eye region preserve pupil detail but lose the spatial relationship between the eyes and the face.

We propose ERCF (Eye-ROI Context Fusion), a dual-branch architecture that uses ROI Align to extract high-resolution eye features from early CNN layers while retaining a global face context vector from deeper layers. Our key contribution is a context-conditioned cross-[[Attention Mechanism|attention mechanism]] where the global face context guides the extraction of eye features, combined with a geometric injection module that re-injects the bounding-box coordinates of each eye into the attention query, compensating for the spatial information lost during ROI cropping. We expect to achieve angular errors competitive with full-face baselines (~4 degrees) while demonstrating clear ablation evidence that each module contributes meaningfully.

## Datasets

- MPIIFaceGaze: 45,000 images from 15 subjects with 3D gaze labels. Standard leave-one-person-out protocol. 3 folds for ablation, optionally all 15 for final model.
- Columbia Gaze Data Set: 5,880 high-resolution images from 56 subjects with 5 head poses x 21 gaze directions. Cross-dataset generalization evaluation.

## Available Code

Built entirely on PyTorch and torchvision.ops.roi_align. No external gaze estimation codebase used. Eye bounding boxes obtained via OpenCV template matching. All model components (attention, geometric MLP, gaze head) implemented from scratch.

## Relevant Papers

1. Zhang et al., "Full-Face Appearance-Based Gaze Estimation," CVPR-W 2017
2. Cheng et al., "[[GazeTR|Gaze Estimation Using Transformer]] (GazeTR)," ICPR 2022
3. Abdelrahman et al., "[[L2CS-Net]]," 2023
4. He et al., "Deep Residual Learning (ResNet)," CVPR 2016

## Evaluation

Mean angular error (degrees). Structured ablation: global-only -> +ROI mean pool -> +attention -> +context conditioning -> +geometric injection.

## Time Plan (7 days)

- Day 1-2: Literature review, data pipeline setup, baseline verification
- Day 3-5: Implement ERCF modules, ablation 3 folds MPIIFaceGaze, eval Columbia Gaze
- Day 6-7: Analysis, visualizations, report, poster

Feasibility: MPIIFaceGaze preprocessed (224x224), ResNet-18 trains 1 fold in ~40 min on GPU, full ablation (5 configs x 3 folds) ~10 hours total.

## Liên quan

- [[ERCF v2 — Self-Localized Geometry-Conditioned Gaze Refinement]]
- [[ERCF (Eye-ROI Context Fusion)]]