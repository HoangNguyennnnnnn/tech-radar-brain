---
aliases:
- PINN
- toán tử nơ-ron
- mô phỏng vật lý
- CFD
- địa vật lý
- HELIOS
- plasma nhiệt hạch
- toán tử symplectic
source_count: 19
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
type: note
updated: '2026-12-15'
---

# Học máy cho khoa học và kỹ thuật — PINN, toán tử nơ-ron, mô phỏng vật lý

> 🔬 Nghiên cứu · 19 nguồn · 🗓 🔄 Cập nhật 2026-12-04

## Điểm chính

- Mô phỏng vật lý: trình mô phỏng lai qua 'công tắc cứng' như đường dây ngắt, ô lưới bốc cháy [[2026-11-27_radar_Flipping_the_Coins_Training_Ph|nguồn]]; học mô phỏng liên tục từ quan sát thưa [[2026-11-21_radar_Breaking_the_Discretization_Ba|nguồn]]; sóng địa chấn trong môi trường phân lớp [[2026-11-21_radar_Temporal_Extrapolation_of_Elas|nguồn]]; nghịch đảo địa vật lý Bayes thay [[Radar — Phương pháp lấy mẫu SPIFFY-MCMC cho mô hình xác suất phức tạp|MCMC]] [[2026-11-27_radar_Geophysics-informed_invertible|nguồn]].
- PINN và giải PDE: quỹ đạo photon quanh hố đen (PINN-Slicer) [[2026-11-27_radar_PINN-Slicer_Exploiting_Rotatio|nguồn]]; bộ tối ưu học được theo trạng thái PDE [[2026-11-21_radar_PDE-State_Conditioning_for_Lea|nguồn]]; hệ đa agent tìm meta-solver tối ưu Pareto cho PDE [[2026-11-27_radar_Multi-agent_System_for_Automat|nguồn]]; học toán tử ngẫu nhiên liên kết [[2026-11-27_radar_Federated_Learning_with_Uncert|nguồn]].
- Kỹ thuật và dữ liệu độc quyền: học liên kết mô hình khí động học ô tô khi dữ liệu CFD là tài sản riêng của từng hãng [[2026-11-21_radar_Federated_Learning_of_Car_Aero|nguồn]]; phương trình tổn hao lõi từ tường minh [[2026-11-27_radar_Discovering_Explicit_Magnetic_|nguồn]]; nhận dạng hệ phi tuyến (DS3M) [[2026-11-21_radar_DS3M_Deep_structured_state_spa|nguồn]].
- LLM viết code khoa học: FEM-Bench mở rộng lên 17 tác vụ phần tử hữu hạn [[2026-11-21_radar_Scientific_Coding_with_Large_L|nguồn]]; kính hiển vi huỳnh quang [[2026-11-21_radar_lambdaSplit_Self-Supervised_Co|nguồn]]; truy xuất dữ liệu vũ trụ học [[2026-11-21_radar_Searching_the_Pareto_Front_Mul|nguồn]].
- Điền tín hiệu chẩn đoán thiếu trong plasma nhiệt hạch mà vẫn giữ dấu hiệu bất ổn (HELIOS) [[2026-12-03_radar_HELIOS_Generative_Multi-modal_|nguồn]].
- Mô hình nơ-ron giữ đúng vật lý: đóng mô men cho truyền bức xạ [[2026-12-03_radar_Machine_Learning_Moment_Closur|nguồn]]; toán tử symplectic cho PDE Hamilton [[2026-12-03_radar_SympNO_Intrinsic_structure-pre|nguồn]].
- Điểm hoà vốn khi PINN/PINO thay mô phỏng phần tử hữu hạn cho tấm composite hàng không [[2026-12-03_radar_What_Parameter_and_Boundary-Op|nguồn]]; dự đoán tính chất hỗn hợp như điện giải [[Radar — Ứng dụng AI trong thiết kế và phát minh vật liệu mới|pin]] [[2026-12-03_radar_Predicting_Multicomponent_Mixt|nguồn]].

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Học máy cho khoa học và kỹ thuật — PINN, toán tử nơ-ron, mô phỏng vật lý (chi tiết)|Học máy cho khoa học và kỹ thuật — PINN, toán tử nơ-ron, mô phỏng vật lý — chi tiết]]

