---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-12-29
status: draft
source_count: 1
---

# Hạn chế suy luận hai bước ở các mô hình ngôn ngữ lặp (Looped Language Models) — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Hạn chế suy luận hai bước ở các mô hình ngôn ngữ lặp (Looped Language Models)]] · 1 nguồn · 🗓 2026-12-29

## Tổng hợp đầy đủ

Các mô hình ngôn ngữ thông thường hay gặp phải hiện tượng "compositionality gap": ghi nhớ hai thực thể đơn lẻ $A \rightarrow B$ và $B \rightarrow C$ nhưng thất bại khi kết nối thành $A \rightarrow C$ trong một lượt xử lý. Mô hình ngôn ngữ lặp (Looped LLMs) được kỳ vọng sẽ giải quyết rào cản này bằng cách cho phép hidden state chạy lặp qua cùng một chồng tầng nhiều lần để giải quyết thực thể trung gian. Nghiên cứu (arXiv:2612.17704v1) đã chứng minh kỳ vọng này là không chính xác.

Thử nghiệm trên hai họ mô hình lặp Ouro và Huginn với hơn 52.000 câu hỏi thực tế và các dữ liệu tổng hợp cho thấy: dù tăng số lượt lặp $R$, độ chính xác hợp thành 2 bước vẫn rơi về gần mức 0 đối với các truy vấn không xuất hiện đồng thời. Phân tích can thiệp nhân quả giải thích lý do thất bại: thay vì lấy trạng thái ẩn đã giải mã của thực thể trung gian ở cuối vòng lặp trước để suy luận bước tiếp theo, các vòng lặp sau lại tái tính toán lại biểu diễn từ các token tiền tố gốc (prompt-prefix), khiến thông tin trung gian không thể thúc đẩy bước suy luận thứ hai.

---

## Nguồn (1)
- [[2026-12-15_radar_Depth_Without_Composition_Why_|Depth Without Composition: Why Pretrained Looped Language Models Fail Latent Two-Hop Reasoning]] · [link](https://arxiv.org/abs/2612.17704) · 📅 Mon, 14 Dec 2026 00:00:00 -0500
