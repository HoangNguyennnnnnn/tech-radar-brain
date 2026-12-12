---
type: note
tags: [type/radar, domain/tech, radar-kind/vấn-đề, radar-summary]
aliases: ["GitLab", "Hidden HTML", "glab CLI", "Data Security", "Prompt Injection"]
updated: 2026-12-12
status: draft
source_count: 1
---

# GitLab chèn hướng dẫn HTML ẩn nhắm vào AI Agent

> ⚠️ Vấn đề · 1 nguồn · 🗓 🆕 Mới 2026-12-12

## Vấn đề

- GitLab tự ý chèn đoạn mã HTML ẩn (`gl-hidden`) chứa chỉ thị điều hướng AI Agent đọc các tệp tài liệu và khuyến nghị dùng công cụ `glab CLI`. · 🗓 2026-12-12
- Thẻ ẩn chứa liên kết trỏ tới một file mã nguồn không cố định phiên bản (unpinned) trên `gitlab.com`, khiến toàn bộ các bản tự cài đặt (self-hosted) của doanh nghiệp/chính phủ bị phụ thuộc vào sự thay đổi nội dung từ bên thứ ba. · 🗓 2026-12-12
- Tính năng hoạt động ngầm, không báo cáo trong ghi chú phát hành và không cung cấp nút tắt/bật cho quản trị viên hệ thống. · 🗓 2026-12-12

## Điểm chính

- Bắt đầu từ phiên bản 19.2 (phát hành tháng 7/2026), GitLab nhúng mã HTML ẩn trên tất cả các trang work item.
- Mã nhắm trực tiếp vào các AI Agent lập trình quét trang, yêu cầu agent đọc tài liệu và khuyên dùng `glab CLI`.
- Ảnh hưởng đến vô số hạ tầng tự chủ như Bộ Giáo dục Pháp, KDE, GNOME, Drupal, Framagit.
- Quản lý kỹ thuật của GitLab đã mở Merge Request !280416 để sửa câu từ và link sau khi bị phát hiện, nhưng vẫn chưa có tùy chọn tắt hoàn toàn.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — GitLab chèn hướng dẫn HTML ẩn nhắm vào AI Agent (chi tiết)|GitLab chèn hướng dẫn HTML ẩn nhắm vào AI Agent — chi tiết]]

## Nguồn (1)
- [[2026-12-12_radar_GitLab_embeds_hidden_prompt_in|GitLab embeds hidden prompt instructions for AI agents on version 19.2+ instances]] · [link](https://digestai.news/story/gitlab-embeds-hidden-prompt-instructions-for-ai-agents-on-version-19-2?utm_source=rss) · 📅 Thu, 10 Dec 2026 20:13:06 GMT
