---
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-12-12
---

# Mô hình StreamDLM hỏi đáp video thời gian thực — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Mô hình StreamDLM hỏi đáp video thời gian thực]] · 1 nguồn · 🗓 2026-12-12

## Tổng hợp đầy đủ

[[Radar — Mô hình StreamDLM hỏi đáp video thời gian thực|StreamDLM]] là mô hình AI [[Radar — Nghiên cứu Thị giác máy tính, Xử lý Video & Mô hình Thế giới (Computer Vision, V|xử lý video]] theo thời gian thực do [[Radar — Mô hình StreamDLM hỏi đáp video thời gian thực|BAAI]] và Đại học Bắc Kinh phối hợp phát hành. Điểm đặc biệt của [[Radar — Mô hình StreamDLM hỏi đáp video thời gian thực|StreamDLM]] là tách biệt lịch sử video/câu hỏi đầu vào với các câu trả lời đã tạo trước đó, giúp luồng khung hình mới liên tục nạp vào trong khi mô hình vẫn đang tạo câu trả lời cho khung hình cũ. 

Thử nghiệm trên chip đơn không qua định dạng định lượng (quantization) đạt độ trễ xuất token đầu tiên dưới 100 ms trên nhiều dòng phần cứng khác nhau như Nvidia A100, Huawei Ascend 910B/910C, MetaX C550 và T-Head. Tốc độ sinh dữ liệu đạt 194.4 token/s giúp phản hồi tức thì với các diễn biến trong video.

---

## Nguồn (1)
- [[2026-12-12_radar_BAAI_and_Peking_University_rel|BAAI and Peking University release StreamDLM for live video questions]] · [link](https://www.aiaffairs.com/technology/baai-peking-university-release-streamdlm-streaming-video/) · 📅 Sat, 12 Dec 2026 05:15:55 +0000