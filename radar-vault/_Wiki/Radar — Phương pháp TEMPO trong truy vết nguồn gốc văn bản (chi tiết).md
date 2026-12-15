---
type: note
tags: [type/radar, domain/tech, radar-kind/thông-tin, radar-detail]
updated: 2026-12-15
status: draft
source_count: 1
---

# Phương pháp TEMPO trong truy vết nguồn gốc văn bản — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Phương pháp TEMPO trong truy vết nguồn gốc văn bản]] · 1 nguồn · 🗓 2026-12-15

## Tổng hợp đầy đủ

Việc kiểm toán các LLM trả lời dựa trên văn bản dài yêu cầu xác định chính xác câu chữ ở đầu ra phụ thuộc vào cụm từ nào ở đầu vào dài hoặc ở phần trả lời trước đó. Các phương pháp dựa trên lan truyền gradient đòi hỏi truy cập kiến trúc nội bộ, trong khi các phương pháp xáo trộn (perturbation) gặp bùng nổ chi phí tính toán. TEMPO giải quyết triệt để vấn đề này bằng cách kết hợp cấu trúc từ/mệnh đề với xác suất mặt nạ đã học, tạo ra bảng xếp hạng tầm quan trọng của nguồn văn bản với chi phí truy vấn mô hình cố định và không tăng theo độ dài văn bản.

---

## Nguồn (1)
- [[2026-12-15_radar_Text-Enhanced_Mask_Probability|Text-Enhanced Mask Probability Optimization for Long-Horizon Span-to-Span Attribution]] · [link](https://arxiv.org/abs/2612.17469) · 📅 Mon, 14 Dec 2026 00:00:00 -0500
