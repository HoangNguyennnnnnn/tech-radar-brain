---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-12-09
status: draft
source_count: 4
---

# Lý thuyết nền tảng và Động lực học trong Mô hình Học sâu — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Lý thuyết nền tảng và Động lực học trong Mô hình Học sâu]] · 4 nguồn · 🗓 2026-12-09

## Tổng hợp đầy đủ

Các nghiên cứu lý thuyết chuyên sâu đang bóc tách cơ chế bên trong của mô hình sinh và mạng nơ-ron đồ thị. Phân tích Flow Matching trong chế độ bán rời rạc làm rõ hình học nội tại của trường vận tốc mà không bị ảnh hưởng bởi xấp xỉ mạng nơ-ron, cho thấy ranh giới vùng gán có thể cong và phi lồi khác với tế bào Laguerre. Bài báo về "hai chiếc đồng hồ" mô tả chi tiết xung đột giữa mục tiêu khớp điểm số (score-matching) và khả năng tổng quát hóa quy tắc: khoảng cách giữa bước học được quy tắc (τ_rule) và bước học ghi nhớ mẫu (τ_mem) quyết định cửa sổ sáng tạo của cả mô hình Diffusion và Autoregressive. Đối với lý thuyết biểu diễn, toán học chứng minh gradient flow trong miền Fourier đẩy từng nơ-ron về một biểu diễn bất khả khử của nhóm hữu hạn. Cuối cùng, đánh giá LRN-Evaluation trên Sheaf GNNs phân tách rõ 3 yếu tố: cái gì mô hình học được, cái gì checkpoint phụ thuộc vào, và cái gì thực sự cần thiết, giải thích lý do tại sao các ánh xạ phức tạp đôi khi có thể thay thế bằng các biến thể đơn giản sau khi huấn luyện lại.

---

## Nguồn (4)
- [[2026-12-09_radar_Tessellations_of_Semi-Discrete|Tessellations of Semi-Discrete Flow Matching]] · [link](https://arxiv.org/abs/2605.07513) · 📅 Wed, 09 Dec 2026 00:00:00 -0500
- [[2026-12-09_radar_The_two_clocks_and_the_innovat|The two clocks and the innovation window: When and how generative models learn rules]] · [link](https://arxiv.org/abs/2605.10019) · 📅 Wed, 09 Dec 2026 00:00:00 -0500
- [[2026-12-09_radar_Neural_Networks_Provably_Learn|Neural Networks Provably Learn Spectral Representations for Group Composition]] · [link](https://arxiv.org/abs/2606.02993) · 📅 Wed, 09 Dec 2026 00:00:00 -0500
- [[2026-12-09_radar_Learned_Relied_Upon_or_Necessa|Learned, Relied Upon, or Necessary? Separating Checkpoint Dependence from Task-Level Value in Sheaf Graph Neural Networks]] · [link](https://arxiv.org/abs/2607.25387) · 📅 Wed, 09 Dec 2026 00:00:00 -0500
