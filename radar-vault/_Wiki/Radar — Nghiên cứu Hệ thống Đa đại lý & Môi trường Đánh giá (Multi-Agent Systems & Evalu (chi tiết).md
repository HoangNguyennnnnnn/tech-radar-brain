---
source_count: 2
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-06-30
---

# Nghiên cứu Hệ thống Đa đại lý & Môi trường Đánh giá (Multi-Agent Systems & Evalu — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Nghiên cứu Hệ thống Đa đại lý & Môi trường Đánh giá (Multi-Agent Systems & Evalu]] · 2 nguồn · 🗓 2026-06-30

## Tổng hợp đầy đủ

- **Ảnh hưởng của tính cách đến hiệu suất nhóm LLM (Bài 43)**: Nghiên cứu khảo sát xem việc thiết lập tính cách (personality prompting) cho các đại lý LLM có thực sự ảnh hưởng đến kết quả thực hiện tác vụ khách quan hay không. Thử nghiệm trên ba lĩnh vực: lập trình có cấu trúc, hợp tác nghiên cứu mở và thương lượng cạnh tranh. Kết quả cho thấy tác động của tính cách phụ thuộc chặt chẽ vào cấu trúc tác vụ. Trong lập trình, tính dễ chịu thấp (low agreeableness) gây ra thay đổi lớn trong giao tiếp nhưng ít ảnh hưởng đến việc hoàn thành cột mốc. Ngược lại, trong hợp tác mở và thương lượng, sự thiếu dễ chịu này làm suy giảm nghiêm trọng hiệu suất của toàn đội.
- **Môi trường SidConArena (Bài 57)**: Giới thiệu SidConArena, một khung benchmark mới để đánh giá các đại lý LLM trong môi trường thương lượng có tổng tích cực và không khép kín (open-ended, positive-sum bargaining). Khung này mô phỏng một nền kinh tế đa người chơi dưới dạng trò chơi ngẫu nhiên có thể quan sát một phần với ba giai đoạn liên kết: đàm phán bằng ngôn ngữ tự nhiên với các giao dịch ràng buộc, sản xuất dựa trên bộ chuyển đổi xác định, và đấu giá kín cho các tài sản dài hạn. Thử nghiệm cho thấy ngay cả các mô hình biên (frontier models) mạnh nhất vẫn bộc lộ hạn chế lớn trong việc định giá tài nguyên, đàm phán thụ động và [[Radar — Nghiên cứu AI- Hệ thống Agent, lập kế hoạch và chất lượng mã nguồn|lập kế hoạch]] đầu tư dài hạn.

---

## Nguồn (2)
- [[2026-06-30_radar_When_Does_Personality_Composit|When Does Personality Composition Matter for Multi-Agent LLM Teams?]] · [link](https://arxiv.org/abs/2606.27443) · 📅 Mon, 29 Jun 2026 00:00:00 -0400
- [[2026-06-30_radar_SidConArena_An_Environment_Eva|SidConArena: An Environment Evaluating Agents in Open-Ended,Positive-Sum Bargaining Game]] · [link](https://arxiv.org/abs/2606.27397) · 📅 Mon, 29 Jun 2026 00:00:00 -0400