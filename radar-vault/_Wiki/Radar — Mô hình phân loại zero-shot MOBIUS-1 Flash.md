---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-summary
aliases: ["MOBIUS-1 Flash", "Loop Transformer", "Zero-Shot Classification", "Decision Bench"]
updated: '2026-12-30'
status: draft
source_count: 1
---

# Mô hình phân loại zero-shot MOBIUS-1 Flash

> 📄 Thông tin · 1 nguồn · 🗓 🆕 Mới 2026-12-30

## Điểm chính

- MOBIUS-1 Flash là mô hình Loop Transformer chuyên cho nhiệm vụ ra quyết định và phân loại zero-shot nổi bật trên Hugging Face.
- Kiến trúc "lặp" (loop): chạy 12 lớp giữa của mạng thêm 1 lần nữa (tổng 44 lớp độ sâu trong mô hình 32 lớp).
- Đạt 93,1% điểm số trên Decision Bench, vượt qua Claude Sonnet 5, GPT-5.6 Luna và GLM-5.3-Flash.
- Khả năng xử lý song song: hỗ trợ tới 64 câu hỏi trong 222 ms và tối đa 4.096 câu hỏi trong một yêu cầu.
- Tích hợp chỉ số tự đánh giá độ tin cậy (confidence score) và hỗ trợ 9 dạng câu hỏi khác nhau.
- Yêu cầu phần cứng thấp: dung lượng 6.4 GiB ở định dạng INT4, chạy vừa trên card đồ họa 12 GB.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Mô hình phân loại zero-shot MOBIUS-1 Flash (chi tiết)|Mô hình phân loại zero-shot MOBIUS-1 Flash — chi tiết]]

## Nguồn (1)
- [[2026-12-30_radar_vllm-srmobius-1-flash_model_ze|vllm-sr/mobius-1-flash — model zero-shot-classification đang nổi trên Hugging Face]] · [link](https://huggingface.co/vllm-sr/mobius-1-flash) · 📅 2026-12-28T01:36:24.000Z

## Liên quan
- [[Radar — Mô hình robot nền tảng DM1-Flash cho thao tác khéo léo]]