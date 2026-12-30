---
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-12-29
---

# Công cụ kiểm tra chính tả ngoại tuyến LocalGrammarGuard — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Công cụ kiểm tra chính tả ngoại tuyến LocalGrammarGuard]] · 1 nguồn · 🗓 2026-12-29

## Tổng hợp đầy đủ

[[Radar — Công cụ kiểm tra chính tả ngoại tuyến LocalGrammarGuard|LocalGrammarGuard]] v1.0.0 (tài khoản kathaleenprahm) là công cụ kiểm tra chính tả, ngữ pháp và phong cách viết văn bản hoạt động hoàn toàn cục bộ trên máy tính cá nhân. Khác với các công cụ như Grammarly Desktop truyền tải dữ liệu phím gõ về máy chủ đám mây, [[Radar — Công cụ kiểm tra chính tả ngoại tuyến LocalGrammarGuard|LocalGrammarGuard]] vận hành trong môi trường cách ly (air-gapped) trên CPU nhằm loại bỏ rủi ro rò rỉ mã nguồn, email hay tài liệu bảo mật. 

Công cụ được viết bằng thư viện chuẩn của Python (standard library), cho thời gian phản hồi dưới 1 miligiây. Người dùng có thể truyền chuỗi văn bản trực tiếp qua dòng lệnh hoặc sử dụng cờ `--clipboard` để quét và sửa lỗi ngữ pháp, khoảng trắng dư thừa, lỗi chính tả từ bộ nhớ tạm một cách nhanh chóng.

---

## Nguồn (1)
- [[2026-12-29_radar_kathaleenprahmLocal-grammar-gu|kathaleenprahm/Local-grammar-guard]] · [link](https://github.com/kathaleenprahm/Local-grammar-guard) · 📅 2026-12-28T16:11:05Z