---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- Biological LLMs
- ESM-2
- Weight Inspection
- Clade Identification
- Sequence Period
updated: '2026-12-27'
status: draft
source_count: 1
---

# Suy luận đặc tính mạng sinh học trực tiếp từ trọng số mô hình

> 🔬 Nghiên cứu · 1 nguồn · 🗓 🆕 Mới 2026-12-27

## Điểm chính

- AI Agent có thể suy luận các đặc tính của mạng nơ-ron sinh học (như loài đóng góp dữ liệu, tác vụ, motif) chỉ từ việc đọc trọng số thô.
- Thử nghiệm trên môi trường Python sandbox không có kết nối Internet và không chạy forward pass.
- Claude Opus 5.5 xếp hạng đúng 100% (54/54) các checkpoint và xác định đúng dạng chỉnh sửa ở 69/72 trường hợp từ trọng số bị xáo trộn.
- Với 1 tham chiếu có nhãn mỗi ngành (clade), độ chính xác nhận diện ngành sinh học của các LLM tăng từ 6-50% lên 92-100%.
- Opus 5.5 khôi phục 99.6% phân bổ axit amin bị xáo trộn và 85% head chú ý quan trọng trên mô hình ESM-2 lớn nhất.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Suy luận đặc tính mạng sinh học trực tiếp từ trọng số mô hình (chi tiết)|Suy luận đặc tính mạng sinh học trực tiếp từ trọng số mô hình — chi tiết]]

## Nguồn (1)
- [[2026-12-27_radar_What_Language_Model_Agents_Can|What Language Model Agents Can Infer from the Weights of DNA and Protein Models]] · [link](https://arxiv.org/abs/2612.39780) · 📅 Sat, 26 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Sáng kiến phát hiện và kiểm chứng khám phá sinh học Claude Conjectures]]
- [[Radar — Chỉnh sửa trọng số trực tiếp (WSP) bằng AI Agent để khắc phục lỗi biểu diễn]]
- [[Radar — Nghiên cứu và Đánh giá mô hình AI]]