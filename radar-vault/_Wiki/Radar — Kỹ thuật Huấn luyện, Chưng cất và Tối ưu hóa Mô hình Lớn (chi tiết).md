---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-06-25
status: draft
source_count: 11
---

# Kỹ thuật Huấn luyện, Chưng cất và Tối ưu hóa Mô hình Lớn — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Kỹ thuật Huấn luyện, Chưng cất và Tối ưu hóa Mô hình Lớn]] · 11 nguồn · 🗓 2026-06-25

## Tổng hợp đầy đủ

Các kỹ thuật tối ưu hóa toán học và kiến trúc huấn luyện mới đang giúp các mô hình lớn hoạt động hiệu quả và tiết kiệm tài nguyên hơn:

- **Nghiên cứu staleness trong AsyncOPD (arXiv:2606.24143v1):** Chưng cất chính sách trực tuyến không đồng bộ giúp giảm nghẽn hệ thống nhưng tạo ra dữ liệu cũ (stale-policy data). Nghiên cứu chỉ ra rằng hướng mất mát KL ảnh hưởng lớn đến vấn đề này: forward KL có trọng số giáo viên chống chịu tốt với dữ liệu cũ, trong khi reverse KL có trọng số học sinh rất dễ bị tổn thương. Việc tính toán lại tín hiệu reverse-KL theo học sinh hiện tại tại thời điểm học là giải pháp hiệu quả nhất.

- **Bộ lấy mẫu TR-CIE cho DFM (arXiv:2606.24140v1):** Bộ lấy mẫu TR-CIE gồm hai phần: tái tham số hóa thời gian dựa trên lịch trình để giảm thiểu độ cứng ở giai đoạn lấy mẫu cuối, và quy tắc cập nhật ngoại suy cường độ tích lũy tận dụng đầu ra mô hình đã lưu từ bước trước. TR-CIE chỉ yêu cầu 1 NFE mỗi bước và không tốn thêm chi phí đánh giá mô hình.

- **Chưng cất chiến lược lập luận với SGPO (arXiv:2606.24064v1):** Thay vì bắt chước từng bước giải cụ thể (dễ dẫn đến học vẹt), SGPO trích xuất các mô tả chiến lược có cấu trúc từ mô hình mạnh để hướng dẫn mô hình yếu. Phương pháp sử dụng mục tiêu forward-KL cấp token để chuyển dịch phân phối có điều kiện chiến lược vào chính sách không hướng dẫn, kết hợp trọng số thích ứng theo năng lực tự chủ của mô hình. SGPO cải thiện trung bình 2,2 điểm trên Qwen2.5-7B-Instruct đối với 4 bài kiểm tra toán học.

- **Kiểm soát độ lệch chính sách trong OPD (arXiv:2606.24084v1):** Phương pháp Blockwise Policy-Drift Gating tính toán sự dịch chuyển log-probability giữa học sinh hành vi và học sinh hiện tại trên đường dẫn token được lấy mẫu, gộp các dịch chuyển này qua các khối cố định (ví dụ: 64 token) để điều chỉnh trọng số tổn thất vị trí OPD. Thử nghiệm trên Qwen3 giúp cải thiện tỷ lệ giải toán pass@8 trung bình từ 0,4978 lên 0,5160.

- **Nén KV-Cache với CompressKV (arXiv:2606.24467v1):** Thay vì tính điểm chú ý trung bình trên tất cả các đầu (heads), CompressKV xác định các Đầu truy xuất ngữ nghĩa (SRHs) - những đầu chịu trách nhiệm nắm giữ các token đầu/cuối và các minh chứng ngữ nghĩa quan trọng ở giữa ngữ cảnh. CompressKV phân bổ ngân sách cache giữa các lớp dựa trên ước tính lỗi ngoại tuyến, giúp giữ lại 97% hiệu suất chỉ với 3% KV-cache trên LongBench.

- **Lý thuyết tăng cường dữ liệu (arXiv:2606.24418v1):** Sử dụng phân tích Fourier và lý thuyết biểu diễn nhóm hữu hạn, nghiên cứu chứng minh rằng việc tăng cường dữ liệu dựa trên một tập con ngẫu nhiên các phần tử nhóm (tăng cường một phần) vẫn đạt được tỷ lệ minimax tối ưu tương đương với việc tăng cường toàn bộ nhóm, giải thích lý do tại sao việc thực thi đối xứng xấp xỉ vẫn mang lại hiệu quả thống kê cao.

- **Differential Unfolding cho Video SCI (arXiv:2606.24153v1):** Khung DU phá vỡ thiết kế đồng nhất của các mạng mở rộng sâu (DUNs) bằng cách chia quá trình thành hai vai trò: các giai đoạn neo cấu trúc (structural anchoring) tham số cao được triển khai thưa thớt để tạo nền tảng tính năng, và các giai đoạn tiến hóa vi phân (differential evolution) trọng lượng nhẹ sử dụng Tiền nghiệm Biểu diễn Vi phân (DRP) để tinh chỉnh các tính năng này với chi phí tối thiểu.

