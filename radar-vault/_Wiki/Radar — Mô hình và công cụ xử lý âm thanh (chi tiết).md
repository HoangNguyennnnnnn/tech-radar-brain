---
type: note
tags: [type/radar, domain/tech, radar-kind/thông-tin, radar-detail]
updated: 2026-12-31
status: draft
source_count: 2
---

# Mô hình và công cụ xử lý âm thanh — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Mô hình và công cụ xử lý âm thanh]] · 2 nguồn · 🗓 2026-12-31

## Tổng hợp đầy đủ

Các phát hành mới trong mảng xử lý âm thanh:
1. **Stem Fission (Bài 26)**: Mô hình phân tách nguồn nhạc từ Meta AI chia bài hát thành 4 luồng: vocals, drums, bass và nhạc cụ khác. Đánh giá từ thính giác người dùng cho kết quả tương đương với bản thu gốc (ground truth). Trọng số mô hình được cung cấp dưới dạng mã nguồn mở MIT.
2. **Smear (Bài 28)**: Bộ công cụ CLI xử lý audio/video xây dựng trên ngôn ngữ Blood. Smear chấp nhận các tham số lệnh chuẩn của FFmpeg để cắt clip, đổi container, trích xuất âm thanh và tự động chuyển tiếp lệnh sang FFmpeg nếu gặp tác vụ chưa hỗ trợ.

---

## Nguồn (2)
- [[2026-12-31_radar_facebookstem-fission_model_aud|facebook/stem-fission — model audio-to-audio đang nổi trên Hugging Face]] · [link](https://huggingface.co/facebook/stem-fission) · 📅 2026-12-24T07:45:33.000Z
- [[2026-12-31_radar_alecharmonsmear|alecharmon/smear]] · [link](https://github.com/alecharmon/smear) · 📅 2026-12-30T00:53:30Z
