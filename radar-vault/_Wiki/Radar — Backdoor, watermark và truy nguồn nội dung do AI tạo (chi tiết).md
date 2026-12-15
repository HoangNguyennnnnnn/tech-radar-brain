---
source_count: 10
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-04
---

# Backdoor, watermark và truy nguồn nội dung do AI tạo — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Backdoor, watermark và truy nguồn nội dung do AI tạo]] · 10 nguồn · 🗓 2026-12-04

## Tổng hợp đầy đủ

9 bài arXiv về cấy và gỡ [[Radar — Backdoor, watermark và truy nguồn nội dung do AI tạo|backdoor]], [[Radar — Backdoor, watermark và truy nguồn nội dung do AI tạo|watermark]] và phát hiện nội dung giả.

- TrojanMaxxing: cấy [[Radar — Backdoor, watermark và truy nguồn nội dung do AI tạo|backdoor]] vào mô hình thị giác–ngôn ngữ chỉ một lần bằng 'lập trình trong không gian trọng số'. [[2026-11-30_radar_TrojanMaxxing_One-shotting_VLM|nguồn]]
- SOLO: [[Radar — Backdoor, watermark và truy nguồn nội dung do AI tạo|watermark]] LLM giữ trung thành mẫu và phát hiện được khi ứng dụng lấy nhiều mẫu cho một prompt — cấu hình [[Radar — Backdoor, watermark và truy nguồn nội dung do AI tạo|watermark]] không méo đang triển khai làm các câu trả lời bị ghép nối. [[2026-11-28_radar_SOLO_Towards_Sample-Faithful_a|nguồn]]
- Sửa độ tin cậy cho mô hình chưng cất: nén có thể làm giảm độ tin cậy dù hiệu năng tác vụ giữ nguyên, và khó sửa khi không còn kho dữ liệu chưng cất gốc. [[2026-11-28_radar_Repairing_the_Trustworthiness_|nguồn]]
- Đọc khác biệt [[Radar — Hạ tầng huấn luyện — dự đoán thời gian job, nút cổ chai rollout RL|fine-tune]] qua 'thấu kính' J-lens: hệ chấm điểm chung cho các phương pháp so khác biệt trọng số, kích hoạt, đầu ra để phát hiện [[Radar — Backdoor, watermark và truy nguồn nội dung do AI tạo|backdoor]]. [[2026-11-28_radar_Reading_Fine-Tuning_Diffs_Thro|nguồn]]
- [[Radar — Backdoor, watermark và truy nguồn nội dung do AI tạo|Watermark]] theo khoá câu cho LLM: 'biết thiết kế thì chọn được đòn tấn công' — phân tích điểm yếu của các thiết kế [[Radar — Backdoor, watermark và truy nguồn nội dung do AI tạo|watermark]] văn bản đang triển khai. [[2026-11-28_radar_Know_the_Design_Pick_the_Attac|nguồn]]
- [[Radar — Riêng tư trong AI — unlearning, rò rỉ của agent, suy luận trên dữ liệu mã hoá|Unlearning]] tương phản bất biến với trigger để gỡ [[Radar — Backdoor, watermark và truy nguồn nội dung do AI tạo|backdoor]] khỏi mô hình NLP, tránh nhược điểm của gradient ascent. [[2026-11-27_radar_Trigger-Invariant_Contrastive_|nguồn]]
- Phơi nhiễm Byzantine theo thời gian khi client tham gia gián đoạn trong học liên kết: tỉ lệ Byzantine toàn cục dưới ngưỡng chịu lỗi nhưng từng vòng vẫn có thể vượt. [[2026-11-27_radar_Temporal_Exposure_to_Byzantine|nguồn]]
- MOZAIC: benchmark deepfake audio-video gán nhãn 4 lớp để biết phần nào bị giả (mặt, giọng hay cả hai) thay vì chỉ thật/giả. [[2026-11-27_radar_MOZAIC_An_Audio-Video_Deepfake|nguồn]]
- 'Reject and Report': [[Radar — Backdoor, watermark và truy nguồn nội dung do AI tạo|watermark]] cho mô hình sinh ảnh không bị phát hiện nhưng để lộ dấu vết khi bị giả mạo — [[Radar — Backdoor, watermark và truy nguồn nội dung do AI tạo|truy nguồn]] ảnh chính xác ở tỉ lệ dương tính giả thấp. [[2026-11-21_radar_Reject_and_Report_Forgery-Evid|nguồn]]

**🔄 Bổ sung 2026-12-04:**
1 bài arXiv (3/12) về phát hiện nội dung do AI tạo đa phương thức.

- Phát hiện nội dung do AI tạo cho cả văn bản, ảnh, âm thanh, video bằng cách thêm 2 token [[Radar — Backdoor, watermark và truy nguồn nội dung do AI tạo|REAL/AIGEN]] vào một MLLM đóng băng, chỉ huấn luyện dưới 0,001% tham số [[2026-12-03_radar_Multimodal_AI_Detection_In_Two|nguồn]]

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