---
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-22
---

# Khả năng dự báo và ghi nhớ toàn bộ văn bản của mô hình Omega-1B — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Khả năng dự báo và ghi nhớ toàn bộ văn bản của mô hình Omega-1B]] · 1 nguồn · 🗓 2026-12-22

## Tổng hợp đầy đủ

Nghiên cứu kiểm tra giới hạn của việc nén bộ nhớ ngữ cảnh cực hạn trên mô hình [[Radar — Khả năng dự báo và ghi nhớ toàn bộ văn bản của mô hình Omega-1B|Omega-1B]]. Mặc dù chỉ giữ lại đúng 2 KiB bộ nhớ trạng thái cho mỗi luồng dữ liệu, mô hình cho thấy khả năng duy trì thông tin ấn tượng xuyên suốt toàn bộ một cuốn sách dài. Khi tiếp nhận thêm dữ liệu huấn luyện, chỉ số mất mát BPB của mô hình giảm đều đặn trên tất cả các văn bản thử nghiệm. Kết quả cho thấy các kiến trúc nén bộ nhớ nén cao như Omega hay RWKV-7 có tiềm năng lớn trong việc xử lý các tài liệu siêu dài với chi phí bộ nhớ vô cùng tiết kiệm.

---

## Nguồn (1)
- [[2026-12-22_radar_Evaluating_Tranquillitatis_in_|Evaluating Tranquillitatis in Omega-1B: Whole-Book Prediction and Exact Recall with 2 KiB of State per Stream]] · [link](https://arxiv.org/abs/2612.29956) · 📅 Mon, 21 Dec 2026 00:00:00 -0500