---
aliases:
- FreeLLMAPI
- RTK
- Caveman
- MTPLX
- Speculative Decoding
source_count: 4
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-summary
type: note
updated: '2026-08-21'
---

# Tối ưu hóa chi phí và hiệu năng LLM

> 📄 Thông tin · 4 nguồn · 🗓 🆕 Mới 2026-08-21

## Điểm chính

- FreeLLMAPI gộp các gói miễn phí của 28 nhà cung cấp LLM thành một cổng API duy nhất tương thích với OpenAI, cung cấp tới 4 tỷ token/tháng.
- RTK là proxy CLI viết bằng Rust giúp cắt giảm 60-90% lượng token đầu ra từ các lệnh shell trước khi gửi tới LLM.
- [[Radar — Tối ưu hóa Context và Token cho AI Coding Agents|Caveman]] 2 giảm 65% lượng token tiêu thụ bằng cách tối ưu hóa prompt (nói chuyện kiểu "người tiền sử") và nén dữ liệu đầu vào.
- [[Radar — Tối ưu hóa LLM & Xử lý âm thanh trên Apple Silicon|MTPLX]] tăng tốc độ chạy [[Radar — Tối ưu hóa và Hiệu suất LLM cục bộ|LLM cục bộ]] trên Apple Silicon lên gấp đôi nhờ công nghệ suy luận suy đoán đa token ([[Radar — Tối ưu hóa Phần cứng, Suy luận và Xử lý Tài liệu AI|MTP]] Speculative Decoding).

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Tối ưu hóa chi phí và hiệu năng LLM (chi tiết)|Tối ưu hóa chi phí và hiệu năng LLM — chi tiết]]

## Nguồn (4)
- [[2026-08-21_radar_tashfeenahmedfreellmapi|tashfeenahmed/freellmapi]] · [link](https://github.com/tashfeenahmed/freellmapi)
- [[2026-08-21_radar_rtk-airtk|rtk-ai/rtk]] · [link](https://github.com/rtk-ai/rtk)
- [[2026-08-21_radar_JuliusBrusseecaveman|JuliusBrussee/caveman]] · [link](https://github.com/JuliusBrussee/caveman)
- [[2026-08-20_radar_youssofalMTPLX|youssofal/MTPLX]] · [link](https://github.com/youssofal/MTPLX)

## Liên quan
- [[Radar — Cổng kết nối API và Tối ưu hóa chi phí LLM]]
- [[Radar — Cổng kết nối, Tối ưu hóa Token và Quản lý Hạ tầng Tính toán LLM (LLM Gateways]]
- [[Radar — Tối ưu hóa và Hiệu suất LLM cục bộ (chi tiết)]]