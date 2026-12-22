---
type: note
aliases:
- Quantization Degradation
- Capability-Specific Impact
- NLG Evaluation
- AlignScore
- Grammar Error Rate
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
updated: '2026-12-22'
---

# Sự suy giảm không đồng đều các năng lực ngôn ngữ khi lượng hóa LLM

> 🔬 Nghiên cứu · 1 nguồn · 🗓 🆕 Mới 2026-12-15

## Điểm chính

- Lượng hóa LLM xuống thấp bit (4-bit, 2-bit) không làm suy giảm đều tất cả các kỹ năng ngôn ngữ mà tác động rất khác nhau tùy theo năng lực.
- Đánh giá 4 mô hình (Qwen 2.5-7B, Mistral 7B, Llama 3.1-8B, [[Radar — Ảnh hưởng của Độ Phổ biến Thực thể Đến Hành vi Từ chối Trả lời của LLM|Gemma-2]]-9B) trên 4 bài toán sinh ngôn ngữ tự nhiên (NLG) qua 92 điều kiện thử nghiệm.
- Tính nhất quán về sự thật (factual consistency) bền bỉ hơn cấu trúc ngữ pháp ở mức nén 4-bit (chỉ giảm trung bình 1.8%).
- Tác động lên ngữ pháp phụ thuộc vào kiến trúc: Qwen bị suy giảm ngữ pháp (+19% lỗi) trong khi Llama lại giảm lỗi ngữ pháp (-12.8%).

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Sự suy giảm không đồng đều các năng lực ngôn ngữ khi lượng hóa LLM (chi tiết)|Sự suy giảm không đồng đều các năng lực ngôn ngữ khi lượng hóa LLM — chi tiết]]

## Nguồn (1)
- [[2026-12-15_radar_Not_All_Linguistic_Capabilitie|Not All Linguistic Capabilities Degrade Equally Under Quantization]] · [link](https://arxiv.org/abs/2612.17349) · 📅 Mon, 14 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Độ lệch đánh giá của LLM trước câu hỏi chứa ngôn ngữ ẩn dụ]]
- [[Radar — Giảm ảo giác ở LLM lượng hóa bằng phương pháp QuantEL (chi tiết)]]
- [[Radar — Các nghiên cứu tối ưu hóa, nén và kiến trúc kỹ thuật của mô hình ngôn ngữ lớn (L]]
- [[Radar — LLM đa ngôn ngữ — ngôn ngữ ít tài nguyên, dịch máy, an toàn xuyên ngôn ngữ]]