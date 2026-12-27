---
type: note
tags: [type/radar, domain/tech, radar-kind/thông-tin, radar-detail]
updated: 2026-12-27
status: draft
source_count: 1
---

# Agent chỉnh sửa video bảo tồn đối tượng gốc — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Agent chỉnh sửa video bảo tồn đối tượng gốc]] · 1 nguồn · 🗓 2026-12-27

## Tổng hợp đầy đủ

Khi chỉnh sửa video bằng văn bản (như "thay nền sau lưng tôi thành bãi biển"), các mô hình truyền thống thường gửi toàn bộ khung hình qua mô hình sinh, làm biến dạng cả đối tượng cần giữ lại. Agent mới giải quyết vấn đề bằng cách lập kế hoạch bảo tồn: tách đối tượng cần giữ ra khỏi luồng sinh nền, sau đó thực hiện đo lường biến đổi và hòa trộn lại đối tượng gốc thông qua bộ lọc mạ màu (matte). Kết quả thử nghiệm trên 90 yêu cầu chỉnh sửa tự do cho thấy chất lượng hình ảnh đối tượng được giữ nguyên vẹn cao hơn rõ rệt và giảm thiểu hiện tượng nhấp nháy khung hình.

---

## Nguồn (1)
- [[2026-12-23_radar_Keep_Me_Change_the_Scene_A_Pre|Keep Me, Change the Scene: A Preservation-Aware LLM Agent for Prompt-Driven Video Editing]] · [link](https://arxiv.org/abs/2612.31894) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
