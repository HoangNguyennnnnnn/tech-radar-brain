---
type: note
aliases:
- looped transformer
- recurrent depth
- GLM-5.4
- Inkling 2 Mini
- speculative decoding
- DLA
- Recurloop
- Looped-DiT
- Ouro
source_count: 8
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-summary
updated: '2026-12-26'
---

# Mô hình looped và recurrent-depth — lặp lớp để suy luận nhiều hơn mỗi token

> 📈 Xu hướng · 8 nguồn · 🗓 🔄 Cập nhật 2026-12-04

## Điểm chính

- Ra mắt sản phẩm: Z.ai GLM-5.4 với 'loop transformer' đầu tiên của hãng, hướng tới lập trình tổng quát (1.099 điểm HN) [[2026-11-24_radar_GLM-54_Toward_generalized_codi|nguồn]]; [[Radar — Chạy LLM cục bộ — lượng tử ≤3-bit, MoE trên SSD, llama.cpp cho AMD|Inkling 2 Mini]] chạy các lớp giữa 3 lần mỗi token, đủ nhỏ để chạy trên laptop [[2026-11-21_radar_Inkling_2_Mini|nguồn]].
- Nghiên cứu cùng tháng: looped model làm self-speculative decoding — vòng nông nháp, vòng sâu kiểm [[2026-11-28_radar_Looped_Models_are_Fast_Multi-T|nguồn]]; khởi động ấm giữa các token cho giải mã điểm bất động [[2026-11-28_radar_FlyingStart_Learned_Cross-Toke|nguồn]]; nội hoá 'sở thích' của độ sâu lặp lớn hơn [[2026-11-27_radar_Learning_from_Recurrence_Inter|nguồn]].
- Ý chung: thêm tính toán mỗi token bằng lặp lại cùng khối tham số thay vì tăng số tham số.
- Nén bộ nhớ KV giữa các vòng lặp (DLA) [[2026-12-03_radar_DLA_Decomposed_Latent_Attentio|nguồn]]; chồng chập tính toán theo cả chiều sâu và chiều token (Recurloop [[Radar — Lý thuyết, Tiền huấn luyện & Cơ chế Hoạt động của LLM|Transformer]]) [[2026-12-03_radar_Recurloop_Transformer_Superpos|nguồn]].
- [[Radar — Hạ tầng huấn luyện — dự đoán thời gian job, nút cổ chai rollout RL|Fine-tune]] theo phần thưởng ở độ sâu nông vẫn cải thiện tính toán sâu của mô hình lặp lớp [[2026-12-03_radar_Shallow_Training_Deep_Gains_Sc|nguồn]].

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Mô hình looped và recurrent-depth — lặp lớp để suy luận nhiều hơn mỗi token (chi tiết)|Mô hình looped và recurrent-depth — lặp lớp để suy luận nhiều hơn mỗi token — chi tiết]]

## Nguồn (8)
- [[2026-12-03_radar_DLA_Decomposed_Latent_Attentio|DLA: Decomposed Latent Attention for Looped Language Models]] · [link](https://arxiv.org/abs/2612.02990) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_Recurloop_Transformer_Superpos|Recurloop Transformer: Superposition Across Depth and Tokens]] · [link](https://arxiv.org/abs/2612.03907) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_Shallow_Training_Deep_Gains_Sc|Shallow Training, Deep Gains: Scaling Reward Fine-Tuning Across Depths in Looped Models]] · [link](https://arxiv.org/abs/2612.03067) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-11-28_radar_Looped_Models_are_Fast_Multi-T|Looped Models are Fast Multi-Token Predictors]] · [link](https://arxiv.org/abs/2611.33896) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-11-28_radar_FlyingStart_Learned_Cross-Toke|FlyingStart: Learned Cross-Token Warm Starts for Fixed-Point Decoding in Recurrent-Depth Language Models]] · [link](https://arxiv.org/abs/2611.34492) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Learning_from_Recurrence_Inter|Learning from Recurrence: Internalizing Depth-Induced Preferences in Looped Language Models]] · [link](https://arxiv.org/abs/2611.33468) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-24_radar_GLM-54_Toward_generalized_codi|GLM-5.4: Toward generalized coding with our first loop transformer]] · [link](https://z.ai/blog/glm-5.4) · 📅 Mon, 23 Nov 2026 10:06:43 +0000
- [[2026-11-21_radar_Inkling_2_Mini|Inkling 2 Mini]] · [link](https://thinkingmachines.ai/news/inkling-2-mini/) · 📅 Fri, 20 Nov 2026 20:12:19 +0000

## Liên quan
- [[Radar — Tin tức Sản phẩm và Hệ sinh thái]]
- [[Radar — Tối ưu hóa kiến trúc và tăng tốc suy luận cho mô hình lớn]]