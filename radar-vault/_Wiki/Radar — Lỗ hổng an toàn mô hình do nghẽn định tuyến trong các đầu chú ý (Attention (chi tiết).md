---
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-detail
type: note
updated: 2026-12-22
---

# Lỗ hổng an toàn mô hình do nghẽn định tuyến trong các đầu chú ý (Attention — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Lỗ hổng an toàn mô hình do nghẽn định tuyến trong các đầu chú ý (Attention]] · 1 nguồn · 🗓 2026-12-22

## Tổng hợp đầy đủ

Nghiên cứu phát hiện ra nguyên nhân cốt lõi khiến các hàng rào an toàn của LLM cực kỳ dễ bị lách qua (jailbreak) hoặc bị phá hủy khi tinh chỉnh. Bằng phương pháp phân tích nhân quả, tác giả chứng minh mô hình không hề "quên" cách nhận biết câu hỏi độc hại hay cách nói câu từ chối. Sự cố an toàn xảy ra là do nghẽn định tuyến: toàn bộ tín hiệu an toàn bị phụ thuộc vào một vài đầu chú ý ([[Radar — Lỗ hổng an toàn mô hình do nghẽn định tuyến trong các đầu chú ý (Attention|gate heads]]) duy nhất. Chỉ cần một biến đổi nhỏ làm sai lệch các [[Radar — Lỗ hổng an toàn mô hình do nghẽn định tuyến trong các đầu chú ý (Attention|gate heads]] này, sợi dây kết nối giữa nhận thức nguy hiểm và hành động từ chối sẽ bị đứt hoàn toàn.

---

## Nguồn (1)
- [[2026-12-22_radar_Safety_Fragility_Is_a_Routing_|Safety Fragility Is a Routing Problem: The Attention Bottleneck Between Harm Detection and Refusal]] · [link](https://arxiv.org/abs/2612.29802) · 📅 Mon, 21 Dec 2026 00:00:00 -0500