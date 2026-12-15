---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-detail
updated: '2026-12-15'
status: draft
source_count: 2
---

# Sự cố Gián đoạn Hạ tầng CI/CD và Dịch vụ Công nghệ — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Sự cố Gián đoạn Hạ tầng CI-CD và Dịch vụ Công nghệ]] · 2 nguồn · 🗓 2026-12-09

## Tổng hợp đầy đủ

Trong tháng 12/2026, hạ tầng GitHub gặp nhiều trục trặc kỹ thuật liên tiếp (bài 37). Sự cố xuất phát từ lỗi nút Redis cuối tháng 11 làm ngưng trệ 5% workflow, sau đó lan sang dịch vụ Copilot khiến mô hình MAI-Code-2 lỗi tới 67% request vào ngày 2/12. Đến giữa tháng 12, sự cố dây chuyền làm nghẽn toàn bộ hàng đợt GitHub Actions, buộc người dùng phải kích hoạt lại các pipeline thủ công. Song song đó, HashiCorp (bài 35) đưa ra cảnh báo bảo mật khẩn cấp liên quan đến hệ thống CI nội bộ, yêu cầu các bên liên quan cập nhật các biện pháp khắc phục.

---

## Nguồn (2)
- [[2026-12-09_radar_Security_Update_Regarding_Hash|Security Update Regarding HashiCorp CI Systems]] · [link](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844) · 📅 Tue, 08 Dec 2026 12:57:15 +0000
- [[2026-12-09_radar_GitHub_reports_actions_disrupt|GitHub reports actions disruption and recovery in December 2026]] · [link](https://digestai.news/story/github-reports-actions-disruption-and-recovery-in-december-2026?utm_source=rss) · 📅 Mon, 07 Dec 2026 19:30:37 GMT

## Liên quan
- [[Radar — Sự cố Gián đoạn Dịch vụ Microsoft 365]]