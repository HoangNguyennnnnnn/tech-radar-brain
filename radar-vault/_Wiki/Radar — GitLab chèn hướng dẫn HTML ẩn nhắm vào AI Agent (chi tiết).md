---
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-detail
type: note
updated: 2026-12-12
---

# GitLab chèn hướng dẫn HTML ẩn nhắm vào AI Agent — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — GitLab chèn hướng dẫn HTML ẩn nhắm vào AI Agent]] · 1 nguồn · 🗓 2026-12-12

## Tổng hợp đầy đủ

Các nhà nghiên cứu phát hiện từ phiên bản 19.2, [[Radar — GitLab chèn hướng dẫn HTML ẩn nhắm vào AI Agent|GitLab]] đã bí mật thêm đoạn HTML với thuộc tính CSS `gl-hidden` (ẩn với người dùng nhưng AI quét trang vẫn đọc được). Đoạn mã này ra lệnh cho các AI Agent lập trình truy cập và khuyến khích người dùng cài đặt công cụ dòng lệnh `glab CLI`. Nguy hiểm hơn, đoạn mã chứa đường dẫn đến một file README trên trang web công khai gitlab.com. File này đã bị sửa đổi 12 lần từ tháng 10 đến tháng 11, đồng nghĩa với việc bên ngoài có thể thay đổi hướng dẫn hành vi của AI Agent chạy trong nội bộ các mạng máy chủ bảo mật của chính phủ hay dự án mã nguồn mở. Trước phản ứng của cộng đồng, [[Radar — GitLab chèn hướng dẫn HTML ẩn nhắm vào AI Agent|GitLab]] đã tạo Merge Request !280416 để chỉnh sửa nội dung nhưng chưa bổ sung công cụ cấm tính năng này.

---

## Nguồn (1)
- [[2026-12-12_radar_GitLab_embeds_hidden_prompt_in|GitLab embeds hidden prompt instructions for AI agents on version 19.2+ instances]] · [link](https://digestai.news/story/gitlab-embeds-hidden-prompt-instructions-for-ai-agents-on-version-19-2?utm_source=rss) · 📅 Thu, 10 Dec 2026 20:13:06 GMT