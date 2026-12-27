---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- QNLP
- DisCoCat
- Hindi Sentiment Analysis
- Quantum Residual
- Quantum NLP
updated: '2026-12-27'
status: draft
source_count: 1
---

# Hiệu quả cấu trúc ngữ pháp trong Xử lý Ngôn ngữ Tự nhiên Lượng tử (QNLP)

> 🔬 Nghiên cứu · 1 nguồn · 🗓 🆕 Mới 2026-12-22

## Điểm chính

- Nghiên cứu thực nghiệm trên 700 câu tiếng Hindi nhằm kiểm tra xem cấu trúc ngữ pháp trong mô hình QNLP (dựa trên khung DisCoCat) có giúp cải thiện độ chính xác dự đoán hay không.
- 96 phép so sánh đối chiếu giữa mô hình lai (hybrid classifier) và mô hình từ vựng thuần túy (lexical classifier) không ghi nhận lợi ích rõ rệt từ ngữ pháp.
- Mô hình từ vựng cổ điển có điểm F1 vĩ mô chênh lệch không quá 0.01 so với các mô hình lượng tử lai.
- Mạch lượng tử chỉ mã hóa được từ 16 đến 26 mẫu tương tác riêng biệt; chỉ 13.4% đầu vào nằm trong vùng mạch lượng tử có thể làm thay đổi quyết định ban đầu.
- Trong chẩn đoán từ vựng đóng, mô hình lượng tử nhận thức ngữ pháp đạt độ chính xác 99.1% cho phân loại vai trò ngữ pháp, nhưng mô hình cặp từ cổ điển đạt 100%.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Hiệu quả cấu trúc ngữ pháp trong Xử lý Ngôn ngữ Tự nhiên Lượng tử (QNLP) (chi tiết)|Hiệu quả cấu trúc ngữ pháp trong Xử lý Ngôn ngữ Tự nhiên Lượng tử (QNLP) — chi tiết]]

## Nguồn (1)
- [[2026-12-22_radar_When_Does_Grammar_Help_Quantum|When Does Grammar Help Quantum Natural Language Processing? A Controlled Study of Hindi Sentiment and Negation]] · [link](https://arxiv.org/abs/2612.30698) · 📅 Mon, 21 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Đánh giá khả năng phát hiện ngôn từ thù ghét của các LLM nhỏ tiếng Tây Ban Nha]]
- [[Radar — Khả năng học cấu trúc điền ô trống của mô hình ngôn ngữ]]