---
source_count: 5
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-07-02
---

# Học máy và Học tăng cường trong Bài toán Tối ưu — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Học máy và Học tăng cường trong Bài toán Tối ưu]] · 5 nguồn · 🗓 2026-07-02

## Tổng hợp đầy đủ

- Các nghiên cứu toán học và thuật toán học máy giải quyết các bài toán tối ưu hóa phức tạp trong nhiều lĩnh vực:
  - **Dự đoán sinh học:** Nghiên cứu đánh giá các mô hình nền tảng dạng bảng (tabular foundation models) như TabPFN3 và TabICL trên các tác vụ dự đoán thuộc tính phân tử sinh học. Kết quả cho thấy các mô hình học trong ngữ cảnh (in-context learners) này đạt hiệu suất cạnh tranh cao trong việc dự đoán độ phù hợp của protein trên ProteinGym và phân loại phân tử nhỏ, phụ thuộc mạnh mẽ vào việc lựa chọn biểu diễn chuỗi hoặc đồ thị phân tử đầu vào.
  - **Hồi quy phân vị:** Nghiên cứu phát triển khung quá trình Gaussian thưa tuần tự cho hồi quy phân vị Bayes. Bằng cách sử dụng xấp xỉ Laplace và phân rã độ bất định dự báo thành các thành phần phương sai tiên nghiệm điều kiện và hậu nghiệm, thuật toán tự động kiểm soát độ phức tạp của mô hình và phân bổ tài nguyên tính toán hiệu quả hơn các chiến lược thu thập dữ liệu cố định.
  - **Quản lý lưới điện thông minh:** Nghiên cứu giải quyết thách thức tích hợp xe điện (EV) quy mô lớn vào lưới điện bằng cách so sánh hai phương pháp [[Học tăng cường]] đa tác nhân độc lập (Independent [[Radar — Hệ thống cộng tác đa Agent và Không gian làm việc tích hợp AI|Multi-Agent]] [[Radar — Robot học và Học tăng cường (Robotics & Reinforcement Learning)|Reinforcement Learning]]). Sử dụng dữ liệu sản xuất điện mặt trời thực tế, nghiên cứu đánh giá hiệu quả của [[Radar — Nghiên cứu AI- Lý thuyết học máy, thuật toán Bandit, MDP và Causal Discovery|thuật toán bandit]] tổ hợp ngữ cảnh và thuật toán gradient chính sách trong việc điều phối sạc phi tập trung nhằm giảm thiểu chi phí và tránh quá tải đường dây.
  - **Học tăng cường đa mục tiêu:** Khung **AET (Aggregation-Expectation-Transformation)** thống nhất hai trường phái tối ưu hóa phi tuyến tính trong MORL là SER (Scalarized Expected Return) và ESR (Expected Scalarized Return). Dựa trên khung này, thuật toán **AETDICE** sử dụng ước lượng tỷ lệ mật độ kiểu DICE trong không gian trạng thái mở rộng để thực hiện tối ưu hóa dựa trên mẫu từ các tập dữ liệu tĩnh ngoại tuyến.
  - **[[Radar — Nghiên cứu AI- Lý thuyết học máy, thuật toán Bandit, MDP và Causal Discovery|Thuật toán Bandit]]:** Nghiên cứu giải quyết bài toán bandit ngữ cảnh dạng slate (contextual slate bandit) với phần thưởng tuyến tính tổng quát (GLM) dưới điều kiện thích ứng hạn chế. Hai thuật toán được đề xuất: **B-SlateGLinCB** (cho thiết lập theo lô) và **RS-SlateGLinCB** (cho thiết lập ít chuyển đổi) đạt được các giới hạn hối tiếc (regret bounds) tối ưu và độc lập với tham số phi tuyến tính $\kappa$, đồng thời đạt hiệu quả tính toán cao trong thời gian đa thức.

## Nguồn (5)
- [[2026-07-02_radar_Can_Tabular_In-Context_Learner|Can Tabular In-Context Learners Generalize to Biomolecular Property Prediction?]] · [link](https://arxiv.org/abs/2606.31126) · 📅 Wed, 01 Jul 2026 00:00:00 -0400
- [[2026-07-02_radar_Sequential_sparse_Gaussian_pro|Sequential sparse Gaussian process quantile regression]] · [link](https://arxiv.org/abs/2606.31284) · 📅 Wed, 01 Jul 2026 00:00:00 -0400
- [[2026-07-02_radar_Smart_charging_of_large_fleets|Smart charging of large fleets of Electric Vehicles: Independent Multi-Agent Reinforcement Learning approaches]] · [link](https://arxiv.org/abs/2606.31347) · 📅 Wed, 01 Jul 2026 00:00:00 -0400
- [[2026-07-02_radar_AETDICE_Unified_Framework_and_|AETDICE: Unified Framework and Offline Optimization for Nonlinear Multi-Objective RL]] · [link](https://arxiv.org/abs/2606.31178) · 📅 Wed, 01 Jul 2026 00:00:00 -0400
- [[2026-07-02_radar_Contextual_Slate_GLM_Bandits_w|Contextual Slate GLM Bandits with Limited Adaptivity]] · [link](https://arxiv.org/abs/2606.31449) · 📅 Wed, 01 Jul 2026 00:00:00 -0400