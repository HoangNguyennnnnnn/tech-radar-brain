---
type: note
tags: [type/radar, domain/tech, radar-kind/xu-hướng, radar-detail]
updated: 2027-01-01
status: draft
source_count: 8
---

# Điều khiển Robot và Mô phỏng Hành động trong Robot Học — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Điều khiển Robot và Mô phỏng Hành động trong Robot Học]] · 8 nguồn · 🗓 2027-01-01

## Tổng hợp đầy đủ

Lĩnh vực điều khiển robot ghi nhận bước tiến lớn trong việc giải quyết bài toán thời gian thực và khả năng tổng quát hoá không gian. Mô hình WoRV-0 (9B) giải quyết khả năng ghi nhớ và suy luận bằng hành động text-based "Adaptive Keypose", đạt 93.1% thành công trên RoboMME chỉ với 401 giờ GPU H200 huấn luyện mô phỏng. Khung làm việc Second Nature giới thiệu mô hình kép: "thói quen" (không cần suy luận chuỗi) giúp tăng tốc 15 lần thời gian thực thi, và chỉ kích hoạt chế độ "suy luận sâu" khi hệ thống giám sát phát hiện dấu hiệu thất bại.

Về mặt dữ liệu và chuyển giao tri thức, WeaveWAM (~31B) và Paidex pre-train trên 200.000+ giờ dữ liệu video con người kết hợp nhãn mô tả tương tác dày đặc (Dense Interaction Captions), cho phép dự đoán hành động khéo léo đa bàn tay. Phương pháp CKT-WAM giúp chuyển giao tri thức giữa các mô hình World Action Model khác cấu trúc thông qua không gian nhúng văn bản với chỉ 1.17% tham số huấn luyện bổ sung. Khung GenPHRI và CGPL lần lượt giải quyết việc tự động khởi tạo ngữ cảnh tương tác người-robot bằng VLM và cất cánh tri thức từ agent viết code sang policy mạng nơ-ron truyền thống.

---

## Nguồn (8)
- [[2027-01-01_radar_WoRV-0_Native_Robot_Control_wi|WoRV-0: Native Robot Control with Memory and Reasoning from Simulated Demonstrations]] · [link](https://arxiv.org/abs/2612.47164) · 📅 2026-12-31T00:00:00.000Z
- [[2027-01-01_radar_Second_Nature_Consolidating_Ex|Second Nature: Consolidating Experience and Reasoning into the Habits of a Robot-Use Agent]] · [link](https://arxiv.org/abs/2612.47702) · 📅 Thu, 31 Dec 2026 00:00:00 -0500
- [[2027-01-01_radar_GRAM_Geometric_Relational_Acti|GRAM: Geometric Relational Action Model for Robotic Manipulation]] · [link](https://arxiv.org/abs/2612.40603) · 📅 2026-12-30T00:00:00.000Z
- [[2027-01-01_radar_CKT-WAM_Parameter-Efficient_Co|CKT-WAM: Parameter-Efficient Context Knowledge Transfer Between World Action Models]] · [link](https://arxiv.org/abs/2605.06247) · 📅 Thu, 31 Dec 2026 00:00:00 -0500
- [[2026-12-31_radar_GenPHRI_Agentic_Generative_Sim|GenPHRI: Agentic Generative Simulation for Physical Human-Robot Interaction]] · [link](https://arxiv.org/abs/2604.08664) · 📅 Wed, 30 Dec 2026 00:00:00 -0500
- [[2026-12-31_radar_Code-Guided_Policy_Learning|Code-Guided Policy Learning]] · [link](https://arxiv.org/abs/2612.46251) · 📅 Wed, 30 Dec 2026 00:00:00 -0500
- [[2027-01-01_radar_Paidex_Dense_Interaction_Capti|Paidex: Dense Interaction Caption is All You Need]] · [link](https://arxiv.org/abs/2612.44304) · 📅 2026-12-31T00:00:00.000Z
- [[2027-01-01_radar_WeaveWAM_Weaving_Public_Human_|WeaveWAM: Weaving Public Human and Robotic Data into a Causal World Action Model]] · [link](https://arxiv.org/abs/2612.48085) · 📅 2026-12-31T00:00:00.000Z
