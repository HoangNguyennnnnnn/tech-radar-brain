---
type: note
source_count: 8
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
updated: '2026-12-30'
---

# Mô hình looped và recurrent-depth — lặp lớp để suy luận nhiều hơn mỗi token — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Mô hình looped và recurrent-depth — lặp lớp để suy luận nhiều hơn mỗi token]] · 8 nguồn · 🗓 2026-12-04

## Tổng hợp đầy đủ

Hai mô hình thương mại và ba bài arXiv trong cùng tháng về kiến trúc lặp lớp.

- Mô hình 'looped' là bộ dự đoán đa token nhanh: đổi số vòng lặp để vòng nông làm nháp, vòng sâu kiểm tra (self-speculative decoding) mà không thêm tham số. [[2026-11-28_radar_Looped_Models_are_Fast_Multi-T|nguồn]]
- FlyingStart: khởi động ấm học được giữa các token cho giải mã điểm bất động ở mô hình recurrent-depth — hiện mỗi token bắt đầu từ nhiễu và trả trọn chi phí hội tụ. [[2026-11-28_radar_FlyingStart_Learned_Cross-Toke|nguồn]]
- Học từ đệ quy: mô hình ngôn ngữ looped nội hoá 'sở thích' của độ sâu lặp lớn hơn vào khối dùng chung. [[2026-11-27_radar_Learning_from_Recurrence_Inter|nguồn]]
- [[Radar — AI Agent tự trị tấn công hạ tầng của Hugging Face|Z.ai]] ra [[Radar — Mô hình looped và recurrent-depth — lặp lớp để suy luận nhiều hơn mỗi token|GLM-5.4]], hướng tới lập trình tổng quát với 'loop [[Radar — Lý thuyết, Tiền huấn luyện & Cơ chế Hoạt động của LLM|transformer]]' đầu tiên của hãng (1.099 điểm HN). [[2026-11-24_radar_GLM-54_Toward_generalized_codi|nguồn]]
- Inkling 2 Mini: [[Radar — Ứng dụng LLM theo ngành — IoT, nhà thông minh, logistics, công nghiệp|mô hình nhỏ]] chạy được trên laptop, kiến trúc looped transformer — chạy các lớp giữa 3 lần cho mỗi token để suy luận nhiều hơn với ít token hơn; có trên Tinker và Hugging Face. [[2026-11-21_radar_Inkling_2_Mini|nguồn]]

**🔄 Bổ sung 2026-12-04:**
3 bài arXiv (3/12) về mô hình lặp lớp: bộ nhớ, kiến trúc và hậu huấn luyện.

- [[Radar — Mô hình looped và recurrent-depth — lặp lớp để suy luận nhiều hơn mỗi token|DLA]]: nén bộ nhớ KV của mô hình ngôn ngữ lặp lớp (looped) bằng cách lưu trung bình đầy đủ giữa các vòng và nén phần chênh [[2026-12-03_radar_DLA_Decomposed_Latent_Attentio|nguồn]]
- [[Radar — Mô hình looped và recurrent-depth — lặp lớp để suy luận nhiều hơn mỗi token|Recurloop]] [[Radar — Lý thuyết, Tiền huấn luyện & Cơ chế Hoạt động của LLM|Transformer]]: chồng chập tính toán theo cả chiều sâu lẫn chiều token, tái dùng trọng số để tăng hiệu quả ở số tham số cố định [[2026-12-03_radar_Recurloop_Transformer_Superpos|nguồn]]
- [[Radar — Hạ tầng huấn luyện — dự đoán thời gian job, nút cổ chai rollout RL|Fine-tune]] theo phần thưởng cho mô hình lặp lớp ([[Radar — Mô hình looped và recurrent-depth — lặp lớp để suy luận nhiều hơn mỗi token|Looped-DiT]], [[Radar — Mô hình looped và recurrent-depth — lặp lớp để suy luận nhiều hơn mỗi token|Ouro]]...): huấn luyện ở độ sâu nông vẫn cải thiện tính toán sâu khi triển khai [[2026-12-03_radar_Shallow_Training_Deep_Gains_Sc|nguồn]]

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
- [[Radar — Hiệu năng và Tối ưu hóa mô hình (Inference & Optimization)]]
- [[Radar — Hạn chế suy luận hai bước ở các mô hình ngôn ngữ lặp (Looped Language Models)]]
- [[Radar — Nâng cấp Kiến trúc Mô hình và Nhúng Thuật toán vào Trọng số Mô hình Ngôn ngữ]]
- [[Radar — Tăng tốc và tối ưu hóa kiến trúc Transformer và Diffusion Language Models]]