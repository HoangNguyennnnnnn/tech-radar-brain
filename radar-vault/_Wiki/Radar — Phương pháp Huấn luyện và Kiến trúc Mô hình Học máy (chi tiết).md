---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-12-29
status: draft
source_count: 6
---

# Phương pháp Huấn luyện và Kiến trúc Mô hình Học máy — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Phương pháp Huấn luyện và Kiến trúc Mô hình Học máy]] · 6 nguồn · 🗓 2026-12-29

## Tổng hợp đầy đủ

Các tiến bộ về kiến trúc và huấn luyện học máy tối ưu hóa chi phí tính toán và hiệu năng suy luận. Basil 1B chứng minh mô hình Block Diffusion có thể đạt hiệu năng suy luận cao với lượng FLOPs chỉ $2 \times 10^{21}$, tốc độ sinh đạt 900–1,400 token/giây trên một GPU H200. Optimizer ASM cải tiến từ Muon bằng cách cố định tỷ lệ góc di chuyển của trọng số (angular step schedule), giải quyết tình trạng tăng chuẩn trọng số làm giảm hiệu quả bước cập nhật. Loyal Puli 30B tận dụng trọng số tam phân (-1, 0, +1) nén dung lượng mô hình Muse Glimmer xuống 8 lần nhưng lại tăng hiệu năng điều khiển công cụ (tool-use). Trong lý thuyết học máy, nghiên cứu về sự mất tính linh hoạt (loss of plasticity) bác bỏ giả thuyết "dead units" vĩnh viễn dưới thuật toán SGD/Adam, chỉ ra rằng 98% neuron ngắt kết nối sẽ hoạt động lại sau 10 nhiệm vụ và sự sụp đổ của mạng phụ thuộc vào cách reset đầu ra (output head). Khung SyncOrd giúp đồng bộ hóa các pha trong ordinal contrastive learning để duy trì tính đơn điệu của không gian biểu diễn.

## Nguồn (6)
- [[2026-12-23_radar_In_Sync_In_Order_Synchronized_|In Sync, In Order: Synchronized Monotone Phases for Ordinal Contrastive Learning]] · [link](https://arxiv.org/abs/2612.31693) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-15_radar_Do_Dead_Units_Stay_Dead_A_Unit|Do Dead Units Stay Dead? A Unit-Level Study of Loss of Plasticity]] · [link](https://arxiv.org/abs/2612.17786) · 📅 Mon, 14 Dec 2026 00:00:00 -0500
- [[2026-12-15_radar_Disentanglement_from_Nonlinear|Disentanglement from Nonlinear Task Sparsity]] · [link](https://arxiv.org/abs/2612.17731) · 📅 Mon, 14 Dec 2026 00:00:00 -0500
- [[2026-12-29_radar_Basil_1B_Building_a_Reasoning_|Basil 1B: Building a Reasoning Diffusion Language Model with Resource-Efficient Training]] · [link](https://arxiv.org/abs/2612.37545) · 📅 2026-12-28T00:00:00.000Z
- [[2026-12-29_radar_Angle-Scheduled_Muon_Replacing|Angle-Scheduled Muon: Replacing Implicit Step Decay with an Explicit Schedule]] · [link](https://arxiv.org/abs/2612.34357) · 📅 2026-12-28T00:00:00.000Z
- [[2026-12-29_radar_LoyalAILoyal-Puli-30B_model_te|LoyalAI/Loyal-Puli-30B — model text-generation đang nổi trên Hugging Face]] · [link](https://huggingface.co/LoyalAI/Loyal-Puli-30B) · 📅 2026-12-22T23:06:44.000Z
