---
source_count: 9
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: '2026-12-04'
---

# Độ tin cậy của VLM — ảo giác thị giác, biết từ chối, cảm nhận số — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Độ tin cậy của VLM — ảo giác thị giác, biết từ chối, cảm nhận số]] · 9 nguồn · 🗓 2026-12-03

## Tổng hợp đầy đủ

9 bài arXiv về độ tin cậy của mô hình thị giác–ngôn ngữ.

- LIVE: benchmark đánh giá [[Radar — Độ tin cậy của VLM — ảo giác thị giác, biết từ chối, cảm nhận số|ảo giác thị giác]] trên nhiều ảnh cho mô hình thị giác–ngôn ngữ lớn, có LLM hỗ trợ. [[2026-12-01_radar_LIVE_An_LLM-assisted_Multi-Ima|nguồn]]
- Video LLM có đoán được từ bằng chứng một phần? Mô hình đáng tin nên trả lời khi đủ, đoán từ manh mối khi thiếu, và từ chối khi không có gì. [[2026-11-28_radar_Out_of_Sight_Not_Out_of_Clues_|nguồn]]
- Học từ ảnh tự nhiên giúp gỡ rối 'cảm nhận số' — năng lực ước lượng số lượng vẫn khó với VLM, dù cả động vật chưa học số cũng có. [[2026-11-28_radar_Learning_from_Natural_Images_U|nguồn]]
- EVA: agent thị giác chủ động tìm bằng chứng để chống ảo giác trong suy luận đa phương thức — tự phản tỉnh hay tranh luận có thể củng cố giả định thị giác sai. [[2026-11-28_radar_EVA_Evidence-seeking_Visual_Ag|nguồn]]
- Benchmark đa phương thức về thao túng thông tin tinh vi trong hội thoại — những điều người ta chọn không nói, vượt ra ngoài nhận diện cảm xúc hay thật/giả. [[2026-11-27_radar_What_People_Choose_Not_to_Say_|nguồn]]
- Đo và dự đoán ranh giới 'sửa được' của token ảnh trong VLM: 12–23 token xếp hạng khôi phục được một nửa câu trả lời bị ảnh mờ, nhiễu, thiếu sáng làm sai. [[2026-11-27_radar_Measuring_and_Predicting_Image|nguồn]]
- HumblePRM: mô hình thưởng theo quá trình giúp VLM biết từ chối khi bằng chứng thị giác mơ hồ, giữ độ tự tin bám vào cái thực sự nhìn thấy. [[2026-11-27_radar_HumblePRM_Improving_VLM_Absten|nguồn]]
- EvOrderBench: vài khung hình lấy mẫu có đủ xác lập thứ tự hai sự kiện không — mô hình đáng tin chỉ nêu thứ tự khi khung hình chứng minh được. [[2026-11-27_radar_EvOrderBench_When_do_sampled_f|nguồn]]
- VLM hồi quy giải được trò 'cốc úp' (shell game): theo dõi vật bị che qua video vẫn là nút thắt khi VLM trả lời trực tiếp. [[2026-11-21_radar_Recurrent_Vision_Language_Mode|nguồn]]

## Nguồn (9)
- [[2026-12-01_radar_LIVE_An_LLM-assisted_Multi-Ima|LIVE: An LLM-assisted Multi-Image Visual Hallucination Evaluation Benchmark]] · [link](https://arxiv.org/abs/2611.35892) · 📅 Tue, 01 Dec 2026 00:00:00 -0500
- [[2026-11-28_radar_Out_of_Sight_Not_Out_of_Clues_|Out of Sight, Not Out of Clues: Can Video LLMs Guess from Partial Evidence?]] · [link](https://arxiv.org/abs/2611.34126) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-11-28_radar_Learning_from_Natural_Images_U|Learning from Natural Images Untangles Number Sense]] · [link](https://arxiv.org/abs/2611.33615) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-11-28_radar_EVA_Evidence-seeking_Visual_Ag|EVA: Evidence-seeking Visual Agent for Hallucination-Resistant Multimodal Reasoning]] · [link](https://arxiv.org/abs/2611.33706) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_What_People_Choose_Not_to_Say_|What People Choose Not to Say: A Multimodal Benchmark for Fine-Grained Information Manipulation in Conversations]] · [link](https://arxiv.org/abs/2611.31346) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Measuring_and_Predicting_Image|Measuring and Predicting Image-Token Repair Boundaries in Vision-Language Models]] · [link](https://arxiv.org/abs/2611.33388) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_HumblePRM_Improving_VLM_Absten|HumblePRM: Improving VLM Abstention in Ambiguous Situations through Process Reward Modeling]] · [link](https://arxiv.org/abs/2611.33452) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_EvOrderBench_When_do_sampled_f|EvOrderBench: When do sampled frames establish event order?]] · [link](https://arxiv.org/abs/2611.33492) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Recurrent_Vision_Language_Mode|Recurrent Vision Language Models Solve the Shell Game]] · [link](https://arxiv.org/abs/2611.25210) · 📅 Fri, 20 Nov 2026 00:00:00 -0500

## Liên quan
- [[Radar — Hạn chế về ảo giác và xung đột tri thức ở mô hình Video-LLM]]