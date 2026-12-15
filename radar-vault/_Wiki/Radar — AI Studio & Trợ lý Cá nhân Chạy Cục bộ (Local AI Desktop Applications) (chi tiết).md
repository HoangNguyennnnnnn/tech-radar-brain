---
source_count: 4
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
type: note
updated: 2026-12-03
---

# AI Studio & Trợ lý Cá nhân Chạy Cục bộ (Local AI Desktop Applications) — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — AI Studio & Trợ lý Cá nhân Chạy Cục bộ (Local AI Desktop Applications)]] · 4 nguồn · 🗓 2026-12-03

## Tổng hợp đầy đủ

Xu hướng chuyển dịch các công cụ AI phức tạp về vận hành cục bộ trên phần cứng cá nhân để đảm bảo tính [[Radar — Riêng tư trong AI — unlearning, rò rỉ của agent, suy luận trên dữ liệu mã hoá|riêng tư]] và không tốn phí đăng ký:
- **HeliosGen**: Ứng dụng desktop xây dựng quy trình AI visual pipeline. Người dùng nối các chuỗi prompt, mô hình, ảnh tham chiếu và tự động hóa trên một canvas vô hạn. Toàn bộ dữ liệu, lịch sử sinh ảnh/video và cài đặt được lưu trữ trong CSDL cục bộ mà không qua máy chủ trung gian.
- **Jarvis**: Trợ lý AI ưu tiên giao tiếp giọng nói, chạy hoàn toàn offline. Jarvis duy trì một đoạn ghi âm xoay vòng tạm thời để lắng nghe ngữ cảnh cuộc trò chuyện xung quanh và tham gia khi được gọi tên. Dữ liệu cá nhân và đồ thị tri thức được bảo mật trên máy, tự động loại bỏ thông tin nhạy cảm trước khi đưa vào bối cảnh mô hình.
- **Locally Uncensored**: Studio AI "tất cả trong một" dành cho desktop, không yêu cầu Docker hay cài đặt terminal phức tạp. Hỗ trợ trò chuyện, tạo hình ảnh/video cùng khung cửa sổ và tích hợp chế độ coding agent hiển thị khác biệt mã nguồn (diff) trước khi áp dụng.
- **Dyad**: Công cụ xây dựng ứng dụng AI mã nguồn mở chạy cục bộ. Người dùng tự mang API Key riêng (Bring Your Own Keys), hỗ trợ đa nền tảng (Mac/Windows), giúp loại bỏ sự phụ thuộc vào các dịch vụ tạo app AI trả phí độc quyền.
---
- **Jarvis (Bài 11):** Trợ lý AI desktop ưu tiên giọng nói, chạy offline với Ollama hoặc các máy chủ tương thích OpenAI trên macOS, Windows và Linux. Jarvis duy trì nhật ký và đồ thị kiến thức cục bộ, tự động che giấu (redact) dữ liệu nhạy cảm trước khi đưa vào context mô hình.
- **Locally Uncensored (Bài 30):** Studio AI mã nguồn mở miễn phí cho Windows và Linux. Tích hợp khả năng trò chuyện sinh ảnh/video cùng lúc và coding agent xem trước diff mã nguồn. Mọi tác vụ vận hành trực tiếp trên phần cứng máy tính mà không cần thiết lập dòng lệnh hay container.
- **Dyad (Bài 41):** Công cụ xây dựng ứng dụng bằng AI chạy local mã nguồn mở dành cho người dùng nâng cao. Cho phép người dùng tự mang API key cá nhân (BYOK) hoặc kết nối model local, giao diện tương tự Lovable hay Bolt nhưng đảm bảo riêng tư và không khóa chặt nhà cung cấp (vendor lock-in).

## Nguồn (4)
- [[2026-10-17_radar_SegFault42HeliosGen|SegFault42/HeliosGen]] · [link](https://github.com/SegFault42/HeliosGen)
- [[2026-10-16_radar_isairjarvis|isair/jarvis]] · [link](https://github.com/isair/jarvis)
- [[2026-10-11_radar_PurpleDoubleDlocally-uncensore|PurpleDoubleD/locally-uncensored]] · [link](https://github.com/PurpleDoubleD/locally-uncensored)
- [[2026-10-10_radar_dyad-shdyad|dyad-sh/dyad]] · [link](https://github.com/dyad-sh/dyad)