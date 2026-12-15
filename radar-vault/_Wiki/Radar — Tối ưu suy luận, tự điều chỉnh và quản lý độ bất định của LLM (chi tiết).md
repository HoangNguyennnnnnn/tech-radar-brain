---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-12-15
status: draft
source_count: 3
---

# Tối ưu suy luận, tự điều chỉnh và quản lý độ bất định của LLM — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Tối ưu suy luận, tự điều chỉnh và quản lý độ bất định của LLM]] · 3 nguồn · 🗓 2026-12-15

## Tổng hợp đầy đủ

Nâng cao hiệu suất suy luận và tính linh hoạt của mô hình ngôn ngữ lớn:
- PivotDraft (Bài 37): Giải quyết giới hạn của Speculative Decoding truyền thống khi cây dự đoán (draft tree) chỉ chấp nhận được thêm 1 token bonus khi tới lá. PivotDraft sử dụng một proxy FP8 đọc trực tiếp bộ nhớ KV cache BF16 của mô hình đích để dự đoán thân cây và mở rộng nhánh continuation subtree. Thử nghiệm trên Qwen3-4B và 8B cho thấy tốc độ tăng từ 7.54x đến 13.07x so với suy luận tự đẳng thức gốc.
- Sửa đổi suy luận giữa chừng (Bài 42): Người dùng thường thay đổi yêu cầu trong khi LLM đang tạo chuỗi suy luận. Bài báo đề xuất đường ống tổng hợp dữ liệu và thiết kế phần thưởng RL riêng biệt: một phần thưởng dành cho việc sửa các đoạn suy luận bị vô hiệu hóa và một phần thưởng cho việc bảo tồn nội dung đúng trước đó. Tới lượt mình, mô hình cải thiện vượt trội về tính linh hoạt trước các can thiệp giữa chừng.
- Đánh giá độ bất định PMI-OE (Bài 56): Khác với các phương pháp đo độ bất định ở cấp độ token hay chuỗi hành vi, PMI-OE tập trung vào kết quả cuối cùng (final outcomes). Bằng cách gom nhóm các chuỗi hành vi vào các kết quả tương đương và kết hợp chỉ số PMI, PMI-OE phản ánh chính xác liệu sự không ổn định trong suy luận có thực sự làm thay đổi đáp án cuối cùng hay không.

---

## Nguồn (3)
- [[2026-12-15_radar_PivotDraft_Redrafting_Beyond_t|PivotDraft: Redrafting Beyond the First Tree in Speculative Decoding]] · [link](https://arxiv.org/abs/2612.18073) · 📅 Mon, 14 Dec 2026 00:00:00 -0500
- [[2026-12-15_radar_Learning_to_Revise_When_Update|Learning to Revise When Updates Arrive Mid-Reasoning]] · [link](https://arxiv.org/abs/2612.17973) · 📅 Mon, 14 Dec 2026 00:00:00 -0500
- [[2026-12-15_radar_PMI-OE_Propagating_Decision_Un|PMI-OE: Propagating Decision Uncertainty to Final Outcomes in Multi-Step LLM Systems]] · [link](https://arxiv.org/abs/2612.17799) · 📅 Mon, 14 Dec 2026 00:00:00 -0500
