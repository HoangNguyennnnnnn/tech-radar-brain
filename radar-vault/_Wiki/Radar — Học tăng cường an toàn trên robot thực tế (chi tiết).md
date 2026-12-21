---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-12-21
status: draft
source_count: 2
---

# Học tăng cường an toàn trên robot thực tế — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Học tăng cường an toàn trên robot thực tế]] · 2 nguồn · 🗓 2026-12-21

## Tổng hợp đầy đủ

Huấn luyện RL trực tiếp trên phần cứng robot thường gặp rủi ro hư hỏng phần cứng và tốn thời gian. Hai giải pháp mới đã giải quyết thách thức này:
- **Tương tác động học nâng cao (TrickDog):** Để thực hiện các kỹ thuật trượt ván (manuals, glide, push), TrickDog trích xuất chuyển động từ video chó thật và sử dụng "Interaction Gate" (GateNet) để điều phối tiến trình bắt chước dựa trên proprioception. Robot Unitree A1 thực hiện thành công các kỹ thuật trượt ván thực tế mà không cần thêm cảm biến ngoại lực.
- **Cơ chế nhượng quyền điều khiển dựa trên kết quả (EARN):** Thay vì giao quyền theo thời gian cố định hay độ không chắc chắn (uncertainty), EARN tăng quyền hạn cho mô hình RL mỗi khi tác vụ thành công và giảm quyền hạn khi thất bại. Thử nghiệm trên Boston Dynamics Spot cho thấy mô hình đạt tốc độ gấp 2 lần bộ điều khiển gốc chỉ sau 75 vòng chạy mà ít xảy ra va chạm hơn hẳn các phương pháp trước đó.

---

## Nguồn (2)
- [[2026-12-16_radar_TrickDog_Learning_Quadrupedal_|TrickDog: Learning Quadrupedal Skateboarding Tricks via Interaction-Gated Reference Progress]] · [link](https://arxiv.org/abs/2612.20170) · 📅 Tue, 15 Dec 2026 00:00:00 -0500
- [[2026-12-16_radar_Online_RL_Must_Earn_Control_of|Online RL Must Earn Control of the Robot]] · [link](https://arxiv.org/abs/2612.19296) · 📅 Tue, 15 Dec 2026 00:00:00 -0500
