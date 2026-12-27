---
type: note
aliases:
- SOFT
- Speech Language Models
- Test-Time Self-Distillation
- Fast-weights
- Implicit Response Control
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
updated: '2026-12-27'
---

# Kiểm soát Phản hồi Cảm xúc và Giọng nói bằng Tự chưng cất Thời điểm Kiểm thử

> 🔬 Nghiên cứu · 1 nguồn · 🗓 🆕 Mới 2026-12-18

## Điểm chính

- Phương pháp SOFT duy trì trạng thái cảm xúc và ngữ cảnh ngầm trong cuộc trò chuyện bằng giọng nói dài thông qua một tập trọng số nhanh (fast weights).
- Mô hình "học sinh" (student) nhỏ chỉ từ 0.08M đến 0.13M trọng số nhanh tự học theo mô hình "giáo viên" (teacher) frozen mà không cần nhãn.
- Cải thiện vượt trội khả năng kiểm soát cảm xúc, ngữ điệu (prosody) và sở thích dài hạn so với phương pháp giải mã toàn bộ ngữ cảnh truyền thống.
- Tăng tỷ lệ truy xuất chính xác bộ nhớ thực tế (exact-[[Radar — Hệ sinh thái AI Agent & Công cụ hỗ trợ|memory]] hits) từ 0.41 lên 0.60 khi tích hợp trạng thái SOFT vào giải mã lịch sử đầy đủ.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Kiểm soát Phản hồi Cảm xúc và Giọng nói bằng Tự chưng cất Thời điểm Kiểm thử (chi tiết)|Kiểm soát Phản hồi Cảm xúc và Giọng nói bằng Tự chưng cất Thời điểm Kiểm thử — chi tiết]]

## Nguồn (1)
- [[2026-12-18_radar_Internalizing_the_Unspoken_Tes|Internalizing the Unspoken: Test-Time Self-Distillation for Implicit Response Control in Speech Language Models]] · [link](https://arxiv.org/abs/2612.25816) · 📅 Thu, 17 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Ảnh hưởng của độ bất định và độ mịn nhãn đến hiệu chỉnh mô hình]]