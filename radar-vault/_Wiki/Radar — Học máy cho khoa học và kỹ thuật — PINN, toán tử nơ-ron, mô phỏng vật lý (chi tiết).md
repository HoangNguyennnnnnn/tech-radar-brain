---
source_count: 19
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: '2026-12-15'
---

# Học máy cho khoa học và kỹ thuật — PINN, toán tử nơ-ron, mô phỏng vật lý — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Học máy cho khoa học và kỹ thuật — PINN, toán tử nơ-ron, mô phỏng vật lý]] · 19 nguồn · 🗓 2026-12-04

## Tổng hợp đầy đủ

14 bài arXiv về học máy cho mô phỏng và tính toán khoa học, kỹ thuật.

- [[Radar — Học máy cho khoa học và kỹ thuật — PINN, toán tử nơ-ron, mô phỏng vật lý|PINN]]-Slicer: tận dụng đối xứng quay để giải phương trình quỹ đạo photon quanh hố đen bằng mạng nơ-ron có ràng buộc vật lý trên miền dài mà không phải huấn luyện lại. [[2026-11-27_radar_PINN-Slicer_Exploiting_Rotatio|nguồn]]
- Hệ đa agent tự khám phá meta-solver tối ưu Pareto cho phương trình đạo hàm riêng — đề xuất, phản biện, cài đặt, đánh giá tổ hợp Krylov, tiền điều kiện… [[2026-11-27_radar_Multi-agent_System_for_Automat|nguồn]]
- Mạng toán tử khả nghịch có ràng buộc [[Radar — Học máy cho khoa học và kỹ thuật — PINN, toán tử nơ-ron, mô phỏng vật lý|địa vật lý]] cho nghịch đảo [[Radar — Học máy cho khoa học và kỹ thuật — PINN, toán tử nơ-ron, mô phỏng vật lý|địa vật lý]] kiểu Bayes, thay [[Radar — Phương pháp lấy mẫu SPIFFY-MCMC cho mô hình xác suất phức tạp|MCMC]] vốn tốn quá nhiều mô phỏng thuận. [[2026-11-27_radar_Geophysics-informed_invertible|nguồn]]
- Huấn luyện trình [[Radar — Học máy cho khoa học và kỹ thuật — PINN, toán tử nơ-ron, mô phỏng vật lý|mô phỏng vật lý]] lai qua các 'công tắc cứng' (đường dây điện ngắt, ô lưới bốc cháy, mô não khử cực) — nơi hàm mất mát gián đoạn. [[2026-11-27_radar_Flipping_the_Coins_Training_Ph|nguồn]]
- Học liên kết có định lượng bất định qua trao đổi nhãn giả cho học toán tử ngẫu nhiên (phương trình đạo hàm riêng ngẫu nhiên). [[2026-11-27_radar_Federated_Learning_with_Uncert|nguồn]]
- Khám phá phương trình tổn hao lõi từ dạng tường minh bằng nhận dạng thưa ký hiệu — chính xác hơn phương trình Steinmetz mà vẫn diễn giải được. [[2026-11-27_radar_Discovering_Explicit_Magnetic_|nguồn]]
- λSplit: tách phổ tự giám sát có nhận biết nội dung cho kính hiển vi huỳnh quang, thay phương pháp từng pixel dùng bình phương tối thiểu. [[2026-11-21_radar_lambdaSplit_Self-Supervised_Co|nguồn]]
- Ngoại suy theo thời gian sự truyền sóng địa chấn đàn hồi trong môi trường phân lớp bằng toán tử nơ-ron. [[2026-11-21_radar_Temporal_Extrapolation_of_Elas|nguồn]]
- Tìm biên Pareto: truy xuất đa mục tiêu cho dữ liệu khoa học dị phương thức trong vũ trụ học (các khảo sát phủ vùng trời và bước sóng khác nhau). [[2026-11-21_radar_Searching_the_Pareto_Front_Mul|nguồn]]
- Lập trình khoa học bằng LLM — bằng chứng từ phân tích phần tử hữu hạn: mở rộng FEM-Bench lên 17 tác vụ phi tuyến, phụ thuộc lịch sử, nơi tính đúng số học là then chốt. [[2026-11-21_radar_Scientific_Coding_with_Large_L|nguồn]]
- Điều kiện hoá theo trạng thái PDE cho bộ tối ưu học được của mạng nơ-ron có ràng buộc vật lý ([[Radar — Học máy cho khoa học và kỹ thuật — PINN, toán tử nơ-ron, mô phỏng vật lý|PINN]]). [[2026-11-21_radar_PDE-State_Conditioning_for_Lea|nguồn]]
- Học liên kết mô hình thay thế khí động học ô tô bằng bộ tối ưu phổ — CFD mất hàng giờ, dữ liệu thiết kế là tài sản độc quyền của từng hãng. [[2026-11-21_radar_Federated_Learning_of_Car_Aero|nguồn]]
- DS3M: mô hình không gian trạng thái có cấu trúc sâu cho nhận dạng hệ động lực phi tuyến, chạy hiệu quả trên phần cứng hiện đại. [[2026-11-21_radar_DS3M_Deep_structured_state_spa|nguồn]]
- Vượt rào rời rạc hoá khi học [[Radar — Học máy cho khoa học và kỹ thuật — PINN, toán tử nơ-ron, mô phỏng vật lý|mô phỏng vật lý]] liên tục từ quan sát thưa và phân bố ngẫu nhiên. [[2026-11-21_radar_Breaking_the_Discretization_Ba|nguồn]]

**🔄 Bổ sung 2026-12-04:**
5 bài arXiv (3/12) về học máy cho vật lý, hoá học và kỹ thuật.

- HELIOS: mô hình sinh flow-matching tự giám sát điền tín hiệu chẩn đoán bị thiếu trong plasma nhiệt hạch mà vẫn giữ dấu hiệu bất ổn rối [[2026-12-03_radar_HELIOS_Generative_Multi-modal_|nguồn]]
- Đóng mô men bằng mạng nơ-ron cho phương trình truyền bức xạ, bảo đảm tính hyperbolic và tốc độ [[Radar — Sparse autoencoder và điều khiển mô hình qua đặc trưng nội bộ|đặc trưng]] không vượt tốc độ ánh sáng [[2026-12-03_radar_Machine_Learning_Moment_Closur|nguồn]]
- SympNO: [[Radar — Học máy cho khoa học và kỹ thuật — PINN, toán tử nơ-ron, mô phỏng vật lý|toán tử nơ-ron]] bảo toàn cấu trúc symplectic nội tại để học ánh xạ dòng của PDE Hamilton [[2026-12-03_radar_SympNO_Intrinsic_structure-pre|nguồn]]
- Tính điểm hoà vốn: [[Radar — Học máy cho khoa học và kỹ thuật — PINN, toán tử nơ-ron, mô phỏng vật lý|PINN]]/PINO phải được dùng lại bao nhiêu lần mới đáng thay mô phỏng phần tử hữu hạn khi tối ưu chu trình đóng rắn tấm composite carbon-epoxy hàng không [[2026-12-03_radar_What_Parameter_and_Boundary-Op|nguồn]]
- Dự đoán tính chất hỗn hợp nhiều thành phần (điện giải [[Radar — Ứng dụng AI trong thiết kế và phát minh vật liệu mới|pin]], chất lỏng ion, dung môi eutectic sâu) bằng học biểu diễn phân cấp, không cố định vai trò dung môi hay muối [[2026-12-03_radar_Predicting_Multicomponent_Mixt|nguồn]]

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
- [[Radar — Giáo trình Machine Learning dựa trên Động lực học và Vật lý]]