---
source_count: 2
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-21
---

# Thao tác khéo léo với sự hỗ trợ từ tiếp xúc môi trường — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Thao tác khéo léo với sự hỗ trợ từ tiếp xúc môi trường]] · 2 nguồn · 🗓 2026-12-21

## Tổng hợp đầy đủ

Thao tác cầm nắm các vật thể khó gắp trực tiếp yêu cầu phải tạo điểm tựa tiếp xúc với môi trường xung quanh hoặc điều khiển linh hoạt các ngón tay:
- **Tận dụng tiếp xúc môi trường ([[Radar — Thao tác khéo léo với sự hỗ trợ từ tiếp xúc môi trường|EnvDex]]):** Thay vì gắp trực tiếp, EnvDex tạo ra các trạng thái đặt lại (reset states) tương thích theo thời gian qua các chế độ Slide (trượt), Pivot (nghiêng) và Grasp (gắp). Sau đó, thuật toán Local Transition RL và Whole-Task RL huấn luyện chính sách visuomotor đám mây điểm cho phép gắp các vật nằm bẹt trên mặt bàn.
- **Điều khiển từ xa bán tự động (SAID):** Việc điều khiển chi tiết từng ngón tay từ xa rất khó nếu thiếu phản hồi lực. SAID lắng nghe chuyển động bàn tay người điều khiển để dịch thành "từ vựng ý định" (intent vocabulary) và tốc độ, sau đó một General Controller (được huấn luyện RL trên hàng trăm vật thể ngẫu nhiên) sẽ tự động điều khiển các ngón tay robot thực hiện thao tác xoay/trượt vật thể an toàn.

---

## Nguồn (2)
- [[2026-12-17_radar_EnvDex_Learning_Dexterous_Mani|EnvDex: Learning Dexterous Manipulation with Environmental Contacts from One Object Trajectory and Scene Geometry]] · [link](https://arxiv.org/abs/2612.23722) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-16_radar_Intent-Driven_Shared_Autonomy_|Intent-Driven Shared Autonomy Enables In-Hand Manipulation in Dexterous Teleoperation]] · [link](https://arxiv.org/abs/2612.20185) · 📅 Tue, 15 Dec 2026 00:00:00 -0500