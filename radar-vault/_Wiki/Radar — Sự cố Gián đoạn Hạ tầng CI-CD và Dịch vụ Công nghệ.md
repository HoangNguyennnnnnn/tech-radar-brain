---
aliases:
- Sự cố Gián đoạn Hạ tầng CI-CD
- Dịch vụ Công nghệ
- CI-CD
source_count: 2
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-summary
type: note
updated: '2026-12-15'
---

# Sự cố Gián đoạn Hạ tầng CI/CD và Dịch vụ Công nghệ

> ⚠️ Vấn đề · 2 nguồn · 🗓 🆕 Mới 2026-12-09

## Vấn đề

- Dịch vụ GitHub Actions và mô hình Copilot (MAI-Code-2) bị suy giảm hiệu năng nghiêm trọng suốt tháng 12/2026, với tỷ lệ lỗi yêu cầu lên tới 67%. · 🗓 2026-12-09
- Sự cố nút [[Radar — Sự cố rò rỉ dữ liệu sao lưu tại Redis|Redis]] làm 5% luồng công việc không thể khởi tạo và 2% gặp lỗi hạ tầng. · 🗓 2026-12-09
- Hệ thống CI của HashiCorp gặp sự cố bảo mật chưa được công bố chi tiết. · 🗓 2026-12-09

## Điểm chính

- GitHub Actions trải qua các đợt gián đoạn kéo dài, đỉnh điểm là sự cố dây chuyền ngày 19/12 trước khi khôi phục hoàn toàn vào 20/12.
- Mô hình MAI-Code-2 trên GitHub Copilot ghi nhận tỷ lệ thất bại kỷ lục trong ngày 2/12.
- HashiCorp phát hành thông báo bảo mật khẩn liên quan đến các hệ thống tích hợp liên tục (CI).

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Sự cố Gián đoạn Hạ tầng CI-CD và Dịch vụ Công nghệ (chi tiết)|Sự cố Gián đoạn Hạ tầng CI/CD và Dịch vụ Công nghệ — chi tiết]]

## Nguồn (2)
- [[2026-12-09_radar_Security_Update_Regarding_Hash|Security Update Regarding HashiCorp CI Systems]] · [link](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844) · 📅 Tue, 08 Dec 2026 12:57:15 +0000
- [[2026-12-09_radar_GitHub_reports_actions_disrupt|GitHub reports actions disruption and recovery in December 2026]] · [link](https://digestai.news/story/github-reports-actions-disruption-and-recovery-in-december-2026?utm_source=rss) · 📅 Mon, 07 Dec 2026 19:30:37 GMT

## Liên quan
- [[Radar — Sự cố Gián đoạn Dịch vụ Microsoft 365]]
- [[Radar — Nhận thức về giá trị kỹ năng lập trình và tác động của AI trong phát triển phần]]