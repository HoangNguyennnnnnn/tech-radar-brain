---
aliases:
- Subliminal Traces
- Trait Meaning
- Qwen3-4B
- Llama-3.2
- Hidden Representations
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
type: note
updated: '2026-12-29'
---

# Dấu vết ngầm mang ý nghĩa thuộc tính trong mô hình ngôn ngữ lớn

> 🔬 Nghiên cứu · 1 nguồn · 🗓 🆕 Mới 2026-12-29

## Điểm chính

- Phát hiện các mô hình ngôn ngữ để lại "dấu vết ngầm" (subliminal traces) mang ý nghĩa ngữ nghĩa của đặc tính trong dữ liệu đầu ra mà không cần nhắc trực tiếp đến đặc tính đó.
- Thử nghiệm gán đặc tính "yêu thích một động vật" cho Qwen3-4B và Llama-3.2-3B rồi yêu cầu mô hình tiếp tục chuỗi số có 3 chữ số.
- Động vật càng nặng thì chuỗi số mô hình sinh ra càng lớn (hệ số tương quan r = 0,69 và 0,63 với log khối lượng cơ thể).
- Tín hiệu ngữ nghĩa này truyền qua các muộn attention head (trên Qwen) hoặc đến sớm từ mid-[[Radar — Bảo mật, Quyền riêng tư và Mạng|network]] và ghi ra ở MLP cuối (trên Llama).

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Dấu vết ngầm mang ý nghĩa thuộc tính trong mô hình ngôn ngữ lớn (chi tiết)|Dấu vết ngầm mang ý nghĩa thuộc tính trong mô hình ngôn ngữ lớn — chi tiết]]

## Nguồn (1)
- [[2026-12-29_radar_Love_an_Elephant_Write_Larger_|Love an Elephant, Write Larger Numbers: Subliminal Traces Carry the Meaning of a Trait]] · [link](https://arxiv.org/abs/2612.40074) · 📅 2026-12-28T00:00:00.000Z

## Liên quan
- [[Radar — Phân biệt tuyến công khai và tuyến riêng tư trong hoạch định ẩn của mô hình]]