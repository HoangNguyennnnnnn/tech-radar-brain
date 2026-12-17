---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
updated: '2026-12-17'
status: draft
source_count: 3
---

# Kiến trúc Mô hình Quyết định Không Sinh văn bản — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Kiến trúc Mô hình Quyết định Không Sinh văn bản]] · 3 nguồn · 🗓 2026-12-17

## Tổng hợp đầy đủ

NVIDIA phát hành Nemotron 3.5 Decision (15/12/2026), mô hình mã nguồn mở 8.49 tỷ tham số chuyên biệt cho các tác vụ định tuyến (routing), lựa chọn công cụ và đánh giá mức độ khẩn cấp. Khác với LLM thông thường, Nemotron 3.5 Decision không sinh ra văn bản tự hồi quy mà trả về cấu trúc JSON trực tiếp. Mô hình được phát hành dưới hai phiên bản checkpoint: BF16 (17 GB) và NVFP4 (7.09 GB cho kiến trúc Blackwell). Chế độ Throughput mode mã hóa dữ liệu đầu vào một lần để trả lời đồng thời nhiều câu hỏi, giúp tối ưu tốc độ xử lý trong môi trường sản xuất.

Cùng thuộc trường phái mô hình quyết định (Decision Models), bài báo 36 chứng minh một mô hình quyết định 4B bị đóng băng — chỉ trả về phân phối xác suất trên các tùy chọn được cung cấp — có thể giải thành công các bài toán logic phức tạp như Sudoku hay ZebraLogic khi kết hợp với bộ điều khiển ký hiệu (Symbolic Controller) quản lý trạng thái. Bài báo 37 tập trung vào tối ưu hóa câu từ mô tả tùy chọn (option descriptions) cho các mô hình quyết định thông qua các bộ tối ưu hóa tự động (như ReAPO, GEPA), ghi nhận mức tăng trưởng độ chính xác lên đến +15.6 điểm trên các tập dữ liệu chứa hàng trăm công cụ trùng lặp.

---

## Nguồn (3)
- [[2026-12-17_radar_Reasoning_Without_Generation_C|Reasoning Without Generation: Constraint Solving with a Frozen Decision Model and a Symbolic Controller]] · [link](https://arxiv.org/abs/2612.23085) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_Prompt_Optimization_for_Decisi|Prompt Optimization for Decision Models]] · [link](https://arxiv.org/abs/2612.23206) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_NVIDIA_ships_Nemotron_35_Decis|NVIDIA ships Nemotron 3.5 Decision for structured agent decisions]] · [link](https://digestai.news/story/nvidia-shows-how-companies-can-posttrain-nemotron-models-for-better-co?utm_source=rss) · 📅 Mon, 14 Dec 2026 17:00:57 GMT

## Liên quan
- [[Radar — Mô Hình AI Doanh Nghiệp và Nghiên Cứu Robot Học Từ Google Và NVIDIA]]