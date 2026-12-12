---
type: note
source_count: 7
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
updated: '2026-12-12'
---

# Ứng dụng AI trong Y tế, Sinh học & Khoa học tự nhiên (AI in Healthcare, Biology  — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Ứng dụng AI trong Y tế, Sinh học & Khoa học tự nhiên (AI in Healthcare, Biology]] · 7 nguồn · 🗓 2026-06-30

## Tổng hợp đầy đủ

- **Pepti-drift (Bài 25)**: Giới thiệu khung tinh chỉnh không gian ẩn nhận biết độc tính Pepti-drift để tạo ra các ứng viên peptide liên kết kháng nguyên đặc hiệu. Khung này áp dụng chiến lược khởi động (warm-up) để cân bằng hai mục tiêu cạnh tranh: thu hút các biểu diễn peptide về phía vùng liên kết kháng nguyên phù hợp và đẩy lùi chúng khỏi các vùng liên quan đến độc tính trong không gian nhúng.
- **PerturbCellRL (Bài 37)**: Đề xuất khung [[Học tăng cường]] được hướng dẫn bởi bộ xác thực (PerturbCellRL) để tinh chỉnh mô hình tạo sinh phiên mã tế bào đơn lẻ đã được huấn luyện trước. Bằng cách sử dụng 4 phần thưởng xác thực (độ tương đồng Pearson top-k, độ cận RMSE top-k, DE Spearman và hoạt động con đường sinh học), mô hình đảm bảo các dự đoán phản ứng tế bào đối với các can thiệp di truyền hoặc hóa học đạt được tính nhất quán sinh học cao.
- **Bộ dữ liệu GRAFT (Bài 42)**: Công bố bộ dữ liệu Gene-Graph Regression for Arabidopsis Functional Traits (GRAFT), liên kết trực tiếp hồ sơ biểu hiện gen với các phép đo kiểu hình trên cùng một mẫu vật thực vật mô hình Arabidopsis thaliana, hỗ trợ đắc lực cho các nghiên cứu giải quyết thách thức từ bộ gen đến kiểu hình (G2P).
- **Dự đoán lưu trữ carbon địa chất (Bài 44)**: Nghiên cứu đánh giá ảnh hưởng của độ chính xác điều kiện biên đối với việc dự đoán áp suất đáy giếng (BHP) và sự di chuyển của luồng khí CO2 trong các mô phỏng lưu trữ carbon địa chất ở các bể chứa đồng nhất và dị thể, chỉ ra rằng việc bảo toàn thể tích lỗ rỗng ở các góc là yếu tố quan trọng nhất để giảm thiểu sai số áp suất.
- **Phát hiện bất thường MRI não bằng Quantum Autoencoder (Bài 46)**: Nghiên cứu ứng dụng bộ tự mã hóa lượng tử (QAE) dựa trên nén dữ liệu để phát hiện bất thường trên ảnh MRI não. Phương pháp sử dụng mã hóa góc để ánh xạ các mảnh ảnh vào trạng thái lượng tử, đạt điểm ROC-AUC cấp độ lát cắt khoảng 0.95 và cấp độ mảnh khoảng 0.813, vượt trội so với các phương pháp tự mã hóa cổ điển và PCA, đồng thời tạo ra các bản đồ nhiệt bất thường định vị chính xác vùng khối u.
- **Họ mô hình y tế Aloe-Vision (Bài 52)**: Giới thiệu bộ dữ liệu chất lượng cao lọc sạch "Aloe-Vision-Data" kết hợp cả lĩnh vực y tế và tổng quát, từ đó huấn luyện và phát hành công khai họ mô hình ngôn ngữ-thị giác y tế Aloe-Vision ở hai quy mô 7B và 72B. Nhóm tác giả cũng ra mắt CareQA-Vision, một bộ benchmark thị giác y tế được tuyển chọn kỹ lưỡng từ các kỳ thi nội trú MIR và EIR để đánh giá độ tin cậy của mô hình.
- **XAI trong giám sát đa dạng sinh học (Bài 54)**: Nghiên cứu lập luận rằng Trí tuệ nhân tạo có thể giải thích (XAI) cần trở thành tiêu chuẩn trong kiểm định mô hình thị giác sinh thái để đảm bảo các dự đoán dựa trên tín hiệu sinh học có ý nghĩa thay vì các mối tương quan giả. Nghiên cứu trình bày hai trường hợp thực tế sử dụng ảnh chụp trên không: phát hiện hải cẩu cảng và phân đoạn giải phẫu cá voi.

---

## Nguồn (7)
- [[2026-06-30_radar_Pepti-drift_Toxicity-Repulsive|Pepti-drift: Toxicity-Repulsive Drifting for Antigen-Conditioned Discrete Peptide Generation]] · [link](https://arxiv.org/abs/2606.27824) · 📅 Mon, 29 Jun 2026 00:00:00 -0400
- [[2026-06-30_radar_PerturbCellRL_Verifier-Guided_|PerturbCellRL: Verifier-Guided Reinforcement Learning for Single-Cell Perturbation Prediction]] · [link](https://arxiv.org/abs/2606.27752) · 📅 Mon, 29 Jun 2026 00:00:00 -0400
- [[2026-06-30_radar_GRAFT_Biological_Graph_and_Hyp|GRAFT: Biological Graph and Hypergraph Benchmarks for Linked Gene Expression and Phenotypic Trait Prediction in Arabidopsis thaliana]] · [link](https://arxiv.org/abs/2606.27413) · 📅 Mon, 29 Jun 2026 00:00:00 -0400
- [[2026-06-30_radar_Boundary_condition_fidelity_fo|Boundary condition fidelity for bottom-hole pressure and CO2 plume prediction in geological carbon storage]] · [link](https://arxiv.org/abs/2606.27515) · 📅 Mon, 29 Jun 2026 00:00:00 -0400
- [[2026-06-30_radar_Compression-Driven_Anomaly_Det|Compression-Driven Anomaly Detection in Brain MRI Using an Interpretable Quantum Autoencoder]] · [link](https://arxiv.org/abs/2606.27411) · 📅 Mon, 29 Jun 2026 00:00:00 -0400
- [[2026-06-30_radar_Aloe-Vision_Robust_Vision-Lang|Aloe-Vision: Robust Vision-Language Models for Healthcare]] · [link](https://arxiv.org/abs/2606.27500) · 📅 Mon, 29 Jun 2026 00:00:00 -0400
- [[2026-06-30_radar_Explainable_AI_for_Biodiversit|Explainable AI for Biodiversity Monitoring and Ecological Image Analysis]] · [link](https://arxiv.org/abs/2606.27667) · 📅 Mon, 29 Jun 2026 00:00:00 -0400

## Liên quan
- [[Radar — Ứng dụng trí tuệ nhân tạo trong y sinh, hóa học và chẩn đoán công nghiệp]]
- [[Radar — 6. Ứng dụng AI trong Khoa học & Y tế]]
- [[Radar — Các nghiên cứu khoa học nổi bật về AI (arXiv)]]
- [[Radar — Ứng dụng AI trong Nông nghiệp và Nhận diện sinh học]]
- [[Radar — Ứng dụng AI trong Y tế, Dự báo và Phân tích An toàn]]