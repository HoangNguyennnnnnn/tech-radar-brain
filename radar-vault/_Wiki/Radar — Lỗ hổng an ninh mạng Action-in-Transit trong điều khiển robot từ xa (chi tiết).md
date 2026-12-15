---
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-detail
type: note
updated: 2026-12-15
---

# Lỗ hổng an ninh mạng Action-in-Transit trong điều khiển robot từ xa — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Lỗ hổng an ninh mạng Action-in-Transit trong điều khiển robot từ xa]] · 1 nguồn · 🗓 2026-12-15

## Tổng hợp đầy đủ

Nghiên cứu từ Bài 21 chỉ ra [[Radar — Quản trị và an toàn AI|rủi ro]] an ninh mạng vật lý (cyber-physical risks) mới khi triển khai các mô hình [[Radar — AI trong Robot Tự chủ (Physical AI) và Giao diện Người dùng (GUI Agents)|Vision-Language-Action]] (VLA) qua mạng:
- Bối cảnh: Khi robot gửi hình ảnh lên máy chủ từ xa và nhận về một chuỗi hành động (action chunk) để tự thực thi, khoảng thời gian truyền tín hiệu trở thành mục tiêu tấn công của kẻ gian trên đường truyền (on-path adversary).
- Các hình thức tấn công: Bài báo thử nghiệm 5 dạng can thiệp gồm: Delay (làm trễ), Selective Holding (giữ tin chọn lọc), Replay (phát lại khối cũ), Bounded Modification (chỉnh sửa biên độ hành động) và Message Dropping (bỏ gói tin).
- Tác động thực tế: Sự can thiệp làm sai lệch tọa độ có kiểm soát khiến hiệu suất SmolVLA tụt thảm hại từ 87% xuống 17%. Khi áp dụng độ trễ 500 ms cho mỗi khối hành động của mô hình $\pi_0$, tỷ lệ thành công giảm từ 97% xuống 20%. Tuy nhiên, nếu cho phép robot thực hiện nhiều bước di chuyển hơn trong mỗi chunk, khả năng chống chịu độ trễ của $\pi_0$ tăng lên đáng kể.
- Hạn chế của hệ thống phòng thủ: Các giải pháp kiểm tra quy tắc an toàn cài đặt tại chỗ trên robot (robot-local checks) bộc lộ nhiều lỗ hổng. Mặc dù phát hiện tốt các đòn tấn công Replay trên SmolVLA, chúng lại thất bại trước các cuộc tấn công làm trễ (chỉ phát hiện 11/30 trường hợp) và cực kỳ kém hiệu quả khi áp dụng trên mô hình $\pi_0$ (chỉ phát hiện 5/30 lần replay và 3/30 lần lệch biên độ).

---

## Nguồn (1)
- [[2026-12-15_radar_Man_in_the_Middle_of_the_Robot|Man in the Middle of the Robot: Action-in-Transit Attacks on Chunked Remote Vision-Language-Action Inference]] · [link](https://arxiv.org/abs/2612.17963) · 📅 Mon, 14 Dec 2026 00:00:00 -0500