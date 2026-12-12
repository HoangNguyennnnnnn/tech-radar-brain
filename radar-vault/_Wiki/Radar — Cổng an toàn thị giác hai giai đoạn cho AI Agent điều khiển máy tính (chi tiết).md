---
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-12
---

# Cổng an toàn thị giác hai giai đoạn cho AI Agent điều khiển máy tính — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Cổng an toàn thị giác hai giai đoạn cho AI Agent điều khiển máy tính]] · 1 nguồn · 🗓 2026-12-12

## Tổng hợp đầy đủ

[[AI Agent]] điều khiển máy tính qua ảnh chụp màn hình thường xuyên bấm nhầm nút. Các phương pháp guardrail cũ gọi VLM kiểm tra ở mọi bước gây rất chậm. Nghiên cứu đề xuất cổng an toàn 2 bước: Bước 1 dùng encoder nhỏ soi nhanh vùng click; nếu chắc chắn thì cho bấm ngay, nếu nghi ngờ mới đẩy sang Bước 2 cho VLM bóc tách. Bằng thuật toán hiệu chỉnh Learn then Test, hệ thống đảm bảo tỷ lệ click nhầm gây hại luôn nằm dưới ngưỡng cho phép. Tuy nhiên nghiên cứu cũng chỉ ra hạn chế: khi gặp giao diện web phức tạp hoặc pop-up cố tình giả lập giao diện, hệ thống buộc phải dừng tự động hóa và bắt con người duyệt gần như mọi bước.

---

## Nguồn (1)
- [[2026-12-10_radar_Safety_Gates_for_Vision_Langua|Safety Gates for Vision Language Agents That Act on Screenshots]] · [link](https://arxiv.org/abs/2612.14401) · 📅 Thu, 10 Dec 2026 00:00:00 -0500