---
source_count: 2
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
type: note
updated: 2026-12-23
---

# Mở rộng quy mô và kiến trúc phối hợp Multi-Agent theo hướng tổ chức — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Mở rộng quy mô và kiến trúc phối hợp Multi-Agent theo hướng tổ chức]] · 2 nguồn · 🗓 2026-12-23

## Tổng hợp đầy đủ

[[Radar — Xu hướng Phát triển, Hiệu năng và Ứng dụng Mô hình AI (LLM)|Xu hướng phát triển]] hệ thống đa đại lý (Multi-Agent) đang chuyển dịch mạnh mẽ từ các đường ống hội thoại cố định sang các kiến trúc linh hoạt có quy mô lớn:
- **Mở rộng quy mô bằng mô hình nhỏ (Bài 30):** Thay vì phụ thuộc vào các mô hình thương mại đắt đỏ, OPENTEAM mở rộng hệ thống theo hai trục: chạy song song nhiều đại lý và thay thế đại lý bỏ cuộc bằng đại lý mới. Nhờ cơ chế quản lý ngữ cảnh và chia sẻ kho lưu trữ chung, các mô hình open-weight nhỏ tự phân công vai trò chuyên biệt và thiết lập quy tắc phối hợp, đạt hiệu năng vượt trội trên các bài kiểm tra phức tạp.
- **Khung lý thuyết Organizational AGI (Bài 32):** Công trình đề xuất mô hình kiến trúc tham chiếu 4 mô-đun (Nhận thức tập thể, Thực thi môi trường, Điều phối tổ chức, và Quản trị an toàn). Kiến trúc này duy trì bộ nhớ dùng chung, vai trò công việc và quy tắc hợp tác bền vững qua nhiều phiên làm việc, khắc phục tình trạng mất ngữ cảnh hay mất thói quen làm việc nhóm khi thay thế một thành phần AI.

---

## Nguồn (2)
- [[2026-12-23_radar_Scaling_Up_While_Scaling_Down_|Scaling Up While Scaling Down: Enabling Coordination for Teams of Smaller Open-Weight Agents]] · [link](https://arxiv.org/abs/2612.31619) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-23_radar_Organizational_AGI_From_Autono|Organizational AGI: From Autonomous Agents to Self-Evolving Organizations]] · [link](https://arxiv.org/abs/2612.31967) · 📅 Tue, 22 Dec 2026 00:00:00 -0500