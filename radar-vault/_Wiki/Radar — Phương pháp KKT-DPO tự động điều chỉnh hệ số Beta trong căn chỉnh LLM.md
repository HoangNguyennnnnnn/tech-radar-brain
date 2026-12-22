---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-summary]
aliases: ["KKT-DPO", "Direct Preference Optimization", "Preference Alignment", "Dynamic Beta", "KKT Conditions", "Reward Distribution"]
updated: 2026-12-22
status: draft
source_count: 1
---

# Phương pháp KKT-DPO tự động điều chỉnh hệ số Beta trong căn chỉnh LLM

> 🔬 Nghiên cứu · 1 nguồn · 🗓 🆕 Mới 2026-12-22

## Điểm chính

- KKT-DPO giải quyết hạn chế của phương pháp DPO truyền thống vốn sử dụng hệ số $\beta$ (kiểm soát độ lệch so với mô hình gốc) cố định cho mọi prompt.
- Phân tích bài toán tối ưu ràng buộc KL theo điều kiện KKT, chứng minh hệ số $\beta_i$ tối ưu cho từng prompt tỷ lệ thuận với độ lệch chuẩn của phần thưởng (reward standard deviation).
- KKT-DPO ước tính độ lệch chuẩn phần thưởng tương đối bằng cách lấy mẫu phản hồi từ mô hình tham chiếu và chấm điểm log-ratio.
- Sử dụng hệ số chuẩn của DPO làm mốc neo (anchor) thực tế để thiết lập giá trị tuyệt đối cho nhân tử $\beta_i$.
- Cải thiện đáng kể hiệu quả căn chỉnh LLM theo sở thích của con người so với DPO và các phương pháp điều chỉnh $\beta$ động trước đây.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Phương pháp KKT-DPO tự động điều chỉnh hệ số Beta trong căn chỉnh LLM (chi tiết)|Phương pháp KKT-DPO tự động điều chỉnh hệ số Beta trong căn chỉnh LLM — chi tiết]]

## Nguồn (1)
- [[2026-12-22_radar_KKT-DPO_Direct_Preference_Opti|KKT-DPO: Direct Preference Optimization with Optimality-Derived Per-Prompt $\beta$]] · [link](https://arxiv.org/abs/2612.30260) · 📅 Mon, 21 Dec 2026 00:00:00 -0500
