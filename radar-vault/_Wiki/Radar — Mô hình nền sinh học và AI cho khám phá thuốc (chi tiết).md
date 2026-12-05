---
source_count: 7
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-03
---

# Mô hình nền sinh học và AI cho khám phá thuốc — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Mô hình nền sinh học và AI cho khám phá thuốc]] · 7 nguồn · 🗓 2026-12-03

## Tổng hợp đầy đủ

Tin và nghiên cứu về [[Radar — Chuỗi thời gian và luồng dữ liệu — mô hình nền, drift, autoscaling|mô hình nền]] sinh học và các khâu của [[Radar — Mô hình nền sinh học và AI cho khám phá thuốc|khám phá thuốc]].

- Mô hình dự báo hay đã biết sẵn? Đánh giá LLM xếp hạng đích thuốc mới bằng đồ thị tri thức theo thời gian — coi mỗi cặp đích–bệnh là sự kiện có ngày (thử nghiệm lâm sàng đầu tiên) để tách dự báo khỏi ghi nhớ. [[2026-11-28_radar_Did_the_Model_Forecast_It_or_A|nguồn]]
- Khám phá chọn lọc theo thời gian cho flow matching liên tục–rời rạc có RL dẫn đường trong thiết kế phân tử 3D. [[2026-11-27_radar_Temporal_Selective_Exploration|nguồn]]
- PRETZEL: benchmark dự đoán cấu trúc peptide vòng — phương thức điều trị đang tăng, nhưng đánh giá hiện tại dùng tập đích nhỏ, khác nhau giữa các bài nên không so sánh được. [[2026-11-27_radar_PRETZEL_A_Benchmark_for_Cyclic|nguồn]]
- DiffER²: ensemble diffusion dự đoán tổng hợp ngược ([[Radar — Mô hình nền sinh học và AI cho khám phá thuốc|retrosynthesis]]) giúp rút ngắn phát triển thuốc mới. [[2026-11-27_radar_DiffER2_Diffusion_Ensembles_fo|nguồn]]
- Google DeepMind ra [[Radar — Mô hình nền sinh học và AI cho khám phá thuốc|CellGemma]]: [[Radar — Chuỗi thời gian và luồng dữ liệu — mô hình nền, drift, autoscaling|mô hình nền]] sinh học dự đoán phản ứng của tế bào người với thuốc, cho thử ảo hàng nghìn chiến lược điều trị ung thư; có paper, Colab, Hugging Face. [[2026-12-02_radar_CellGemma_Model_built_to_help_|nguồn]]
- [[NVIDIA]] mở rộng CodonFM với hai mô hình RNA 5 tỷ tham số: chọn trình tự RNA để tăng biểu hiện protein, phân tích ảnh hưởng biến thể gen. [[2026-12-02_radar_Boost_Protein_Expression_and_P|nguồn]]
- Blog DeepMind về CellGemma: mô hình mở dự đoán phản ứng của tế bào với liệu pháp ứng viên; cùng đối tác học thuật đã tìm ra thuốc làm tế bào u vốn kháng trở nên nhạy với liệu pháp CAR T — kết quả kiểm chứng trong phòng thí nghiệm. [[2026-12-02_radar_CellGemma_Predicting_cell_resp|nguồn]]

## Nguồn (7)
- [[2026-11-28_radar_Did_the_Model_Forecast_It_or_A|Did the Model Forecast It, or Already Know It? Evaluating Large Language Models for Novel Drug-Target Prioritisation with a Temporal Knowledge-Graph Oracle]] · [link](https://arxiv.org/abs/2611.34247) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Temporal_Selective_Exploration|Temporal Selective Exploration for Reinforcement Learning-Guided Continuous-Discrete Flow Matching in 3D Molecular Design]] · [link](https://arxiv.org/abs/2611.33417) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_PRETZEL_A_Benchmark_for_Cyclic|PRETZEL: A Benchmark for Cyclic Peptide Structure Prediction]] · [link](https://arxiv.org/abs/2611.31708) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_DiffER2_Diffusion_Ensembles_fo|DiffER$^2$: Diffusion Ensembles for Retrosynthesis Prediction with SMILES Adapted Particle Guidance]] · [link](https://arxiv.org/abs/2611.33557) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-12-02_radar_CellGemma_Model_built_to_help_|CellGemma – Model built to help accelerate discovery of new cancer therapies]] · [link](https://deepmind.google/models/gemma/cellgemma/) · 📅 Wed, 02 Dec 2026 08:41:23 +0000
- [[2026-12-02_radar_Boost_Protein_Expression_and_P|Boost Protein Expression and Predict Variant Effects with CodonFM 5B]] · [link](https://developer.nvidia.com/blog/boost-protein-expression-and-predict-variant-effects-with-codonfm-5b/) · 📅 2026-12-01T22:33:11Z
- [[2026-12-02_radar_CellGemma_Predicting_cell_resp|CellGemma: Predicting cell responses to help accelerate cancer research]] · [link](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/cellgemma/) · 📅 Tue, 01 Dec 2026 17:06:27 +0000