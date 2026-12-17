---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- Flow Matching
- Deep Learning Theory
- Innovation Window
- Fourier Domain
- Sheaf Neural Networks
updated: '2026-12-17'
status: draft
source_count: 4
---

# Lý thuyết nền tảng và Động lực học trong Mô hình Học sâu

> 🔬 Nghiên cứu · 4 nguồn · 🗓 🆕 Mới 2026-12-09

## Điểm chính

- Phân tích Flow Matching bán rời rạc chứng minh các vùng gán tận cùng (terminal assignment regions) đồng phôi với hình cầu đơn vị mở nhưng có thể không lồi.
- Nghiên cứu xác định hai mốc thời gian huấn luyện: τ_rule (khi mô hình bắt đầu tuân thủ quy tắc) và τ_mem (khi mô hình bắt đầu ghi nhớ dữ liệu huấn luyện).
- Khoảng thời gian sáng tạo (Innovation window) [τ_rule, τ_mem] mở rộng khi kích thước dữ liệu tăng và thu hẹp khi độ phức tạp của quy tắc tăng.
- Mạng Nơ-ron hai lớp khi giải bài toán hợp thành nhóm (group composition) sẽ hội tụ về các biểu diễn bất khả khử đơn lẻ trong miền Fourier.
- Phương pháp LRN-Evaluation chỉ ra các mạng Sheaf Graph Neural Network phụ thuộc nặng nề vào các ánh xạ liên kết đã học tại checkpoint cố định nhưng có thể đạt hiệu năng tương đương khi tinh chỉnh lại các quy tắc đơn giản hơn.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Lý thuyết nền tảng và Động lực học trong Mô hình Học sâu (chi tiết)|Lý thuyết nền tảng và Động lực học trong Mô hình Học sâu — chi tiết]]

## Nguồn (4)
- [[2026-12-09_radar_Tessellations_of_Semi-Discrete|Tessellations of Semi-Discrete Flow Matching]] · [link](https://arxiv.org/abs/2605.07513) · 📅 Wed, 09 Dec 2026 00:00:00 -0500
- [[2026-12-09_radar_The_two_clocks_and_the_innovat|The two clocks and the innovation window: When and how generative models learn rules]] · [link](https://arxiv.org/abs/2605.10019) · 📅 Wed, 09 Dec 2026 00:00:00 -0500
- [[2026-12-09_radar_Neural_Networks_Provably_Learn|Neural Networks Provably Learn Spectral Representations for Group Composition]] · [link](https://arxiv.org/abs/2606.02993) · 📅 Wed, 09 Dec 2026 00:00:00 -0500
- [[2026-12-09_radar_Learned_Relied_Upon_or_Necessa|Learned, Relied Upon, or Necessary? Separating Checkpoint Dependence from Task-Level Value in Sheaf Graph Neural Networks]] · [link](https://arxiv.org/abs/2607.25387) · 📅 Wed, 09 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Nghiên cứu lý thuyết chuỗi thời gian không gian định hình vùng chuyển động]]
- [[Radar — Mô hình Sinh Flow Matching trong Khoa học Tự nhiên & Vũ trụ (chi tiết)]]
- [[Radar — Học máy cho khoa học và kỹ thuật — PINN, toán tử nơ-ron, mô phỏng vật lý]]
- [[Radar — Thuật toán chuỗi thời gian động và lý thuyết tự động chứng minh toán học]]