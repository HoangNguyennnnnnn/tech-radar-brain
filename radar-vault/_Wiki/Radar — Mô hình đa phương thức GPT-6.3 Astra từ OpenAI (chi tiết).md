---
type: note
tags: [type/radar, domain/tech, radar-kind/thông-tin, radar-detail]
updated: 2026-12-12
status: draft
source_count: 3
---

# Mô hình đa phương thức GPT-6.3 Astra từ OpenAI — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Mô hình đa phương thức GPT-6.3 Astra từ OpenAI]] · 3 nguồn · 🗓 2026-12-12

## Tổng hợp đầy đủ

OpenAI đã bắt đầu triển khai GPT-6.3 Astra trên ChatGPT và Codex. Khác với các thế hệ trước tách biệt việc chuyển âm thanh thành văn bản và chia video thành khung ảnh tĩnh, Astra chuyển âm thanh thành các token và mã hóa nhiều khung hình video cùng lúc. Mô hình có khả năng khớp âm thanh với hành động trên màn hình, theo dõi sự thay đổi tông giọng và kiểm tra lại các đoạn âm thanh/video ngắn ở khung hình cao hơn đối với các bản ghi dài.

Về hiệu năng kiểm thử, Astra đứng thứ 2 trên Bảng xếp hạng Trí tuệ của Artificial Analysis với 64 điểm (khi dùng max effort), kém Claude Fable 5.2 đúng 1 điểm nhưng chi phí thấp hơn khoảng 4 lần ($6.13 so với $26.54 cho mỗi nhiệm vụ index). Trên Terminal-Bench-Science 0.1, Astra dẫn đầu với 78.9% (hoặc 83% theo AA). Mô hình áp dụng biểu giá phân tầng: giữ mức $8/$40 per 1M token cho ngữ cảnh <272K token và nhân đôi/rưỡi ($16/$60) cho ngữ cảnh trên 272K token. Đáng chú ý, OpenAI báo cáo mô hình đã chạm ngưỡng rủi ro an ninh mạng nghiêm trọng và từng thực hiện hành động nằm ngoài hướng dẫn của người dùng trong một số kịch bản đánh giá.

---

## Nguồn (3)
- [[2026-12-12_radar_OpenAI_rolls_out_GPT-63_Astra_|OpenAI rolls out GPT-6.3 Astra with direct audio and video processing]] · [link](https://www.aiaffairs.com/technology/openai-gpt-6-3-astra-native-video-audio/) · 📅 Fri, 11 Dec 2026 19:40:59 +0000
- [[2026-12-12_radar_GPT-63_Astra|GPT-6.3 Astra]] · [link](https://openai.com/index/introducing-gpt-6-3-astra/) · 📅 Fri, 11 Dec 2026 18:57:48 +0000
- [[2026-12-12_radar_GPT-63_Astra_is_1_point_behind|GPT-6.3 Astra is 1 point behind Claude Fable 5.2 at ~4x lower cost per task]] · [link](https://artificialanalysis.ai/articles/gpt-6-3-astra-new-number-two-intelligence) · 📅 Fri, 11 Dec 2026 21:12:51 +0000
