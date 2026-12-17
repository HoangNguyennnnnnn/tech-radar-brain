---
aliases:
- SASR
- Anti-Distillation
- SCoRe
- Data Poisoning Defense
- Pre-training Security
source_count: 2
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
type: note
updated: '2026-12-17'
---

# Các giải pháp bảo vệ LLM trước nguy cơ chắt lọc dữ liệu và đầu độc dữ liệu

> 🔬 Nghiên cứu · 2 nguồn · 🗓 🆕 Mới 2026-12-17

## Điểm chính

- **SASR (Bài 18)**: Bảo vệ mô hình LLM thương quyền trước nguy cơ bị chắt lọc dữ liệu trực tuyến ([[Radar — Đại số Post-Training- Trộn mô hình và chắt lọc kiến thức trên LLM|On-Policy Distillation]] - OPD) bằng cách tách biệt quyết định dự đoán của mô hình giáo viên với tín hiệu giám sát bộc lộ cho mô hình học sinh.
- SASR can thiệp chọn lọc vào các vị trí có sự bất đồng lớn giữa giáo viên - học sinh và tái định hình tín hiệu bất đối xứng, làm giảm tới 7,26 điểm phần trăm độ chính xác của mô hình học sinh đi sao chép.
- **SCoRe (Bài 19)**: Phương pháp ngăn chặn đòn tấn công đầu độc dữ liệu (data poisoning) ngay trong giai đoạn tiền huấn luyện (pre-training) mà không cần biết trước cơ chế tấn công.
- Gắn nhãn chất lượng nguồn dữ liệu và thêm các ví dụ hỏi đáp chứa token khôi phục (recovery token) để điều hướng mô hình bỏ qua kích hoạt độc hại lúc suy luận.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Các giải pháp bảo vệ LLM trước nguy cơ chắt lọc dữ liệu và đầu độc dữ liệu (chi tiết)|Các giải pháp bảo vệ LLM trước nguy cơ chắt lọc dữ liệu và đầu độc dữ liệu — chi tiết]]

## Nguồn (2)
- [[2026-12-17_radar_Same_Answer_Different_Lesson_D|Same Answer, Different Lesson: Defending On-Policy Distillation via Signal Decoupling]] · [link](https://arxiv.org/abs/2612.23878) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_SCoRe_Defending_LLM_Pre-Traini|SCoRe: Defending LLM Pre-Training Against Data Poisoning With Source-Conditioned Recovery]] · [link](https://arxiv.org/abs/2612.23293) · 📅 Wed, 16 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Chắt lọc mô hình suy luận từ Black-Box bằng MinCPSD (chi tiết)]]