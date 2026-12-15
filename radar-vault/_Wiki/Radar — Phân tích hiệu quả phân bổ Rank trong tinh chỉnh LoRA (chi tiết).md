---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-12-15
status: draft
source_count: 1
---

# Phân tích hiệu quả phân bổ Rank trong tinh chỉnh LoRA — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Phân tích hiệu quả phân bổ Rank trong tinh chỉnh LoRA]] · 1 nguồn · 🗓 2026-12-15

## Tổng hợp đầy đủ

Nhiều nghiên cứu gần đây cố gắng thiết kế thuật toán động để chia nhỏ ngân sách rank cho các lớp "quan trọng" trong LoRA. Tuy nhiên, thử nghiệm kiểm soát chặt chẽ này chỉ ra rằng các chỉ số đo tầm quan trọng (như gradient norm hay entropy) thường phân loại lớp đơn thuần theo độ sâu một cách trái ngược nhau. Trong điều kiện thử nghiệm thực tế, việc giữ rank cố định đồng đều trên toàn bộ các lớp vừa đơn giản vừa mang lại độ chính xác cao hơn hẳn các phương pháp phân bổ động.

---

## Nguồn (1)
- [[2026-12-15_radar_LoRA_Rank_Allocation_from_a_Se|LoRA Rank Allocation from a Searched Mixture of Three Layer Signals Gives No Gain over Uniform Rank: A Controlled Study]] · [link](https://arxiv.org/abs/2612.18087) · 📅 Mon, 14 Dec 2026 00:00:00 -0500
