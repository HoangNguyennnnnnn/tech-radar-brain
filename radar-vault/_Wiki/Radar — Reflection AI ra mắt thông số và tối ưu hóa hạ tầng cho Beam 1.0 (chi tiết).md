---
type: note
tags: [type/radar, domain/tech, radar-kind/thông-tin, radar-detail]
updated: 2026-12-29
status: draft
source_count: 1
---

# Reflection AI ra mắt thông số và tối ưu hóa hạ tầng cho Beam 1.0 — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Reflection AI ra mắt thông số và tối ưu hóa hạ tầng cho Beam 1.0]] · 1 nguồn · 🗓 2026-12-29

## Tổng hợp đầy đủ

Reflection AI đã công bố báo cáo kỹ thuật chi tiết về mô hình Beam 1.0 – kiến trúc được thiết kế tối ưu cho các tác vụ lập trình, suy luận và agent. Mô hình có quy mô 501,3 tỷ tham số nhưng chỉ kích hoạt 23,4 tỷ tham số cho mỗi lượt xử lý. Ở định dạng gốc BF16, mô hình yêu cầu 934 GiB bộ nhớ và cần tới 8 GPU Nvidia B300 để chạy ngữ cảnh 1 triệu token.

Bằng việc áp dụng phương pháp lượng hóa (quantization), dung lượng của mô hình giảm xuống 469 GiB với định dạng FP8 và còn 274 GiB với định dạng NVFP4, giúp mô hình chạy gọn gàng trên hệ thống 4 GPU B300. Điểm số benchmark trên 22 bài kiểm tra cho thấy NVFP4 duy trì được 98,98% năng lực của bản gốc BF16 nhưng mang lại hiệu năng vượt trội: tốc độ suy luận tăng từ 1,89 đến 3,03 lần, tốc độ xử lý người dùng trong tác vụ agent tăng từ 32 lên 50 token/giây, đồng thời giảm thời gian phản hồi token đầu tiên (TTFT) từ 688ms xuống 462ms.

---

## Nguồn (1)
- [[2026-12-29_radar_Reflection_AI_details_Beam_10_|Reflection AI details Beam 1.0 inference gains and serving trade‑offs]] · [link](https://digestai.news/story/reflection-ai-details-beam-1-0-inference-gains-and-serving-tradeoffs?utm_source=rss) · 📅 Mon, 28 Dec 2026 17:42:05 GMT
