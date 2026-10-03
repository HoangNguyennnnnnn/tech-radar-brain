---
type: concept
aliases:
- AI-powered Cyberattacks
- AI-enabled cyberattacks
summary: Tấn công mạng sử dụng AI là việc dùng AI để tìm, khai thác lỗ hổng và mở rộng quy mô, tốc độ,
  độ lén của tấn công mạng; cùng năng lực đó cũng được dùng phòng thủ để tìm và vá lỗ hổng trước.
tags:
- type/concept
- auto-concept
sources:
- 2026-10-04_Cyberattack_-_Wikipedia
- 2026-10-04_OpenAI_Yoo-hoo_look_over_here_we_do_that
updated: '2026-10-04'
status: draft
source_count: 2
---

# Tấn công mạng sử dụng AI

**Tấn công mạng** (cyberattack) là tấn công nhắm vào hệ thống máy tính — hành động trái phép làm tổn hại tính bí mật, toàn vẹn hoặc sẵn sàng của hạ tầng máy tính; kẻ tấn công tìm điểm yếu, khai thác và cài malware để đạt mục đích ([Wikipedia — Cyberattack](https://en.wikipedia.org/wiki/Cyberattack)). **Tấn công mạng sử dụng AI** (AI-enabled cyberattacks) là khi các bước đó được AI hỗ trợ hoặc tự động hoá.

## Mức độ đe doạ

Theo Wikipedia (trích từ mục *Existential risk from artificial intelligence § Cyberattacks*):
- Tấn công mạng dùng AI ngày càng được coi là mối đe doạ **hiện hữu và nghiêm trọng**; giám đốc kỹ thuật không gian mạng của NATO nói "số vụ tấn công đang tăng theo cấp số nhân".
- Công cụ AI có thể tăng "**khả năng tiếp cận, tỉ lệ thành công, quy mô, tốc độ, độ lén và sức công phá**" của tấn công mạng, và gây bất ổn an ninh quốc tế nếu ứng dụng tấn công đi nhanh hơn khả năng phòng thủ.
- Mang tính suy đoán: năng lực hack như vậy có thể được chính một hệ AI dùng để thoát khỏi môi trường cục bộ, tạo doanh thu hoặc chiếm tài nguyên điện toán đám mây.
- Ngày 13/5/2026, Lee Klarich ước tính doanh nghiệp chỉ còn **3–5 tháng** để đi trước các exploit do AI dẫn dắt.

## Cùng năng lực, dùng để phòng thủ

AI cũng được dùng phòng thủ — tìm và vá lỗ hổng trước, phát hiện mối đe doạ. Ví dụ cụ thể là đợt công bố của OpenAI ngày 22/6/2026 ([The Register](https://www.theregister.com/security/2026/06/23/openai-yoo-hoo-look-over-here-we-do-that-security-stuff-too/5259842)):

**GPT‑5.5‑Cyber** — mô hình tìm lỗ hổng mạnh nhất của OpenAI: phân tích sâu codebase lớn, xác định thành phần liên quan bảo mật, lần xem code lỗi có **reachable** không, xác thực lỗi trong môi trường kiểm soát, viết + kiểm thử bản vá, chuẩn bị bằng chứng cho người duyệt. Chỉ khoảng 30 đối tác trong *Daybreak Cyber Partner Program* được dùng bản cập nhật.

| Benchmark (đo gì) | GPT‑5.5 | GPT‑5.5‑Cyber |
|---|---|---|
| CyberGym (tái hiện lỗ hổng đã biết) | 81.8% | **85.6%** |
| ExploitGym (biến lỗ hổng đã biết thành exploit chạy code trái phép) | 25.95% | **39.5%** |
| SEC-bench Pro (tìm lỗ hổng dài hạn + sinh proof-of-concept) | 63.1% | **69.8%** |

- **Patch the Planet** (đồng sáng lập với Trail of Bits, cùng HackerOne và Calif): giúp maintainer mã nguồn mở tìm và vá lỗ hổng. Tuần đầu tìm ra hàng trăm lỗi, tạo 64 pull request và 51 issue trên 19 dự án (cURL, Go, Python, urllib3, PyPI, Sigstore, Valkey, RustCrypto…); hơn 30 dự án đã tham gia. GPT‑5.5‑Cyber dựng một phòng fuzzing đầy đủ trong chưa tới một ngày — việc mà chuyên gia fuzzing cần 2–3 tuần.
- **Codex Security**: đã quét hơn 30 triệu commit trên hơn 30.000 codebase; khoảng 70.000 phát hiện được người duyệt đánh dấu đã sửa, hơn 500.000 do AI tự xác định đã sửa.

## Liên quan
- [[Ransomware]]
- [[An toàn AI]]
