---
source_count: 6
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-04
---

# Bảo mật & Kiểm soát AI Agent — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Bảo mật & Kiểm soát AI Agent]] · 6 nguồn · 🗓 2026-12-04

## Tổng hợp đầy đủ

Khi [[AI Agent]] ngày càng có quyền truy cập sâu vào hệ thống, vấn đề bảo mật trở nên cấp thiết. **[[Radar — Bảo mật & Kiểm soát AI Agent|Sandbox Runtime]]** của Anthropic cho phép thực thi các tiến trình của Agent trong môi trường bị cô lập, ngăn chặn việc truy cập trái phép vào tệp tin nhạy cảm. **[[Radar — Bảo mật & Kiểm soát AI Agent|Hallmark]]** giải quyết vấn đề chất lượng bằng cách kiểm soát các tiêu chuẩn thiết kế, đảm bảo đầu ra của Agent đạt chuẩn thẩm mỹ. Ngoài ra, các Gateway như **Shepherd Model Gateway (SMG)** và **Otari** cung cấp lớp bảo vệ cho doanh nghiệp, giúp quản lý tập trung các khóa API, ngân sách và giám sát hành vi của Agent trước khi chúng tương tác với các mô hình bên ngoài.

**🔄 Bổ sung 2026-12-04:**
1 bài arXiv (3/12) về rào chắn an toàn của agent theo ngữ cảnh.

- Đánh giá rào chắn an toàn của agent trong đúng [[Radar — Bảo mật & Kiểm soát AI Agent|ngữ cảnh triển khai]], vì kết quả benchmark tĩnh không chuyển được sang môi trường sản xuất [[2026-12-03_radar_Guardrailing_in_Context_How_Ag|nguồn]]

## Nguồn (6)
- [[2026-12-03_radar_Guardrailing_in_Context_How_Ag|Guardrailing in Context: How Agentic Behavior with Policy Design Protects Users in Context]] · [link](https://arxiv.org/abs/2612.02844) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-10-26_radar_anthropicssandbox-runtime|anthropics/sandbox-runtime]] · [link](https://github.com/anthropics/sandbox-runtime)
- [[2026-10-26_radar_Nutlopehallmark|Nutlope/hallmark]] · [link](https://github.com/Nutlope/hallmark)
- [[2026-10-21_radar_smg-projectsmg|smg-project/smg]] · [link](https://github.com/smg-project/smg)
- [[2026-10-20_radar_mozilla-aiotari|mozilla-ai/otari]] · [link](https://github.com/mozilla-ai/otari)
- [[2026-10-18_radar_googleartemis|google/artemis]] · [link](https://github.com/google/artemis)