---
type: note
tags: [type/radar, domain/tech, radar-kind/thông-tin, radar-detail]
updated: 2026-12-27
status: draft
source_count: 1
---

# Kỹ thuật Ensembling giảm tính không xác định của LLM Judge — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Kỹ thuật Ensembling giảm tính không xác định của LLM Judge]] · 1 nguồn · 🗓 2026-12-27

## Tổng hợp đầy đủ

Việc sử dụng LLM làm giám khảo tự động (LLM-based judge) đánh giá phần mềm gặp thách thức do tính không xác định (non-determinism): cùng một đầu vào có thể trả về các phán quyết trái ngược nhau qua các lần chạy. Nghiên cứu đánh giá 17 LLM thuộc 2 phân cấp dung lượng (nhỏ và lớn) đến từ 4 gia đình công nghệ (OpenAI, Meta, DeepSeek, MistralAI).

Kết quả thử nghiệm trên bộ dữ liệu 2,071 câu hỏi cấu trúc xác định phương pháp gộp phán quyết strict agreement (chỉ chấp nhận khi tất cả giám khảo đồng ý) là chiến lược tối ưu nhất. Khi kết hợp 3 LLM judge trong cùng một họ mô hình dưới cơ chế strict agreement, điểm F1 tăng từ 0.57 lên 0.80, giúp loại bỏ hiệu quả các cảnh báo sai và phán quyết bỏ sót lỗi trong đánh giá tự động.

---

## Nguồn (1)
- [[2026-12-23_radar_Mitigating_Non-Determinism_in_|Mitigating Non-Determinism in LLM-Based Judges through Ensembling]] · [link](https://arxiv.org/abs/2612.31630) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
