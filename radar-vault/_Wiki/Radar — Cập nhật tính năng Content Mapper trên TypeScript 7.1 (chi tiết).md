---
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-12-21
---

# Cập nhật tính năng Content Mapper trên TypeScript 7.1 — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Cập nhật tính năng Content Mapper trên TypeScript 7.1]] · 1 nguồn · 🗓 2026-12-21

## Tổng hợp đầy đủ

Phiên bản nâng cấp [[Radar — Cập nhật tính năng Content Mapper trên TypeScript 7.1|TypeScript 7.1]] đã ra mắt với tính năng quan trọng: [[Radar — Cập nhật tính năng Content Mapper trên TypeScript 7.1|Content Mapper API]]. Đây là hệ thống plugin góc nhìn thứ nhất (first-party) được xây dựng trực tiếp vào trình biên dịch TypeScript. 

Với [[Radar — Cập nhật tính năng Content Mapper trên TypeScript 7.1|Content Mapper API]], các nhà phát triển công cụ không còn phải sử dụng các thủ thuật LSP (Language Server Protocol) phức tạp. Lập trình viên có thể import các định dạng tệp không phải TypeScript như `.sql`, `.toml` hay `.vue` trực tiếp vào mã nguồn `.ts`. Trình biên dịch vanilla TypeScript vẫn hiểu và thực hiện kiểm tra kiểu (type-checking) dữ liệu trả về một cách chính xác.

---

## Nguồn (1)
- [[2026-12-21_radar_TypeScripts_new_Content_Mapper|TypeScript's new Content Mapper API is a big deal]] · [link](https://colinhacks.com/essays/typescript-content-mappers) · 📅 Sun, 20 Dec 2026 07:48:49 +0000