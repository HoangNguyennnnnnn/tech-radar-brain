---
type: note
tags: [type/radar, domain/tech, radar-kind/xu-hướng, radar-detail]
updated: 2026-12-03
status: draft
source_count: 5
---

# Mô hình looped và recurrent-depth — lặp lớp để suy luận nhiều hơn mỗi token — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Mô hình looped và recurrent-depth — lặp lớp để suy luận nhiều hơn mỗi token]] · 5 nguồn · 🗓 2026-12-03

## Tổng hợp đầy đủ

Hai mô hình thương mại và ba bài arXiv trong cùng tháng về kiến trúc lặp lớp.

- Mô hình 'looped' là bộ dự đoán đa token nhanh: đổi số vòng lặp để vòng nông làm nháp, vòng sâu kiểm tra (self-speculative decoding) mà không thêm tham số. [[2026-11-28_radar_Looped_Models_are_Fast_Multi-T|nguồn]]
- FlyingStart: khởi động ấm học được giữa các token cho giải mã điểm bất động ở mô hình recurrent-depth — hiện mỗi token bắt đầu từ nhiễu và trả trọn chi phí hội tụ. [[2026-11-28_radar_FlyingStart_Learned_Cross-Toke|nguồn]]
- Học từ đệ quy: mô hình ngôn ngữ looped nội hoá 'sở thích' của độ sâu lặp lớn hơn vào khối dùng chung. [[2026-11-27_radar_Learning_from_Recurrence_Inter|nguồn]]
- Z.ai ra GLM-5.4, hướng tới lập trình tổng quát với 'loop transformer' đầu tiên của hãng (1.099 điểm HN). [[2026-11-24_radar_GLM-54_Toward_generalized_codi|nguồn]]
- Inkling 2 Mini: mô hình nhỏ chạy được trên laptop, kiến trúc looped transformer — chạy các lớp giữa 3 lần cho mỗi token để suy luận nhiều hơn với ít token hơn; có trên Tinker và Hugging Face. [[2026-11-21_radar_Inkling_2_Mini|nguồn]]

## Nguồn (5)
- [[2026-11-28_radar_Looped_Models_are_Fast_Multi-T|Looped Models are Fast Multi-Token Predictors]] · [link](https://arxiv.org/abs/2611.33896) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-11-28_radar_FlyingStart_Learned_Cross-Toke|FlyingStart: Learned Cross-Token Warm Starts for Fixed-Point Decoding in Recurrent-Depth Language Models]] · [link](https://arxiv.org/abs/2611.34492) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Learning_from_Recurrence_Inter|Learning from Recurrence: Internalizing Depth-Induced Preferences in Looped Language Models]] · [link](https://arxiv.org/abs/2611.33468) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-24_radar_GLM-54_Toward_generalized_codi|GLM-5.4: Toward generalized coding with our first loop transformer]] · [link](https://z.ai/blog/glm-5.4) · 📅 Mon, 23 Nov 2026 10:06:43 +0000
- [[2026-11-21_radar_Inkling_2_Mini|Inkling 2 Mini]] · [link](https://thinkingmachines.ai/news/inkling-2-mini/) · 📅 Fri, 20 Nov 2026 20:12:19 +0000
