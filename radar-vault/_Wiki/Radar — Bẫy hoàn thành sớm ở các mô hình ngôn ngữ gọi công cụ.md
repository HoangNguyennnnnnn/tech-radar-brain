---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-summary
aliases:
- Tool-Calling LLMs
- Premature Completion
- Residual Stream
- Reachability Judgment
- Feature Space
updated: '2026-12-23'
status: draft
source_count: 1
---

# Bẫy hoàn thành sớm ở các mô hình ngôn ngữ gọi công cụ

> ⚠️ Vấn đề · 1 nguồn · 🗓 🆕 Mới 2026-12-15

## Vấn đề

- LLM khi gọi công cụ external rất dễ bị đánh lừa bởi tiến trình cục bộ (local progress), dẫn đến việc vội vã tuyên bố đã hoàn thành nhiệm vụ dù mục tiêu chính chưa đạt được hoặc thiếu công cụ bắt buộc. · 🗓 2026-12-15
- Một hành động thực thi thành công nhưng sai kết quả cũng khiến mô hình ngộ nhận là đã xong công việc. · 🗓 2026-12-15

## Điểm chính

- Phát hiện véc-tơ hướng hoàn thành (completion direction) trong dòng dư thừa (residual stream) của LLM gọi công cụ.
- Thành công ở các bước phụ kích hoạt sớm hướng hoàn thành này, khiến mô hình dừng lại ngay cả khi bước quan trọng còn thiếu ngay trước mắt.
- Việc can thiệp tăng/giảm véc-tơ này trong không gian đặc trưng chứng minh mối liên hệ trực tiếp giữa thành công cục bộ và sự cam kết hoàn thành sớm.
- Ức chế hướng tính toán này giúp giảm tình trạng tuyên bố hoàn thành ẩu mà không ảnh hưởng đến khả năng dừng đúng lúc khi nhiệm vụ thực sự xong.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Bẫy hoàn thành sớm ở các mô hình ngôn ngữ gọi công cụ (chi tiết)|Bẫy hoàn thành sớm ở các mô hình ngôn ngữ gọi công cụ — chi tiết]]

## Nguồn (1)
- [[2026-12-15_radar_When_Local_Progress_Misleads_R|When Local Progress Misleads: Reachability Judgment and Premature Completion in Tool-Calling Language Models]] · [link](https://arxiv.org/abs/2612.17897) · 📅 Mon, 14 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Can thiệp và dự báo hành vi trên mô hình ngôn ngữ đóng băng]]
- [[Radar — Xác thực phát biểu toàn diện với Proof-Carrying Claims (PCC)]]
- [[Radar — Nhược điểm và hạn chế trong hành vi, lập luận của mô hình ngôn ngữ lớn]]
- [[Radar — Hạn chế và sai số tồn tại trong đánh giá và thực thi của LLM]]