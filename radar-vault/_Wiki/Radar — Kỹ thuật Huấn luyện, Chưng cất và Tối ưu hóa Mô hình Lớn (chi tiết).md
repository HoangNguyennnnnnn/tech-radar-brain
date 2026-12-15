---
source_count: 21
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: '2026-07-07'
---

# Kỹ thuật Huấn luyện, Chưng cất và Tối ưu hóa Mô hình Lớn — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Kỹ thuật Huấn luyện, Chưng cất và Tối ưu hóa Mô hình Lớn]] · 21 nguồn · 🗓 2026-07-05

## Tổng hợp đầy đủ

Các [[Radar — Kỹ thuật Tối ưu hóa, Huấn luyện và Tinh chỉnh Mô hình AI|kỹ thuật tối ưu hóa]] [[Radar — Mô hình đa phương thức GPT-6.3 Astra từ OpenAI|toán học]], kiến trúc huấn luyện mới và các phương pháp tối ưu hệ thống đang giúp các mô hình lớn hoạt động hiệu quả, chính xác và tiết kiệm tài nguyên hơn:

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

- **Huấn luyện dung lỗi với DeadPool:** DeadPool giải quyết bài toán dung lỗi trong huấn luyện LLM quy mô lớn (hàng chục nghìn GPU). DeadPool cho phép khôi phục quá trình huấn luyện thông qua cơ chế "hot-swapping" (thay thế nóng các nút bị lỗi bằng nút dự phòng mà không cần dừng toàn bộ tiến trình huấn luyện). Cơ chế này được hỗ trợ bởi kỹ thuật sao lưu trong bộ nhớ (in-memory checkpointing) không tốn tài nguyên và giao thức tái cấu trúc bộ truyền thông tại thời điểm chạy (runtime). Thử nghiệm trên quy mô lên tới 512 GPU [[Radar — NVIDIA thống trị phần cứng và tối ưu hóa hiệu năng AI|NVIDIA]] A100 cho thấy DeadPool đạt mức overhead bằng 0 khi hệ thống chạy bình thường.

- **Luật mở rộng quy mô ba thành phần:** Nghiên cứu đề xuất một luật mở rộng quy mô mới tính đến kích thước mô hình, dữ liệu huấn luyện, đồng thời phân tách rõ ràng dữ liệu thành số bước huấn luyện và kích thước batch. Luật này giúp khôi phục chính xác xu hướng mở rộng của kích thước batch tối ưu và có thể được khớp một cách mạnh mẽ với số lượng lượt chạy thử nghiệm ít hơn đáng kể.

- **Tấn công hộp đen NightVision:** Phương pháp NightVision cho phép ước lượng các thông số kiến trúc ẩn của LLM (chiều ẩn, độ sâu, số lượng tham số) ngay cả khi các nhà cung cấp API thương mại đã thắt chặt bảo mật (chỉ trả về một logit duy nhất cho mỗi token và không cho phép can thiệp logit bias). NightVision sử dụng kỹ thuật gợi ý tập hợp chung (common set prompting) kết hợp phân tích phổ và đo lường thời gian trả về token đầu tiên (TTFT). Thử nghiệm trên 32 LLM mã nguồn mở cho thấy sai số tương đối trung bình của chiều ẩn chỉ là 23% (9% với mô hình MoE).

- **Khôi phục dữ liệu huấn luyện với WARP:** Khung WARP (Weight-Space Analysis for Recovering Training Data Portfolios) giúp khôi phục tỷ lệ phân bổ các nguồn dữ liệu huấn luyện (domain mixture weights) của một mô hình tinh chỉnh trực tiếp từ trọng số được công bố của nó. WARP nội suy giữa mô hình gốc và mô hình tinh chỉnh bằng kỹ thuật model merging để tạo ra các checkpoint giả lập, từ đó trích xuất các đặc trưng hình học trong không gian trọng số và ánh xạ chúng thành tỷ lệ dữ liệu.

- **Định cỡ độ tự tin với C3RL và CAS:** Đề xuất thuật toán C3RL (Correctness and Confidence Calibration [[Radar — Robot học và Học tăng cường (Robotics & Reinforcement Learning)|Reinforcement Learning]]) giúp định cỡ chính xác độ tự tin của LLM trong quá trình huấn luyện RL, tránh hiện tượng mô hình tự tin thái quá khi đưa ra thông tin sai lệch (ảo tưởng). Dựa trên độ tự tin đã được định cỡ, nghiên cứu giới thiệu chiến lược CAS (Confidence-based Adaptive Test Time Scaling) giúp phân bổ tài nguyên tính toán động khi suy luận, giúp giảm ngân sách suy luận mà vẫn duy trì độ chính xác.

- **Giải quyết lỗi "ghost memory" bằng ATMA:** Nghiên cứu đề xuất ATMA, một lớp phủ nhận biết trạng thái dành cho các hệ thống bộ nhớ dài hạn của tác tử LLM nhằm giải quyết lỗi "ghost memory" (hiện tượng các sự thật cũ, hiện tại và chuyển tiếp cùng tồn tại trong ngân hàng bộ nhớ, bị trộn lẫn khi truy xuất và làm sai lệch câu trả lời). ATMA gắn nhãn rõ ràng cho các bản ghi và xây dựng các gói bằng chứng theo góc nhìn trạng thái được yêu cầu. Nghiên cứu cũng giới thiệu bộ chuẩn LTP (LoCoMo Temporal Plus) để đo lường lỗi này.

