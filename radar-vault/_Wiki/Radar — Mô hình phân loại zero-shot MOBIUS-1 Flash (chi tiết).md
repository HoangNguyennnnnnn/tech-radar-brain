---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
updated: '2026-12-30'
status: draft
source_count: 1
---

# Mô hình phân loại zero-shot MOBIUS-1 Flash — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Mô hình phân loại zero-shot MOBIUS-1 Flash]] · 1 nguồn · 🗓 2026-12-30

## Tổng hợp đầy đủ

MOBIUS-1 Flash là mô hình phân loại zero-shot đang thu hút sự chú ý trên Hugging Face nhờ kiến trúc Loop Transformer độc đáo. Thay vì chỉ duyệt qua các lớp mạng một lần như mô hình thông thường, MOBIUS-1 Flash cho phép 12 lớp ở giữa chạy lặp lại lần thứ hai với cùng trọng số, giúp mô hình tăng độ sâu xử lý lên 44 lớp thực tế dù kích thước gốc chỉ 32 lớp.

Trong các thử nghiệm trên bộ benchmark Decision Bench, mô hình đạt độ chính xác 93,1% (bản BF16), vượt mặt nhiều mô hình lớn như Claude Sonnet 5 hay GPT-5.6 Luna. MOBIUS-1 Flash có khả năng đưa ra điểm số tự tin cho câu trả lời, hỗ trợ đa dạng 9 định dạng đầu ra (từ Yes/No, khoanh vùng Box, đến theo dõi Track). Mô hình tối ưu hóa cực tốt cho hạ tầng phần cứng khi bản nén INT4 chỉ chiếm 6,4 GiB VRAM, hoạt động mượt mà trên các card đồ họa phổ thông 12 GB.

---

## Nguồn (1)
- [[2026-12-30_radar_vllm-srmobius-1-flash_model_ze|vllm-sr/mobius-1-flash — model zero-shot-classification đang nổi trên Hugging Face]] · [link](https://huggingface.co/vllm-sr/mobius-1-flash) · 📅 2026-12-28T01:36:24.000Z

## Liên quan
- [[Radar — Mô hình robot nền tảng DM1-Flash cho thao tác khéo léo]]