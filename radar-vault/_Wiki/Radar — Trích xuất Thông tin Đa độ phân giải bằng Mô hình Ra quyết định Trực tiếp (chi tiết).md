---
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-18
---

# Trích xuất Thông tin Đa độ phân giải bằng Mô hình Ra quyết định Trực tiếp — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Trích xuất Thông tin Đa độ phân giải bằng Mô hình Ra quyết định Trực tiếp]] · 1 nguồn · 🗓 2026-12-18

## Tổng hợp đầy đủ

Trích xuất thông tin theo sơ đồ động đòi hỏi mô hình không chỉ xác định sự tồn tại của thông tin mà còn phải định vị chính xác vị trí văn bản. **[[Radar — Trích xuất Thông tin Đa độ phân giải bằng Mô hình Ra quyết định Trực tiếp|LingDT-Decision-Extract]]** giải quyết bài toán này bằng cách đưa bài toán trích xuất về dạng dự đoán tư cách thành viên ở cấp độ token chỉ trong một lần lan truyền tiến (forward pass) qua mô hình gốc. 
Nghiên cứu so sánh hai cấu trúc: *UniDecision* (hợp nhất chiếu query/key giữa các độ phân giải) và *SepDecision* (sử dụng đầu ra riêng biệt). Kết quả cho thấy khi áp dụng giám sát ở cấp độ chuỗi văn bản, UniDecision vượt trội hơn hẳn SepDecision, chuyển từ mức thua kém 1.88 điểm sang dẫn trước 3.27 điểm Macro-F1 trên 4 mô hình nền tảng. Ngoài ra, quy trình hậu huấn luyện SDPT giúp tinh chỉnh vị trí các ranh giới trích xuất, nâng cao chất lượng cấu trúc thông tin thu được mà không làm giảm tốc độ xử lý.

---

## Nguồn (1)
- [[2026-12-18_radar_LingDT-Decision-Extract_Unifie|LingDT-Decision-Extract: Unified Multi-granularity Learning for Direct Decision Models]] · [link](https://arxiv.org/abs/2612.26357) · 📅 Thu, 17 Dec 2026 00:00:00 -0500