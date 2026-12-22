---
type: note
aliases:
- PivotDraft
- Mid-Reasoning Revision
- PMI-Outcome-Entropy
- Speculative Decoding
source_count: 3
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
updated: '2026-12-22'
---

# Tối ưu suy luận, tự điều chỉnh và quản lý độ bất định của LLM

> 🔬 Nghiên cứu · 3 nguồn · 🗓 🆕 Mới 2026-12-15

## Điểm chính

- PivotDraft bổ sung giai đoạn xem trước FP8 trực tiếp từ KV cache BF16, giúp tăng độ dài chấp nhận lên 16.75–19.57 token và tăng tốc suy luận từ 7.54 đến 13.07 lần.
- Phương pháp huấn luyện mới (Bài 42) giúp LLM tự sửa đổi [[Radar — Đo và hiểu năng lực suy luận của LLM — câu đố, không gian, theo dõi trạng thái|chuỗi suy luận]] khi nhận thông tin cập nhật giữa chừng mà vẫn giữ nguyên các đoạn đúng, tăng 4.1–8.6% độ chính xác.
- PMI-Outcome-Entropy (PMI-OE) đo lường sự lan truyền bất định từ các bước quyết định trung gian đến kết quả cuối cùng, đạt chỉ số AUPR phát hiện lỗi tốt nhất trên 9 kịch bản thử nghiệm.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Tối ưu suy luận, tự điều chỉnh và quản lý độ bất định của LLM (chi tiết)|Tối ưu suy luận, tự điều chỉnh và quản lý độ bất định của LLM — chi tiết]]

## Nguồn (3)
- [[2026-12-15_radar_PivotDraft_Redrafting_Beyond_t|PivotDraft: Redrafting Beyond the First Tree in Speculative Decoding]] · [link](https://arxiv.org/abs/2612.18073) · 📅 Mon, 14 Dec 2026 00:00:00 -0500
- [[2026-12-15_radar_Learning_to_Revise_When_Update|Learning to Revise When Updates Arrive Mid-Reasoning]] · [link](https://arxiv.org/abs/2612.17973) · 📅 Mon, 14 Dec 2026 00:00:00 -0500
- [[2026-12-15_radar_PMI-OE_Propagating_Decision_Un|PMI-OE: Propagating Decision Uncertainty to Final Outcomes in Multi-Step LLM Systems]] · [link](https://arxiv.org/abs/2612.17799) · 📅 Mon, 14 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Tối ưu hóa thời gian suy luận của LLM thông qua bài thi nhóm (Multi-Question]]
- [[Radar — Nâng cấp Kiến trúc Mô hình và Nhúng Thuật toán vào Trọng số Mô hình Ngôn ngữ]]
- [[Radar — Huấn luyện suy luận cho LLM — RLVR, phần thưởng từ giám khảo, suy luận tiềm ẩn]]
- [[Radar — Tăng tốc phục vụ LLM — speculative decoding, KV cache, sparse attention (chi tiết)]]
- [[Radar — Tăng tốc phục vụ LLM — speculative decoding, KV cache, sparse attention]]