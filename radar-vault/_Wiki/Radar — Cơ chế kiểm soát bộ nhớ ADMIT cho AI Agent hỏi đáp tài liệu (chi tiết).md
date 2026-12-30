---
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-29
---

# Cơ chế kiểm soát bộ nhớ ADMIT cho AI Agent hỏi đáp tài liệu — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Cơ chế kiểm soát bộ nhớ ADMIT cho AI Agent hỏi đáp tài liệu]] · 1 nguồn · 🗓 2026-12-29

## Tổng hợp đầy đủ

Trong các tác vụ hỏi đáp tài liệu ([[Radar — Cơ chế kiểm soát bộ nhớ ADMIT cho AI Agent hỏi đáp tài liệu|Document QA]]), các [[AI Agent]] thường có thói quen đưa các câu trả lời trung gian chưa được xác minh vào bộ nhớ tái sử dụng, dẫn đến sai sót dây chuyền ở các bước sau. Nghiên cứu (arXiv:2612.18217v1) giới thiệu ADMIT – khung kiểm soát nhập bộ nhớ dựa trên bằng chứng (ECMA) giúp tách biệt câu trả lời đầu ra tạm thời với bộ nhớ có thể tái sử dụng.

ADMIT kiểm tra xem từng giá trị đề xuất có xuất hiện trong đoạn văn bản người đọc nhìn thấy hay không và chỉ cho phép tối đa một lần đọc lại. Nếu giá trị không qua được kiểm tra sau khi đọc lại, nó sẽ bị chặn khỏi bộ nhớ tái sử dụng. Kết quả thử nghiệm trên 18 đường ống truy xuất và 5 tập dữ liệu cho thấy ADMIT xóa bỏ hoàn toàn hiện tượng nhiễm từ vựng (từ 13,67% xuống 0%), đồng thời tăng điểm số trung bình thêm 3,50 điểm phần trăm so với chính sách lưu trữ tự do.

---

## Nguồn (1)
- [[2026-12-15_radar_ADMIT_Support-Gated_Memory-Wri|ADMIT: Support-Gated Memory-Write Admission for Document QA Agents]] · [link](https://arxiv.org/abs/2612.18217) · 📅 Mon, 14 Dec 2026 00:00:00 -0500