- **Chưng cất bộ nhớ quy trình (PMD):** Nghiên cứu đề xuất phương pháp Procedural Memory Distillation (PMD) cho các mô hình ngôn ngữ tự cải thiện. Thay vì chỉ cập nhật chính sách từ tín hiệu đúng/sai ở cấp độ tập phim (episode-local) như trong RLVR hay SDPO, PMD chuyển đổi các tín hiệu liên phiên (cross-episode) thành bộ nhớ quy trình (gồm quỹ đạo thô, chiến lược tự phản chiếu và các mẫu hành vi lặp lại) và chưng cất trực tiếp vào trọng số của mô hình trong quá trình huấn luyện, giúp mô hình không cần bộ nhớ khi suy luận.

- **Loại bỏ trùng lặp tài liệu với SemHash-LLM:** Khung SemHash-LLM giải quyết bài toán loại bỏ trùng lặp tài liệu quy mô lớn mà vẫn giữ nguyên tính tương đương ngữ nghĩa. Phương pháp này kết hợp băm chiếu ngữ nghĩa (semantic projection hashing), MinHash trọng số chú ý, học ranh giới tương phản và phân xử bằng LLM có chọn lọc, giúp đạt chất lượng phát hiện trùng lặp cao với chi phí xác thực bằng mạng thần kinh dưới 1%.

- **Sách lý thuyết học sâu:** Cuốn sách "From Approximation to Emergence: A Theory of Deep Learning" phát triển một hệ thống lý thuyết thống nhất, tập trung vào chứng minh toán học cho học sâu hiện đại, đi từ nền tảng cổ điển (xấp xỉ, tối ưu hóa, tổng quát hóa) đến các cơ chế đương đại (quá tham số hóa, mô hình tạo sinh, [[Radar — Lý thuyết, Tiền huấn luyện & Cơ chế Hoạt động của LLM|transformer]], học trong ngữ cảnh, luật mở rộng quy mô, sự trỗi dậy - [[Radar — Động lực hình học hai giai đoạn giải thích hiện tượng bộc phát ở LLM|emergence]]).

- **Hướng dẫn chạy [[Radar — Tối ưu hóa và Hiệu suất LLM cục bộ|LLM cục bộ]]:** Hướng dẫn của jamesob về việc tự chạy các LLM SOTA cục bộ. Chi phí dao động từ 2.000 USD (chạy được Qwen và STT tốt) đến 40.000 USD (chạy được mô hình gần tương đương Claude Opus). Cấu hình phần cứng đề xuất gồm CPU EPYC thế hệ trước + RAM DDR4 cũ (5,6k USD), 4 card đồ họa RTX PRO 6000 (384GB VRAM), bộ chuyển mạch PCIe từ c-payne.com để các GPU giao tiếp peer-to-peer, chạy trong các container Docker.

## Nguồn (21)
- [[2026-07-04_radar_Jamesobs_guide_to_running_SOTA|Jamesob's guide to running SOTA LLMs locally]] · [link](https://github.com/jamesob/local-llm) · 📅 Fri, 03 Jul 2026 15:03:43 +0000
- [[2026-07-04_radar_Procedural_Memory_Distillation|Procedural Memory Distillation: Online Reflection for Self-Improving Language Models]] · [link](https://arxiv.org/abs/2607.01480) · 📅 Fri, 03 Jul 2026 00:00:00 -0400
- [[2026-07-04_radar_From_Approximation_to_Emergenc|From Approximation to Emergence: A Theory of Deep Learning]] · [link](https://arxiv.org/abs/2607.01311) · 📅 Fri, 03 Jul 2026 00:00:00 -0400
- [[2026-07-04_radar_SemHash-LLM_A_Multi-Granularit|SemHash-LLM: A Multi-Granularity Semantic Hashing Framework for Document Deduplication]] · [link](https://arxiv.org/abs/2607.01601) · 📅 Fri, 03 Jul 2026 00:00:00 -0400
- [[2026-07-04_radar_Scaling_with_Confidence_Calibr|Scaling with Confidence: Calibrating Confidence of LLMs for Adaptive Test Time Scaling]] · [link](https://arxiv.org/abs/2607.01612) · 📅 Fri, 03 Jul 2026 00:00:00 -0400
- [[2026-07-04_radar_Black-Box_Inference_of_LLM_Arc|Black-Box Inference of LLM Architectural Properties with Restrictive API Access]] · [link](https://arxiv.org/abs/2607.01313) · 📅 Fri, 03 Jul 2026 00:00:00 -0400
- [[2026-07-04_radar_WARP_Weight-Space_Analysis_for|WARP: Weight-Space Analysis for Recovering Training Data Portfolios]] · [link](https://arxiv.org/abs/2607.01686) · 📅 Fri, 03 Jul 2026 00:00:00 -0400
- [[2026-07-04_radar_DeadPool_Resilient_LLM_Trainin|DeadPool: Resilient LLM Training with Hot-Swapping via Zero-Overhead Checkpoint]] · [link](https://arxiv.org/abs/2607.01646) · 📅 Fri, 03 Jul 2026 00:00:00 -0400
- [[2026-07-04_radar_How_to_Allocate_Your_Tokens_Sc|How to Allocate Your Tokens? Scaling Laws with Training Steps and Batch Size]] · [link](https://arxiv.org/abs/2607.01487) · 📅 Fri, 03 Jul 2026 00:00:00 -0400
- [[2026-07-04_radar_A-TMA_Decoupling_State-Aware_M|A-TMA: Decoupling State-Aware Memory Failures in Long-Term Agent Memory]] · [link](https://arxiv.org/abs/2607.01935) · 📅 Fri, 03 Jul 2026 00:00:00 -0400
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

## Liên quan
- [[Radar — Kỹ thuật Tối ưu hóa, Huấn luyện và Tinh chỉnh Mô hình AI]]
- [[Radar — Tác nhân AI và Khả năng Giải thích Mô hình]]