---
source_count: 5
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-11-02
---

# Hạ tầng Nền tảng Web, CMS và Quản lý Dự án Phối hợp AI — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Hạ tầng Nền tảng Web, CMS và Quản lý Dự án Phối hợp AI]] · 5 nguồn · 🗓 2026-11-02

## Tổng hợp đầy đủ

Hạ tầng quản lý mã nguồn và triển khai ứng dụng tích hợp Agent sâu hơn vào quy trình phát triển:
- **It's a Plan** (Bài 60): Phần mềm quản lý dự án tự host (thay thế Linear, Jira, Plane). [[AI Agent]] được tích hợp như một đồng nghiệp bình thường: có vai trò, phân quyền, được giao việc trên bảng task và tương tác qua REST API, webhooks, MCP.
- **PR-Agent** (Bài 2): Dự án mã nguồn mở đánh giá mã nguồn ([[Radar — Giao thức git-signoff xác thực trách nhiệm người lập trình|code review]]) tự động bằng AI từ Qodo. Tích hợp trực tiếp với GitHub, GitLab, Bitbucket và Azure [[Radar — Hệ sinh thái Công cụ và Hạ tầng Mã nguồn Mở cho DevOps và Kubernetes|DevOps]] (chuyển đổi namespace [[Radar — Công cụ phát triển & Hạ tầng phần mềm|Docker]] Hub sang `pragent/pr-agent` từ bản 0.34.2).
- **[[Radar — Hạ tầng Nền tảng Web, CMS và Quản lý Dự án Phối hợp AI|EmDash CMS]]** (Bài 57): Nền tảng CMS TypeScript dựa trên Astro, được thiết kế là thế hệ kế thừa của WordPress. Chạy trên Cloudflare (D1, R2, Workers) hoặc Node.js/SQLite; các plugin chạy trong môi trường lập trình cô lập Worker cách ly bảo mật.
- **Coolify** (Bài 26): Nền tảng PaaS mã nguồn mở tự host thay thế Vercel/Heroku. Cho phép triển khai ứng dụng, cơ sở dữ liệu và hơn 360 dịch vụ 1-click trên máy chủ cá nhân thông qua kết nối SSH.
- **Medusa** (Bài 31): Nền tảng thương mại điện tử mã nguồn mở dành cho nhà phát triển và Agent, hỗ trợ xây dựng hệ thống B2B, DTC, marketplace với bộ khung logic quản lý sản phẩm, giỏ hàng, đơn hàng và thanh toán.

---

## Nguồn (5)
- [[2026-11-02_radar_The-PR-Agentpr-agent|The-PR-Agent/pr-agent]] · [link](https://github.com/The-PR-Agent/pr-agent)
- [[2026-10-27_radar_coollabsiocoolify|coollabsio/coolify]] · [link](https://github.com/coollabsio/coolify)
- [[2026-10-26_radar_medusajsmedusa|medusajs/medusa]] · [link](https://github.com/medusajs/medusa)
- [[2026-10-22_radar_emdash-cmsemdash|emdash-cms/emdash]] · [link](https://github.com/emdash-cms/emdash)
- [[2026-10-21_radar_croffasiaitsaplan|croffasia/itsaplan]] · [link](https://github.com/croffasia/itsaplan)