---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- Linear Attention
- Turing Complete
- Lean 4
- Formal Proof
- Delta Rule
updated: '2026-12-27'
status: draft
source_count: 1
---

# Kiểm chứng tính Turing Complete của Transformer chú ý tuyến tính bằng Lean 4

> 🔬 Nghiên cứu · 1 nguồn · 🗓 🆕 Mới 2026-12-27

## Điểm chính

- Chứng minh bằng toán học chính thức (machine-checked proof) trên Lean 4 rằng Transformer chú ý tuyến tính (Linear Attention) đạt tính toàn vẹn Turing (Turing Complete).
- Áp dụng cho cả chú ý tuyến tính nguyên bản, chú ý tuyến tính chuẩn hóa và quy tắc delta (delta rule).
- Mô hình chỉ cần 1 lớp Transformer có thể mô phỏng máy đếm (counter machines) và tính toán mọi hàm đệ quy một phần.
- Yêu cầu độ chính xác số thực vô hạn; với số bit hữu hạn $t$ token, mô hình yêu cầu $O(\log t)$ bits cho chú ý tuyến tính và $O(t)$ bits cho delta rule.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Kiểm chứng tính Turing Complete của Transformer chú ý tuyến tính bằng Lean 4 (chi tiết)|Kiểm chứng tính Turing Complete của Transformer chú ý tuyến tính bằng Lean 4 — chi tiết]]

## Nguồn (1)
- [[2026-12-27_radar_Linear-Attention_Transformers_|Linear-Attention Transformers Are Turing Complete: A Machine-Checked Proof in Lean 4]] · [link](https://arxiv.org/abs/2612.39772) · 📅 Sat, 26 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Thư viện Toán học Hình học lượng tử Lean 4 từ Anthropic]]
- [[Radar — Kiểm chứng định lý toán học bằng Lean và Claude Code]]
- [[Radar — AI và toán học — chứng minh Lean, hình thức hoá và các tuyên bố kết quả mới]]