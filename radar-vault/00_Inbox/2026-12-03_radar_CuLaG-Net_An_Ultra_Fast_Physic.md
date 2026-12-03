---
type: rss-capture
created: 2026-12-03
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.02816
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# CuLaG-Net: An Ultra Fast, Physically Grounded Network for Joint Curb, Lane, and Ground Detection from LiDAR

> Nguồn: https://arxiv.org/abs/2612.02816 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2612.02816v1 Announce Type: new 
Abstract: We present CuLaG-Net, a single network that detects curbs, lane markings, and drivable ground jointly from one LiDAR scan in a single forward pass. The three tasks are usually solved in isolation, each with a specialized network, yet they describe one interdependent physical configuration. We observe that the local evidence distinguishing these structures is a physical signal expressed across the azimuth direction, recoverable by a one-dimensional operator running along the orthogonal axis, provided the cross-azimuth structure is supplied as explicit gradient inputs. This motivates an asymmetric two-stage design: a decoder-less 1D encoder that extracts most of the discriminative signal from each line independently, followed by a compact refiner that reintroduces coarse cross-line context to group local candidates into coherent structures. On public benchmarks, CuLaG-Net matches or exceeds specialized single-task baselines on each task, reaching lane F1 0.8854 on K-Lane, curb F1 0.8358 on 3D-Curb, and road IoU 0.961 on SemanticKITTI, while running at 1.65~ms per frame when predicting all three outputs jointly on our own higher resolution dataset, a small fraction of the cost of running three separate networks. Controlled experiments that degrade the two sampling axes independently show that each structure's robustness to coarser resolution is governed by its physical scale and continuity, not by the architecture. This is evidence for the broader principle the design embodies: that the right operator for a detection task can be read off from the physical signature of the structure being detected, its characteristic scale and orientation.
