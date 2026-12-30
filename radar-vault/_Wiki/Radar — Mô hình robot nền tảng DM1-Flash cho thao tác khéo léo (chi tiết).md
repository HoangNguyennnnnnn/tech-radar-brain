---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-12-30
status: draft
source_count: 1
---

# Mô hình robot nền tảng DM1-Flash cho thao tác khéo léo — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Mô hình robot nền tảng DM1-Flash cho thao tác khéo léo]] · 1 nguồn · 🗓 2026-12-30

## Tổng hợp đầy đủ

Các nhà nghiên cứu giới thiệu DM1-Flash, mô hình nền tảng dành cho robot có dung lượng 5 tỷ tham số (5B), kết hợp khả năng lập luận logic cao cấp với kỹ năng điều khiển động cơ chính xác. Mô hình hợp nhất việc nhận dạng văn bản, suy luận logic, lập kế hoạch tác vụ với khả năng sửa lỗi vòng lặp đóng (closed-loop error correction). DM1-Flash được huấn luyện trên hơn 1 triệu giờ dữ liệu thực thể (embodied data) kết hợp dữ liệu đa mô thức, sử dụng biểu diễn hành động thống nhất trên nhiều dạng hình thể robot khác nhau.

Qua thử nghiệm thực tế trên 178 tác vụ thao tác khéo léo, DM1-Flash đạt tỷ lệ thành công zero-shot 62,92%, vượt trội so với các mô hình DM0.5 (24,16%) hay Skydive (34,27%), đồng thời tiến gần tới mức của GPT-6.3 Astra (74,16%). Về tốc độ, DM1-Flash hoàn thành nhiệm vụ trung bình trong 64 giây, nhanh hơn đáng kể so với GPT-6.3 Astra. Mô hình cũng thể hiện sự vượt trội khi tinh chỉnh cho các robot dạng người (humanoid) di động mà không cần tinh chỉnh riêng cho từng benchmark.

---

## Nguồn (1)
- [[2026-12-30_radar_DM1-Flash_Towards_Dexterous_In|DM1-Flash: Towards Dexterous Intelligence]] · [link](https://arxiv.org/abs/2612.44337) · 📅 Tue, 29 Dec 2026 00:00:00 -0500