- **Đánh giá diện rộng về hình phạt DREG (arXiv:2606.23942v1):** Qua 960 thí nghiệm, nghiên cứu chứng minh hình phạt DREG (Derivative Regularization) đạt độ chính xác tổng thể và độ chính xác trong chế độ sạch (clean-regime) cao nhất trong số các bộ điều hòa được đánh giá. DREG hoạt động đặc biệt tốt dưới kích hoạt GELU và trong điều kiện khan hiếm dữ liệu nhờ vai trò như một thiên kiến cảm nhận hình học (geometric inductive bias).

- **Tăng tốc lấy mẫu đa diện Schur-Sylvester (arXiv:2606.23867v1):** Nghiên cứu giải quyết nút thắt tính toán cấp ba ($\mathcal{O}(N^3)$) khi tính toán độ dài mã Normalized Maximum Likelihood (NML) cho các bộ ước lượng không trơn bằng cách sử dụng phần bù Schur khối và đồng nhất thức định thức Sylvester. Công thức tương đương toán học này giúp giảm độ phức tạp xuống $\mathcal{O}(k^3 + N^2 k)$, mang lại tốc độ nhanh hơn 14.100 lần trong khi vẫn đảm bảo độ chính xác số học kép.

- **Học siêu cấp MEDIC (arXiv:2606.23758v1):** MEDIC giải quyết bài toán mất cân bằng nhãn trong tổng quát hóa miền mở bằng cách thực hiện khớp gradient ngầm định đối với các phân tách tác vụ liên miền (inter-domain) và liên lớp (inter-class) đồng thời, giúp tìm ra ranh giới quyết định tối ưu cho cả miền và lớp.

- **Bộ tối ưu hóa CoVON (arXiv:2606.24007v1):** Tích hợp cơ chế thích ứng nhanh và chậm vào khung Học liên tục biến phân (VCL). CoVON làm chậm sự trôi lệch tri thức bằng cách hợp nhất các phân phối sau (posteriors) trong quá khứ để làm phân phối trước (priors) cho tương lai, triển khai trực tiếp trên bộ tối ưu hóa IVON với chi phí tương đương Adam.

---

## Nguồn (11)
- [[2026-06-24_radar_AsyncOPD_How_Stale_Can_On-Poli|AsyncOPD: How Stale Can On-Policy Distillation Be?]] · [link](https://arxiv.org/abs/2606.24143) · 📅 Wed, 24 Jun 2026 00:00:00 -0400
- [[2026-06-24_radar_A_Time-Reparameterized_Cumulat|A Time-Reparameterized Cumulative Intensity Extrapolation Sampler for Discrete Flow Matching]] · [link](https://arxiv.org/abs/2606.24140) · 📅 Wed, 24 Jun 2026 00:00:00 -0400
- [[2026-06-24_radar_Beyond_Trajectory_Imitation_St|Beyond Trajectory Imitation: Strategy-Guided Policy Optimization for LLM Reasoning]] · [link](https://arxiv.org/abs/2606.24064) · 📅 Wed, 24 Jun 2026 00:00:00 -0400
- [[2026-06-24_radar_Blockwise_Policy-Drift_Gating_|Blockwise Policy-Drift Gating for On-Policy Distillation]] · [link](https://arxiv.org/abs/2606.24084) · 📅 Wed, 24 Jun 2026 00:00:00 -0400
- [[2026-06-24_radar_CompressKV_Semantic-Retrieval-|CompressKV: Semantic-Retrieval-Guided KV-Cache Compression for Resource-Efficient Long-Context LLM Inference]] · [link](https://arxiv.org/abs/2606.24467) · 📅 Wed, 24 Jun 2026 00:00:00 -0400
- [[2026-06-24_radar_Data_Augmentation_A_Fourier_An|Data Augmentation: A Fourier Analysis Perspective]] · [link](https://arxiv.org/abs/2606.24418) · 📅 Wed, 24 Jun 2026 00:00:00 -0400
- [[2026-06-24_radar_Differential_Unfolding_Efficie|Differential Unfolding: Efficient Unfolding Reconstruction for Video Snapshot Compressive Imaging]] · [link](https://arxiv.org/abs/2606.24153) · 📅 Wed, 24 Jun 2026 00:00:00 -0400
- [[2026-06-24_radar_DREG_A_Layer-Wise_Jacobian_Reg|DREG: A Layer-Wise Jacobian Regularization as a General-Purpose Penalty]] · [link](https://arxiv.org/abs/2606.23942) · 📅 Wed, 24 Jun 2026 00:00:00 -0400
- [[2026-06-24_radar_Exact_Schur-Sylvester_Dimensio|Exact Schur-Sylvester Dimensionality Reductions for Non-Smooth Stochastic Complexity and Manifold Sampling]] · [link](https://arxiv.org/abs/2606.23867) · 📅 Wed, 24 Jun 2026 00:00:00 -0400
- [[2026-06-24_radar_Exploring_Dualistic_Meta-Learn|Exploring Dualistic Meta-Learning to Enhance Domain Generalization in Open Set Scenarios]] · [link](https://arxiv.org/abs/2606.23758) · 📅 Wed, 24 Jun 2026 00:00:00 -0400
- [[2026-06-24_radar_Fast_and_Slow_Variational_Cont|Fast and Slow Variational Continual Learning]] · [link](https://arxiv.org/abs/2606.24007) · 📅 Wed, 24 Jun 2026 00:00:00 -0400
