---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-detail
updated: '2026-12-15'
status: draft
source_count: 1
---

# Hiện tượng Chết Chuyên gia Thầm lặng ở MoE Thưa và giải pháp LLAL — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Hiện tượng Chết Chuyên gia Thầm lặng ở MoE Thưa và giải pháp LLAL]] · 1 nguồn · 🗓 2026-12-15

## Tổng hợp đầy đủ

"Chết chuyên gia thầm lặng" làm sụt giảm nghiêm trọng tiềm năng của các mô hình MoE lớn do các lớp chuyên gia sớm không nhận đủ tín hiệu học tập sau một cửa sổ thời gian ngắn ban đầu. Nhóm tác giả phát hiện ra rằng việc thêm một đầu dự đoán phụ (auxiliary loss) ở ngay lớp MoE đầu tiên giúp kích thích gradient truyền đều đến các chuyên gia này. Sau khi mạng đã ổn định tuyến đường học, đầu phụ này được loại bỏ hoàn toàn, giúp mô hình MoE tận dụng tối đa dung lượng của tất cả các chuyên gia.

---

## Nguồn (1)
- [[2026-12-15_radar_Starved_by_Attention_Mitigatin|Starved by Attention: Mitigating Silent Expert Death in Sparse MoEs via Transient Language-Modeling Auxiliary Loss]] · [link](https://arxiv.org/abs/2612.17604) · 📅 Mon, 14 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Định tuyến LLM bằng kích hoạt chuyên gia nội bộ MoER]]