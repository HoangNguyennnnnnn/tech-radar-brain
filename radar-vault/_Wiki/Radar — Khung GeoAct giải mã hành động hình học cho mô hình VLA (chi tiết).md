---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
updated: '2026-12-12'
status: draft
source_count: 1
---

# Khung GeoAct giải mã hành động hình học cho mô hình VLA — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Khung GeoAct giải mã hành động hình học cho mô hình VLA]] · 1 nguồn · 🗓 2026-12-12

## Tổng hợp đầy đủ

Các mô hình VLA truyền thống thường bắt các lớp suy luận hành động phải tự học ngầm cách chuyển đổi từ hình ảnh sang tọa độ di chuyển của robot, dẫn đến việc robot lúng túng khi vị trí vật thể bị thay đổi so với dữ liệu demo. Khung GeoAct giải quyết bằng cách tách minh thị hai bước: đầu tiên xác định vật thể mục tiêu làm mốc tham chiếu (TTS), sau đó tính toán hướng và độ lớn chuyển động của tay gắp tương quan với mốc đó (GAD). Việc mã hóa hành động theo hình học tương đối giúp robot dễ dàng bám đuổi và thao tác chính xác kể cả khi vật thể bị dịch chuyển trong lúc đang chạy.

## Nguồn (1)
- [[2026-12-10_radar_GeoAct_Explicit_Geometric_Acti|GeoAct: Explicit Geometric Action Decoding for Vision-Language-Action Models]] · [link](https://arxiv.org/abs/2612.14599) · 📅 Thu, 10 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Mô hình Vision-Language-Action và cơ chế bộ nhớ]]