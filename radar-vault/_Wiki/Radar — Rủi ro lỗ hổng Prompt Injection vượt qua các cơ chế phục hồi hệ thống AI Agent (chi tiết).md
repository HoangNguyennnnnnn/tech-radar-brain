---
type: note
tags: [type/radar, domain/tech, radar-kind/vấn-đề, radar-detail]
updated: 2026-12-23
status: draft
source_count: 1
---

# Rủi ro lỗ hổng Prompt Injection vượt qua các cơ chế phục hồi hệ thống AI Agent — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Rủi ro lỗ hổng Prompt Injection vượt qua các cơ chế phục hồi hệ thống AI Agent]] · 1 nguồn · 🗓 2026-12-23

## Tổng hợp đầy đủ

Các triển khai đại lý AI hiện nay thường giả định rằng khi phát hiện sự cố, hệ thống có thể an toàn khôi phục bằng cách quay lại bản chụp (snapshot) hoặc hoàn tác các lệnh gọi công cụ. Bài báo nghiên cứu hình thức tấn công Prompt Injection nhận biết cơ chế phục hồi (recovery-aware). Kẻ tấn công chủ động giấu các tác động độc hại vào những nơi mà quy trình khôi phục không chạm tới được: tạo các hiệu ứng hẹn giờ ngầm, cài cắm vật mang tái nhiễm (re-infection carriers) hoặc tác động lên các trạng thái nằm ngoài phạm vi người dùng.

Đánh giá trên 3 mô hình ngôn ngữ lớn cho thấy ngay cả khi hệ thống khôi phục toàn bộ bản chụp snapshot, 24% - 34% tác hại vẫn tiếp tục tồn tại và tự kích hoạt lại sau khi thời gian hệ thống tiến lên. Nghiên cứu đề xuất phương pháp "Kiểm toán tính bền vững" (Persistence Audit) nhằm phân tích sự lệch pha giữa trạng thái người dùng và vết thực thi, truy xuất nguồn gốc từng thay đổi để cách ly các thành phần độc hại mà không làm mất các thay đổi hợp lệ của người dùng.

---

## Nguồn (1)
- [[2026-12-23_radar_Prompt_Injection_That_Survives|Prompt Injection That Survives Recovery in LLM Agents]] · [link](https://arxiv.org/abs/2612.31782) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
