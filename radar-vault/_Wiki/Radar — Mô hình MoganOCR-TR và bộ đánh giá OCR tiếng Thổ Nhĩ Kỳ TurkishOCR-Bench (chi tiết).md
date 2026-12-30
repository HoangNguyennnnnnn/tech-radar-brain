---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-12-30
status: draft
source_count: 1
---

# Mô hình MoganOCR-TR và bộ đánh giá OCR tiếng Thổ Nhĩ Kỳ TurkishOCR-Bench — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Mô hình MoganOCR-TR và bộ đánh giá OCR tiếng Thổ Nhĩ Kỳ TurkishOCR-Bench]] · 1 nguồn · 🗓 2026-12-30

## Tổng hợp đầy đủ

Các mô hình OCR mã nguồn mở hiện nay chủ yếu được tối ưu cho tiếng Anh và tiếng Trung, dẫn đến tỷ lệ lỗi cao khi xử lý ký tự tiếng Thổ Nhĩ Kỳ, chữ viết tay hoặc tài liệu quét chất lượng kém. Qua nghiên cứu, khoảng 41% lỗi ký tự tiếng Thổ Nhĩ Kỳ biến một từ đúng thành một từ hợp lệ khác, khiến bộ kiểm tra chính tả thông thường không thể phát hiện.

Để giải bài toán này, nhóm tác giả ra mắt MoganOCR-TR — mô hình thị giác-ngôn ngữ 2B tham số dựa trên Qwen3.5-2B, có khả năng trích xuất ảnh trang tài liệu thành định dạng Markdown bao gồm bảng biểu HTML và công thức toán học LaTeX. Đồng thời, nhóm công bố bộ benchmark TurkishOCR-Bench chứa 488 trang tài liệu thách thức. Trên bộ đánh giá này, MoganOCR-TR đạt 89,9 điểm, vượt trội so với phiên bản gốc và đứng thứ 4 trong số 18 mô hình được thử nghiệm (chỉ xếp sau các mô hình đóng siêu lớn như GPT-6.1 Sol đạt 96.2 điểm).

---

## Nguồn (1)
- [[2026-12-30_radar_MoganOCR-TR_and_TurkishOCR-Ben|MoganOCR-TR and TurkishOCR-Bench: A Vision-Language OCR Model and a Page-Level Benchmark for Turkish Document Parsing]] · [link](https://arxiv.org/abs/2612.41708) · 📅 Tue, 29 Dec 2026 00:00:00 -0500
