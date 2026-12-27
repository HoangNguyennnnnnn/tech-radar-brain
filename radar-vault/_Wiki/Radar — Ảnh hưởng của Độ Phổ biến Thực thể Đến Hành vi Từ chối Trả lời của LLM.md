---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- PopQA
- Abstention Behavior
- Entity Popularity
- Llama-3.1
- Gemma-2
- Unknown Facts
updated: '2026-12-27'
status: draft
source_count: 1
---

# Ảnh hưởng của Độ Phổ biến Thực thể Đến Hành vi Từ chối Trả lời của LLM

> 🔬 Nghiên cứu · 1 nguồn · 🗓 🆕 Mới 2026-12-18

## Điểm chính

- Khả năng nói "Tôi không biết" (abstention) của LLM phụ thuộc mạnh mẽ vào độ phổ biến của thực thể (lượt xem trang Wikipedia) hơn là việc mô hình có thực sự nắm giữ dữ liệu đó hay không.
- Đối với các sự thật mô hình KHÔNG biết, Llama-3.1-8B từ chối trả lời ở 71% câu hỏi về thực thể ít phổ biến, nhưng chỉ từ chối 18% ở các thực thể phổ biến.
- Đối với các sự thật mô hình BẠN BIẾT ĐÚNG, tỷ lệ từ chối vẫn là 61% cho thực thể ít phổ biến và giảm xuống 0.3% cho thực thể phổ biến.
- Hiện tượng này nhất quán trên cả Gemma-2-9B và khi sử dụng các câu gợi ý mời gọi từ chối.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Ảnh hưởng của Độ Phổ biến Thực thể Đến Hành vi Từ chối Trả lời của LLM (chi tiết)|Ảnh hưởng của Độ Phổ biến Thực thể Đến Hành vi Từ chối Trả lời của LLM — chi tiết]]

## Nguồn (1)
- [[2026-12-18_radar_Does_a_Language_Model_Say_I_Do|Does a Language Model Say "I Don't Know" Because It Lacks the Fact, or Because the Entity Is Obscure?]] · [link](https://arxiv.org/abs/2612.26014) · 📅 Thu, 17 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Giám sát kích hoạt định hướng câu hỏi SafeJev cho LLM]]