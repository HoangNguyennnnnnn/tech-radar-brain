---
type: concept
tags:
- type/concept
sources:
- 2026-10-04_arxiv_260803244_UniNav_A_Unified_World-Action_
updated: '2026-12-06'
status: draft
source_count: 1
summary: "UniNav-Full là phiên bản đầy đủ của UniNav sinh đồng thời quan sát tương lai và quỹ đạo waypoint để dự đoán hình ảnh lập kế hoạch."
aliases: ["UniNav Full", "Phiên bản đầy đủ của UniNav", "UniNav Full Version"]
---

# UniNav-Full

Phiên bản đầy đủ của [[UniNav]] thực hiện sinh đồng thời quan sát tương lai và quỹ đạo waypoint nhằm cung cấp khả năng dự đoán hình ảnh trực quan cho lập kế hoạch.

## Cơ chế hoạt động
UniNav-Full được thiết kế để sinh đồng thời quan sát tương lai (future observations) và quỹ đạo waypoint (waypoint trajectories), từ đó mang lại cái nhìn trực quan về tương lai và cung cấp khả năng dự đoán hình ảnh phục vụ cho việc lập kế hoạch.

Về mặt kỹ thuật, UniNav-Full thực hiện quá trình khử nhiễu (denoising) đồng thời cho ba thành phần chính:
- Future-video latents.
- [[Waypoint tokens]] (quỹ đạo waypoint).
- [[Geometry-aware camera tokens]].

## Hiệu suất thực nghiệm
Hiệu suất của UniNav-Full được đánh giá trên GPU NVIDIA RTX 4090, với sự khác biệt về độ chính xác và độ trễ tùy theo số lần đánh giá hàm (NFE - Number of Function Evaluations) trong quá trình denoising:

| Cấu hình (Denoising steps) | ATE | RPE | Độ trễ (Latency) | NFE |
| :--- | :--- | :--- | :--- | :--- |
| 1 step | 0.312 | 0.121 | 0.192 giây | 1 |
| 20 steps | 0.299 | 0.097 | 3.353 giây | 20 |

## Liên quan
- [[World-Action Models]]
- [[Unified Flow-Matching Objective]]