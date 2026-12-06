---
source_count: 2
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: '2026-12-05'
---

# Nhận dạng tiếng nói rối âm trên CPU và dự báo ô nhiễm không khí PM2.5 — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Nhận dạng tiếng nói rối âm trên CPU và dự báo ô nhiễm không khí PM2.5]] · 2 nguồn · 🗓 2026-12-04

## Tổng hợp đầy đủ

- **[[Radar — AI giọng nói — nhận dạng đa ngôn ngữ, đánh giá thực thể, agent giọng nói|ASR]] cho tiếng nói rối âm (Bài 6):** Xử lý bài toán nhận dạng giọng nói bị rối loạn phát âm dưới giới hạn độ trễ CPU khắt khe. Hệ thống [[Radar — Hạ tầng huấn luyện — dự đoán thời gian job, nút cổ chai rollout RL|fine-tune]] [[Radar — Nhận dạng tiếng nói rối âm trên CPU và dự báo ô nhiễm không khí PM2.5|Zipformer]] 66.1M tham số với [[Radar — Dữ liệu huấn luyện — chọn bằng mô hình proxy, prompt tổng hợp, gán nhãn có AI|dữ liệu tổng hợp]] từ [[Radar — Công cụ Sáng tạo & Biên tập Video tự động bằng AI|Qwen]]/Kokoro TTS, đạt độ trễ token đầu tiên 1.38 giây và độ trễ token cuối 117 ms.
- **Dự báo ô nhiễm [[Radar — Nhận dạng tiếng nói rối âm trên CPU và dự báo ô nhiễm không khí PM2.5|MULTIAIR]] (Bài 17):** Giải quyết 3 thách thức trong dự báo PM2.5: phân bố trạm đo không đều, dữ liệu ô nhiễm cực đoan bị mất cân bằng và độ khó tăng theo thời gian dự báo. [[Radar — Nhận dạng tiếng nói rối âm trên CPU và dự báo ô nhiễm không khí PM2.5|MULTIAIR]] áp dụng chuẩn hóa học được (learnable normalization) và học theo giáo trình (curriculum learning) kết hợp [[Radar — Viễn thám, nông nghiệp và hệ sinh thái — dữ liệu và mô hình|ảnh vệ tinh]] để đưa ra dự báo chính xác.

---

## Nguồn (2)
- [[2026-12-04_radar_Beyond_Recognition_Accuracy_Ef|Beyond Recognition Accuracy: Efficient CPU Streaming ASR for Dysarthric Speech]] · [link](https://arxiv.org/abs/2612.03556) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_Air_Pollution_Nowcasting_via_M|Air Pollution Nowcasting via Multimodal Learning with Temporal and Visual Data]] · [link](https://arxiv.org/abs/2612.03109) · 📅 Thu, 03 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Mô hình Hoá Giọng nói, Xử lý Âm thanh và Hiệu chỉnh Chuỗi Văn bản Trực tiếp]]