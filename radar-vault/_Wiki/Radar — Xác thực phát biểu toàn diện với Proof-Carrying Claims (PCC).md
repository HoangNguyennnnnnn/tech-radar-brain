---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-summary
aliases:
- Proof-Carrying Claims
- PCC
- Data Statements Verification
- Hallucination Prevention
- Claim Frame
updated: '2026-12-15'
status: draft
source_count: 1
---

# Xác thực phát biểu toàn diện với Proof-Carrying Claims (PCC)

> 📄 Thông tin · 1 nguồn · 🗓 🆕 Mới 2026-12-15

## Điểm chính

- PCC mở rộng cơ chế xác thực từ con số riêng lẻ (Proof-Carrying Numbers) sang toàn bộ phát biểu (claim) do LLM tạo ra khi trích dẫn số liệu thống kê.
- Mô hình viết một "khung phát biểu" (claim frame) trích dẫn các bản ghi dữ liệu chính thức, sau đó bộ dựng mã tự động (renderer) sẽ điền từ.
- Phát biểu chỉ được chấp nhận nếu vượt qua 5 bước kiểm tra cơ học; từ nối như "nhưng" chỉ xuất hiện khi điều kiện logic thỏa mãn.
- Xác thực không tốn lượt gọi mô hình nào, chạy được trên cả văn bản luồng (streamed answers), đạt tỷ lệ chấp nhận 87%-95% ngay lần thử đầu tiên trên 4 mô hình.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Xác thực phát biểu toàn diện với Proof-Carrying Claims (PCC) (chi tiết)|Xác thực phát biểu toàn diện với Proof-Carrying Claims (PCC) — chi tiết]]

## Nguồn (1)
- [[2026-12-15_radar_Proof-Carrying_Claims_Claim-Le|Proof-Carrying Claims: Claim-Level Verification for LLM Data Statements]] · [link](https://arxiv.org/abs/2612.18116) · 📅 Mon, 14 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Khung xác thực tin tức web PA-FC dựa trên thông tin nguồn và dòng dữ liệu]]
- [[Radar — Bẫy hoàn thành sớm ở các mô hình ngôn ngữ gọi công cụ]]