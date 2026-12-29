---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- Looped Language Models
- Compositionality Gap
- Latent Two-Hop Reasoning
- Ouro
- Huginn
updated: '2026-12-29'
status: draft
source_count: 1
---

# Hạn chế suy luận hai bước ở các mô hình ngôn ngữ lặp (Looped Language Models)

> 🔬 Nghiên cứu · 1 nguồn · 🗓 🆕 Mới 2026-12-29

## Điểm chính

- Kiểm thử giả định liệu kiến trúc lặp (looped language models - lặp lại cùng một chồng tầng R lần) có giải quyết được khoảng cách hợp thành (compositionality gap) trong suy luận 2 bước hay không.
- Thử nghiệm trên 52.827 truy vấn thực tế với các họ mô hình lặp mở Ouro (1.4B/2.6B) và Huginn (3.5B).
- Kết quả: việc tăng số vòng lặp chỉ giúp tăng độ chính xác của tri thức đơn lẻ (single-hop), nhưng hoàn toàn thất bại trong suy luận hợp thành 2 bước (latent 2-hop).
- Nguyên nhân: mỗi vòng lặp tự tính toán lại dự đoán từ tiền tố gợi ý ban đầu thay vì tái sử dụng trạng thái ở vị trí cuối của vòng lặp trước.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Hạn chế suy luận hai bước ở các mô hình ngôn ngữ lặp (Looped Language Models) (chi tiết)|Hạn chế suy luận hai bước ở các mô hình ngôn ngữ lặp (Looped Language Models) — chi tiết]]

## Nguồn (1)
- [[2026-12-15_radar_Depth_Without_Composition_Why_|Depth Without Composition: Why Pretrained Looped Language Models Fail Latent Two-Hop Reasoning]] · [link](https://arxiv.org/abs/2612.17704) · 📅 Mon, 14 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Lỗi lặp chuỗi ở mô hình suy luận Neutrino-2 nén nhỏ]]
- [[Radar — Lỗi lặp chuỗi ở mô hình suy luận Neutrino-2 nén nhỏ (chi tiết)]]
- [[Radar — Mô hình looped và recurrent-depth — lặp lớp để suy luận nhiều hơn mỗi token (chi tiết)]]