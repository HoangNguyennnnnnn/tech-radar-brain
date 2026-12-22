---
type: note
tags: [type/radar, domain/tech, radar-kind/thông-tin, radar-detail]
updated: 2026-12-22
status: draft
source_count: 1
---

# Thuật toán FEED định lượng mô hình MoE không cần dữ liệu ngoài — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Thuật toán FEED định lượng mô hình MoE không cần dữ liệu ngoài]] · 1 nguồn · 🗓 2026-12-22

## Tổng hợp đầy đủ

Thuật toán FEED mang lại bước đột phá trong việc nén (định lượng) các mô hình Chuyên gia kết hợp (MoE). Các phương pháp nén cũ như GPTQ cần dữ liệu thực tế để hiệu chỉnh, nhưng bộ điều hướng của MoE thường chia dữ liệu không đều khiến nhiều Chuyên gia bị thiếu dữ liệu để tính toán thông số nén. FEED giải quyết triệt để bằng cách dùng chính trọng số của bộ điều hướng để tự tổng hợp ra các token hiệu chỉnh chuẩn xác. Phương pháp này giúp mô hình MoE sau khi nén 3-bit (W3) vẫn giữ được độ chính xác cao ngay cả khi gặp dữ liệu hoàn toàn mới.

---

## Nguồn (1)
- [[2026-12-22_radar_No_Expert_Left_Behind_Calibrat|No Expert Left Behind: Calibrating MoE Quantization from the Router Itself]] · [link](https://arxiv.org/abs/2612.29854) · 📅 Mon, 21 Dec 2026 00:00:00 -0500
