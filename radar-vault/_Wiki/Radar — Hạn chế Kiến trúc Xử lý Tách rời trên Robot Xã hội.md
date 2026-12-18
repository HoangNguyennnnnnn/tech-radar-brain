---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-summary
aliases:
- Social Robotics
- Remote Placement
- Latency Chain
- LLM Integration
- On-device Inference
updated: '2026-12-18'
status: draft
source_count: 1
---

# Hạn chế Kiến trúc Xử lý Tách rời trên Robot Xã hội

> ⚠️ Vấn đề · 1 nguồn · 🗓 🆕 Mới 2026-12-18

## Vấn đề

- Hầu hết robot xã hội hiện nay phụ thuộc vào chuỗi gọi API từ xa (Nhận dạng giọng nói -> LLM -> Tổng hợp giọng nói), dẫn đến độ trễ tích lũy cao và làm gián đoạn tính tự nhiên khi tương tác. · 🗓 2026-12-18
- Các lỗi tương tác thực tế của robot xã hội phần lớn xuất phát từ sự lệch pha thời gian (timing) chứ không phải do LLM thiếu khả năng hiểu ngữ cảnh. · 🗓 2026-12-18
- Các tuyên bố về "năng lực gắn kết cảm xúc" của robot chủ yếu dựa trên khảo sát cảm nhận người dùng trong một phiên duy nhất (single-session), thiếu bằng chứng thực nghiệm dài hạn. · 🗓 2026-12-18

## Điểm chính

- Tổng hợp các nghiên cứu từ 2023 đến 2026 cho thấy kiến trúc robot xã hội đang bị nghẽn bởi việc đẩy phần tính toán nhận thức (cognition) lên đám mây.
- Các mô hình nén 13B chạy trực tiếp trên thiết bị (on-device) trang bị 1 GPU đã có thể phản hồi trong ~1 giây, nhưng ít hệ thống thực tế áp dụng.
- Đề xuất khung triển khai phân cấp chi phí/năng lực và hợp đồng đánh giá (evaluation contract) bắt buộc báo cáo mức chi tiêu tài nguyên cho từng phần cứng.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Hạn chế Kiến trúc Xử lý Tách rời trên Robot Xã hội (chi tiết)|Hạn chế Kiến trúc Xử lý Tách rời trên Robot Xã hội — chi tiết]]

## Nguồn (1)
- [[2026-12-18_radar_Large_Language_Models_on_Socia|Large Language Models on Social Robots: The Cost of Remote Placement and a Pre-Build Decision Procedure]] · [link](https://arxiv.org/abs/2612.25201) · 📅 Thu, 17 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Hạn chế Vật lý Trong Thao tác Robot Khi Xảy ra Tắc nghẽn Trống không]]
- [[Radar — Độ Tin cậy Hạn chế của LLM-as-a-Judge Trong Đánh giá Chiến lược Hội thoại]]
- [[Radar — Rô-bốt xã hội và tương tác vật lý]]
- [[Radar — Tương tác người - robot và giám sát thực thi mã điều khiển]]