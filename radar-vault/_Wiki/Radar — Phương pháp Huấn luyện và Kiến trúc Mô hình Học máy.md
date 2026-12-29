---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-summary]
aliases: ["Basil 1B", "Angle-Scheduled Muon", "Loyal Puli 30B", "Loss of Plasticity", "SyncOrd", "Disentanglement"]
updated: 2026-12-29
status: draft
source_count: 6
---

# Phương pháp Huấn luyện và Kiến trúc Mô hình Học máy

> 🔬 Nghiên cứu · 6 nguồn · 🗓 🆕 Mới 2026-12-29

## Điểm chính

- Basil 1B là mô hình ngôn ngữ khuếch tán dạng khối (block diffusion) 1 tỷ tham số đạt hiệu quả suy luận toán/code ngang mô hình 1.7B–8B.
- Thuật toán Angle-Scheduled Muon (ASM) thay thế suy giảm bước implicitly bằng lịch trình góc chủ động dựa trên chuẩn trọng số.
- Loyal Puli 30B nén trọng số dạng tam phân (ternary) còn 6.9 GB, tăng điểm gọi công cụ từ 43 lên 64 ở các tác vụ phức tạp.
- Phân tích "Loss of Plasticity" phát hiện các neuron bị ngắt (silent units) trong mạng thần kinh không "chết" vĩnh viễn như giả thuyết cũ.
- Framework DTS sử dụng cơ chế binary mask nhiệm vụ để phân tách các đặc trưng đại diện (disentanglement) trên biểu diễn phi tuyến.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Phương pháp Huấn luyện và Kiến trúc Mô hình Học máy (chi tiết)|Phương pháp Huấn luyện và Kiến trúc Mô hình Học máy — chi tiết]]

## Nguồn (6)
- [[2026-12-23_radar_In_Sync_In_Order_Synchronized_|In Sync, In Order: Synchronized Monotone Phases for Ordinal Contrastive Learning]] · [link](https://arxiv.org/abs/2612.31693) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-15_radar_Do_Dead_Units_Stay_Dead_A_Unit|Do Dead Units Stay Dead? A Unit-Level Study of Loss of Plasticity]] · [link](https://arxiv.org/abs/2612.17786) · 📅 Mon, 14 Dec 2026 00:00:00 -0500
- [[2026-12-15_radar_Disentanglement_from_Nonlinear|Disentanglement from Nonlinear Task Sparsity]] · [link](https://arxiv.org/abs/2612.17731) · 📅 Mon, 14 Dec 2026 00:00:00 -0500
- [[2026-12-29_radar_Basil_1B_Building_a_Reasoning_|Basil 1B: Building a Reasoning Diffusion Language Model with Resource-Efficient Training]] · [link](https://arxiv.org/abs/2612.37545) · 📅 2026-12-28T00:00:00.000Z
- [[2026-12-29_radar_Angle-Scheduled_Muon_Replacing|Angle-Scheduled Muon: Replacing Implicit Step Decay with an Explicit Schedule]] · [link](https://arxiv.org/abs/2612.34357) · 📅 2026-12-28T00:00:00.000Z
- [[2026-12-29_radar_LoyalAILoyal-Puli-30B_model_te|LoyalAI/Loyal-Puli-30B — model text-generation đang nổi trên Hugging Face]] · [link](https://huggingface.co/LoyalAI/Loyal-Puli-30B) · 📅 2026-12-22T23:06:44.000Z
