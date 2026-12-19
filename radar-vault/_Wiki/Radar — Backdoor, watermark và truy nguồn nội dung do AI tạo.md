---
type: note
aliases:
- backdoor
- watermark
- deepfake
- truy nguồn
- học liên kết
- phát hiện nội dung AI
- REAL/AIGEN
- MLLM
source_count: 10
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
updated: '2026-12-19'
---

# Backdoor, watermark và truy nguồn nội dung do AI tạo

> 🔬 Nghiên cứu · 10 nguồn · 🗓 🔄 Cập nhật 2026-12-04

## Điểm chính

- Backdoor: cấy vào VLM chỉ một lần bằng 'lập trình không gian trọng số' (TrojanMaxxing) [[2026-11-30_radar_TrojanMaxxing_One-shotting_VLM|nguồn]]; phát hiện bằng so khác biệt [[Radar — Hạ tầng huấn luyện — dự đoán thời gian job, nút cổ chai rollout RL|fine-tune]] qua J-lens [[2026-11-28_radar_Reading_Fine-Tuning_Diffs_Thro|nguồn]]; gỡ bằng [[Radar — Riêng tư trong AI — unlearning, rò rỉ của agent, suy luận trên dữ liệu mã hoá|unlearning]] bất biến trigger [[2026-11-27_radar_Trigger-Invariant_Contrastive_|nguồn]]; client Byzantine trong học liên kết có thể vượt ngưỡng ở từng vòng [[2026-11-27_radar_Temporal_Exposure_to_Byzantine|nguồn]].
- Watermark văn bản có điểm yếu: cấu hình không méo đang triển khai ghép nối các câu trả lời khi lấy nhiều mẫu (SOLO) [[2026-11-28_radar_SOLO_Towards_Sample-Faithful_a|nguồn]]; biết thiết kế watermark theo khoá câu là chọn được đòn tấn công [[2026-11-28_radar_Know_the_Design_Pick_the_Attac|nguồn]].
- Truy nguồn ảnh và video: watermark ảnh không bị phát hiện nhưng lộ dấu khi bị giả mạo [[2026-11-21_radar_Reject_and_Report_Forgery-Evid|nguồn]]; benchmark deepfake audio-video 4 lớp chỉ ra phần nào bị giả [[2026-11-27_radar_MOZAIC_An_Audio-Video_Deepfake|nguồn]].
- Chưng cất có thể làm giảm độ tin cậy dù hiệu năng tác vụ giữ nguyên [[2026-11-28_radar_Repairing_the_Trustworthiness_|nguồn]].
- Phát hiện nội dung do AI tạo cho cả văn bản, ảnh, âm thanh, video bằng 2 token REAL/AIGEN thêm vào MLLM đóng băng, huấn luyện dưới 0,001% tham số [[2026-12-03_radar_Multimodal_AI_Detection_In_Two|nguồn]].

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Backdoor, watermark và truy nguồn nội dung do AI tạo (chi tiết)|Backdoor, watermark và truy nguồn nội dung do AI tạo — chi tiết]]

## Nguồn (10)
- [[2026-12-03_radar_Multimodal_AI_Detection_In_Two|Multimodal AI Detection In Two Words]] · [link](https://arxiv.org/abs/2612.02621) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-11-30_radar_TrojanMaxxing_One-shotting_VLM|TrojanMaxxing: One-shotting VLM backdoors with weight-space programming]] · [link](https://arxiv.org/abs/2611.27425) · 📅 Sun, 29 Nov 2026 17:12:02 +0000
- [[2026-11-28_radar_SOLO_Towards_Sample-Faithful_a|SOLO: Towards Sample-Faithful and Detectable LLM Watermarking under Repeated Sampling via Content-Anchored Single-Owner Contexts]] · [link](https://arxiv.org/abs/2611.34190) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-11-28_radar_Repairing_the_Trustworthiness_|Repairing the Trustworthiness of Distilled Language Models]] · [link](https://arxiv.org/abs/2611.34831) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-11-28_radar_Reading_Fine-Tuning_Diffs_Thro|Reading Fine-Tuning Diffs Through Lenses: Model Diffing for Backdoor Detection]] · [link](https://arxiv.org/abs/2611.34758) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-11-28_radar_Know_the_Design_Pick_the_Attac|Know the Design, Pick the Attack: Sentence-Keyed Watermarks for LLMs]] · [link](https://arxiv.org/abs/2611.34505) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Trigger-Invariant_Contrastive_|Trigger-Invariant Contrastive Unlearning for Backdoor Removal]] · [link](https://arxiv.org/abs/2611.33571) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Temporal_Exposure_to_Byzantine|Temporal Exposure to Byzantine Vulnerability Under Intermittent Participation in Federated Learning]] · [link](https://arxiv.org/abs/2611.33168) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_MOZAIC_An_Audio-Video_Deepfake|MOZAIC: An Audio-Video Deepfake Benchmark for Telling What Is Fake]] · [link](https://arxiv.org/abs/2611.31301) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Reject_and_Report_Forgery-Evid|Reject and Report: Forgery-Evident Undetectable Watermarks for Generative Image Models]] · [link](https://arxiv.org/abs/2611.25226) · 📅 Fri, 20 Nov 2026 00:00:00 -0500

## Liên quan
- [[Radar — Rủi ro và bảo mật trong AI]]