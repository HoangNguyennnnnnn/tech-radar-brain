---
type: note
tags: [type/radar, domain/tech, radar-kind/thông-tin, radar-detail]
updated: 2027-01-01
status: draft
source_count: 5
---

# Mô hình Nền tảng Siêu thưa Trọng số Mở River-1-Base — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Mô hình Nền tảng Siêu thưa Trọng số Mở River-1-Base]] · 5 nguồn · 🗓 2027-01-01

## Tổng hợp đầy đủ

River AI đã chính thức phát hành River-1-Base, một mô hình kiến trúc Mixture-of-Experts (MoE) 62 lớp, bao gồm 46 lớp chú ý cục bộ SWA và 16 lớp chú ý toàn cục projected-MLA. Mô hình được huấn luyện trên 15,42 nghìn tỷ (15.42T) token bằng 2.304 GPU NVIDIA GB300, tích lũy khoảng 1,38 triệu giờ GPU. Giấy phép River Open Model License cho phép các tổ chức thương mại hóa, tinh chỉnh và phân phối lại mà không gặp rào cản.

Bản phát hành trên Hugging Face có dung lượng trọng số 5,32 TB, yêu cầu hạ tầng phân tán để vận hành. Trong các thử nghiệm nội bộ so sánh với Kimi K3.1 Pro (phiên bản recovered) và DeepSeek-V4-Pro-Base trên tập dữ liệu kiểm thử tháng 12/2026, River-1-Base đạt mức tổn thất bits-per-byte thấp hơn (0,1856) và ghi nhận điểm số ấn tượng ở SWE-bench Verified Func (59,91%) cùng 4-shot MATH (82,18%). Tuy nhiên, đội ngũ phát triển lưu ý rằng 25,5% đơn vị SwiGLU trong 20 lớp đầu tiên vẫn ở trạng thái không hoạt động và mô hình còn thua DeepSeek ở các bài thử SimpleQA và TriviaQA.

---

## Nguồn (5)
- [[2027-01-01_radar_River-1-Base_266T-parameter_op|River-1-Base: 2.66T-parameter open-weight model]] · [link](https://river.ai/river-1-base) · 📅 Thu, 31 Dec 2026 18:35:42 +0000
- [[2027-01-01_radar_riverai-orgRiver-1-Base_model_|riverai-org/River-1-Base — model text-generation đang nổi trên Hugging Face]] · [link](https://huggingface.co/riverai-org/River-1-Base) · 📅 2026-12-31T02:52:44.000Z
- [[2027-01-01_radar_River_AI_Says_Four-Person_Team|River AI Says Four-Person Team Built River-1-Base in Roughly 60 Days]] · [link](https://digestai.news/story/river-ai-releases-river-1-base-an-open-weight-model-with-2-66t-total-a?utm_source=rss) · 📅 Thu, 31 Dec 2026 18:54:34 GMT
- [[2027-01-01_radar_River_AI_opens_27-trillion-par|River AI opens 2.7-trillion-parameter model to firms]] · [link](https://www.aiaffairs.com/technology/river-ai-river-1-base-open-weights/) · 📅 Thu, 31 Dec 2026 21:10:55 +0000
- [[2027-01-01_radar_Grok_5_and_River-1-Base|Grok 5 and River-1-Base]] · [link](https://simonwillison.net/2026/Dec/31/grok-5-river-1/) · 📅 2026-12-31T23:33:36+00:00
