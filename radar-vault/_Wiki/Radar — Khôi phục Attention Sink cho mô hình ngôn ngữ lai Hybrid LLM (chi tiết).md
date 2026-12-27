---
type: note
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
updated: '2026-12-27'
---

# Khôi phục Attention Sink cho mô hình ngôn ngữ lai Hybrid LLM — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Khôi phục Attention Sink cho mô hình ngôn ngữ lai Hybrid LLM]] · 1 nguồn · 🗓 2026-12-23

## Tổng hợp đầy đủ

Mô hình ngôn ngữ lai (Hybrid LLM) kết hợp giữa đệ quy tuyến tính kích thước cố định và [[Radar — Khôi phục Attention Sink cho mô hình ngôn ngữ lai Hybrid LLM|softmax attention]] nhằm giới hạn bộ nhớ KV-cache khi xử lý ngữ cảnh dài. Tuy nhiên, việc hủy bỏ các mục KV lịch sử trong khi duy trì trạng thái đệ quy khiến mô hình lai rơi vào các vòng lặp văn bản thảm hại.

Nghiên cứu trên 9 dòng mô hình lai phát hiện nguyên nhân: việc mang trạng thái qua ranh giới giải phóng KV-cache đã xóa mất điểm kích hoạt "Attention Sink" (vốn đòi hỏi một trạng thái tuyến tính ban đầu bằng 0 để tạo ra giá trị sink non-zero). Giải pháp **ReSink** can thiệp không cần huấn luyện (training-free): tính toán token ranh giới từ trạng thái bằng 0 để khôi phục Attention Sink, đồng thời truyền trạng thái chuỗi cho các token sau. ReSink vượt trội hơn các phương pháp khôi phục sink trước đó, duy trì khả năng sinh văn bản ổn định tới 1 triệu token và tích hợp trực tiếp vào các engine vLLM, SGLang.

---

## Nguồn (1)
- [[2026-12-23_radar_ReSink_Why_Retaining_Recurrent|ReSink: Why Retaining Recurrent State Breaks Attention Sinks in Hybrid LLM]] · [link](https://arxiv.org/abs/2612.32186) · 📅 Tue, 22 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Điều hướng khái niệm qua trạng thái lặp Hybrid Steering trong LLM]]