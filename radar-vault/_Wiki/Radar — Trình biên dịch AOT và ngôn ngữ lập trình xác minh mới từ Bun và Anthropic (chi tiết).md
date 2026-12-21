---
source_count: 2
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-12-21
---

# Trình biên dịch AOT và ngôn ngữ lập trình xác minh mới từ Bun và Anthropic — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Trình biên dịch AOT và ngôn ngữ lập trình xác minh mới từ Bun và Anthropic]] · 2 nguồn · 🗓 2026-12-21

## Tổng hợp đầy đủ

[[Radar — Trình biên dịch AOT và ngôn ngữ lập trình xác minh mới từ Bun và Anthropic|Bun 1.5]] chính thức ra mắt, đánh dấu lần đầu tiên một môi trường thực thi (runtime) JavaScript hỗ trợ chính thức trình biên dịch AOT (Ahead-Of-Time). Anthropic đã đưa Bun 1.5 vào công cụ Claude Code, ghi nhận mức giảm 40% mức sử dụng bộ nhớ và CPU, khởi động nhanh hơn 20% và giảm 22% kích thước tệp thực thi. Các thử nghiệm độc lập cho thấy ứng dụng Express khởi động nhanh hơn 3,5 lần và ứng dụng Hono khởi động nhanh hơn 13,5 lần so với Node.js 26.

Song song đó, đội ngũ nghiên cứu của Anthropic cũng giới thiệu Rattle, một [[Radar — Ngôn ngữ lập trình mới — Truss cho agent, Type-C, và Advent of Code 2026|ngôn ngữ lập trình]] phụ thuộc kiểu (dependently typed) có cú pháp tương tự Rust. Rattle đi kèm bộ biên dịch được xác minh toán học (verified compiler) nhắm đến hệ điều hành x86-64 Linux. Mã nguồn của dự án đi kèm bản giải nén zlib chạy nhanh hơn 1,5 lần so với libdeflate và một mô hình vi xử lý boot được hệ điều hành Linux. Rattle hiện phát hành dưới dạng xem trước nghiên cứu (Apache 2.0) và chưa được kiểm toán bảo mật cho sản xuất.

---

## Nguồn (2)
- [[2026-12-21_radar_Anthropics_Bun_15_adds_AOT_com|Anthropic's Bun 1.5 adds AOT compiler, cuts Claude Code memory and CPU by 40%]] · [link](https://digestai.news/story/anthropic-s-bun-1-5-adds-aot-compiler-cuts-claude-code-memory-and-cpu?utm_source=rss) · 📅 Sun, 20 Dec 2026 18:55:01 GMT
- [[2026-12-20_radar_Anthropic_releases_Rattle_a_ve|Anthropic releases Rattle, a verified Rust-like language for AI-era code]] · [link](https://digestai.news/story/anthropic-releases-rattle-a-rust-like-language-for-verified-code?utm_source=rss) · 📅 Fri, 18 Dec 2026 16:15:01 GMT