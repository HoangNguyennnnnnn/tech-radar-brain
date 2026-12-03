---
type: note
tags: [type/radar, domain/tech, radar-kind/xu-hướng, radar-summary]
aliases: ["looped transformer", "recurrent depth", "GLM-5.4", "Inkling 2 Mini", "speculative decoding"]
updated: 2026-12-03
status: draft
source_count: 5
---

# Mô hình looped và recurrent-depth — lặp lớp để suy luận nhiều hơn mỗi token

> 📈 Xu hướng · 5 nguồn · 🗓 🆕 Mới 2026-12-03

## Điểm chính

- Ra mắt sản phẩm: Z.ai GLM-5.4 với 'loop transformer' đầu tiên của hãng, hướng tới lập trình tổng quát (1.099 điểm HN) [[2026-11-24_radar_GLM-54_Toward_generalized_codi|nguồn]]; Inkling 2 Mini chạy các lớp giữa 3 lần mỗi token, đủ nhỏ để chạy trên laptop [[2026-11-21_radar_Inkling_2_Mini|nguồn]].
- Nghiên cứu cùng tháng: looped model làm self-speculative decoding — vòng nông nháp, vòng sâu kiểm [[2026-11-28_radar_Looped_Models_are_Fast_Multi-T|nguồn]]; khởi động ấm giữa các token cho giải mã điểm bất động [[2026-11-28_radar_FlyingStart_Learned_Cross-Toke|nguồn]]; nội hoá 'sở thích' của độ sâu lặp lớn hơn [[2026-11-27_radar_Learning_from_Recurrence_Inter|nguồn]].
- Ý chung: thêm tính toán mỗi token bằng lặp lại cùng khối tham số thay vì tăng số tham số.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Mô hình looped và recurrent-depth — lặp lớp để suy luận nhiều hơn mỗi token (chi tiết)|Mô hình looped và recurrent-depth — lặp lớp để suy luận nhiều hơn mỗi token — chi tiết]]

## Nguồn (5)
- [[2026-11-28_radar_Looped_Models_are_Fast_Multi-T|Looped Models are Fast Multi-Token Predictors]] · [link](https://arxiv.org/abs/2611.33896) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-11-28_radar_FlyingStart_Learned_Cross-Toke|FlyingStart: Learned Cross-Token Warm Starts for Fixed-Point Decoding in Recurrent-Depth Language Models]] · [link](https://arxiv.org/abs/2611.34492) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Learning_from_Recurrence_Inter|Learning from Recurrence: Internalizing Depth-Induced Preferences in Looped Language Models]] · [link](https://arxiv.org/abs/2611.33468) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-24_radar_GLM-54_Toward_generalized_codi|GLM-5.4: Toward generalized coding with our first loop transformer]] · [link](https://z.ai/blog/glm-5.4) · 📅 Mon, 23 Nov 2026 10:06:43 +0000
- [[2026-11-21_radar_Inkling_2_Mini|Inkling 2 Mini]] · [link](https://thinkingmachines.ai/news/inkling-2-mini/) · 📅 Fri, 20 Nov 2026 20:12:19 +0000
