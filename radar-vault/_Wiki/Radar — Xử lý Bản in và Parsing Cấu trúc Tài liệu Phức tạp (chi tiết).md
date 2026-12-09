---
type: note
tags: [type/radar, domain/tech, radar-kind/thông-tin, radar-detail]
updated: 2026-12-09
status: draft
source_count: 1
---

# Xử lý Bản in và Parsing Cấu trúc Tài liệu Phức tạp — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Xử lý Bản in và Parsing Cấu trúc Tài liệu Phức tạp]] · 1 nguồn · 🗓 2026-12-09

## Tổng hợp đầy đủ

Tài liệu tiếng Nhật là một trong những thách thức lớn nhất đối với các hệ thống OCR do sự kết hợp giữa viết dọc/ngang, bộ ký tự lớn, furigana và thứ tự đọc không cố định trên các trang đôi. Stockmark-OCR giải quyết vấn đề này thông qua hai đổi mới: thứ nhất là quy trình tổng hợp dữ liệu dựa trên mã lệnh render, cho phép trích xuất trực tiếp nhãn khối, bounding box và thứ tự đọc chính xác 100% mà không tốn chi phí gán nhãn thủ công. Thứ hai, mô hình sử dụng lớp văn bản nguyên bản của file PDF làm căn cứ xác minh (verifiable reference) để thực hiện Direct Preference Optimization (DPO) và DAPO, giúp mô hình tự sửa các lỗi phổ biến như bỏ sót chữ hoặc nuốt văn bản vào hình ảnh. 

---

## Nguồn (1)
- [[2026-12-09_radar_Stockmark-OCR_Failure-Driven_R|Stockmark-OCR: Failure-Driven Render-as-Annotation Synthesis with Verifiable Preference and Policy Optimization for Complex Japanese Documents]] · [link](https://arxiv.org/abs/2612.12515) · 📅 Wed, 09 Dec 2026 00:00:00 -0500