## Nguồn (19)
- [[2026-12-03_radar_HELIOS_Generative_Multi-modal_|HELIOS: Generative Multi-modal Imputation Preserves Turbulent Instability Signatures in Fusion Plasmas]] · [link](https://arxiv.org/abs/2612.02743) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_Machine_Learning_Moment_Closur|Machine Learning Moment Closure for the Radiative Transfer Equation: Enforcing Hyperbolicity and Wave-Speed Bounds]] · [link](https://arxiv.org/abs/2612.02853) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_SympNO_Intrinsic_structure-pre|SympNO: Intrinsic structure-preserving symplectic neural operator for Hamiltonian PDEs]] · [link](https://arxiv.org/abs/2612.02462) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_What_Parameter_and_Boundary-Op|What Parameter and Boundary-Operator Revisions Cost a Physics-Informed Surrogate: Break-Even Reuse in Composite Cure-Cycle Optimization]] · [link](https://arxiv.org/abs/2612.03173) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_Predicting_Multicomponent_Mixt|Predicting Multicomponent Mixture Properties with Hierarchical Representation Learning]] · [link](https://arxiv.org/abs/2612.02688) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-11-27_radar_PINN-Slicer_Exploiting_Rotatio|PINN-Slicer: Exploiting Rotational Symmetry to Solve the Photon Orbit Equation Around a Black Hole]] · [link](https://arxiv.org/abs/2611.33953) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Multi-agent_System_for_Automat|Multi-agent System for Automatic Discovery of Pareto-optimal Meta-solvers for PDEs]] · [link](https://arxiv.org/abs/2611.31611) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Geophysics-informed_invertible|Geophysics-informed invertible operator network for Bayesian geophysical inversion]] · [link](https://arxiv.org/abs/2611.33178) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Flipping_the_Coins_Training_Ph|Flipping the Coins: Training Physical Simulators through Hard Switches]] · [link](https://arxiv.org/abs/2611.33716) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Federated_Learning_with_Uncert|Federated Learning with Uncertainty Quantification on Pseudo Label Exchange]] · [link](https://arxiv.org/abs/2611.33395) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Discovering_Explicit_Magnetic_|Discovering Explicit Magnetic Core-Loss Equations via Symbolic Sparse Identification]] · [link](https://arxiv.org/abs/2611.33364) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_lambdaSplit_Self-Supervised_Co|{\lambda}Split: Self-Supervised Content-Aware Spectral Unmixing for Fluorescence Microscopy]] · [link](https://arxiv.org/abs/2603.23647) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Temporal_Extrapolation_of_Elas|Temporal Extrapolation of Elastic Seismic Wave Propagation in Layered Media Using Neural Operators]] · [link](https://arxiv.org/abs/2611.25130) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Searching_the_Pareto_Front_Mul|Searching the Pareto Front: Multi-Objective Retrieval for Heterogeneous Scientific Modalities]] · [link](https://arxiv.org/abs/2611.23639) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Scientific_Coding_with_Large_L|Scientific Coding with Large Language Models: Evidence from Finite Element Analysis]] · [link](https://arxiv.org/abs/2611.21176) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_PDE-State_Conditioning_for_Lea|PDE-State Conditioning for Learned Optimization Using Physics-Informed Neural Networks]] · [link](https://arxiv.org/abs/2611.25185) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Federated_Learning_of_Car_Aero|Federated Learning of Car Aerodynamics Surrogates with Spectral Optimizers]] · [link](https://arxiv.org/abs/2611.25300) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_DS3M_Deep_structured_state_spa|DS3M: Deep structured state space models for nonlinear system identification on modern hardware]] · [link](https://arxiv.org/abs/2611.25274) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Breaking_the_Discretization_Ba|Breaking the Discretization Barrier of Continuous Physics Simulation Learning]] · [link](https://arxiv.org/abs/2509.17955) · 📅 Fri, 20 Nov 2026 00:00:00 -0500

## Liên quan
- [[Radar — Đánh giá khả năng biểu diễn hệ thống vật lý của các kiến trúc mạng Nơ-ron]]
- [[Radar — Giáo trình Machine Learning dựa trên Động lực học và Vật lý]]
- [[Radar — Lý thuyết nền tảng và Động lực học trong Mô hình Học sâu]]
- [[Radar — Nghiên cứu Lý thuyết Mô hình AI và Khoa học Hành vi]]