---
source_count: 11
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-07-22
---

# Nghiên cứu Tối ưu hóa, Căn chỉnh & Đánh giá LLM — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Nghiên cứu Tối ưu hóa, Căn chỉnh & Đánh giá LLM]] · 11 nguồn · 🗓 2026-07-22

## Tổng hợp đầy đủ

- **[[Radar — Nghiên cứu Tối ưu hóa, Căn chỉnh & Đánh giá LLM|PsiLogic]] - Cải tiến [[Radar — Nghiên cứu AI- Học máy Lý thuyết & Thuật toán Tối ưu|thuật toán tối ưu]] hóa Adam:** [[Radar — Nghiên cứu Tối ưu hóa, Căn chỉnh & Đánh giá LLM|PsiLogic]] bổ sung một Thuật ngữ Triệt tiêu Chủ động (Active Cancellation Term) được kiểm soát bởi một trung bình trượt lũy thừa kép (EMA) của các chuẩn gradient chuẩn hóa theo quy mô. Bộ phát hiện hỗn loạn này sẽ tăng cường giảm chấn khi các thống kê gradient không ổn định (giai đoạn đầu huấn luyện) và mờ dần về 0 khi quá trình huấn luyện ổn định, cung cấp một cơ chế khởi động (warmup) ngầm định. Thử nghiệm trên [[NVIDIA]] H100 cho thấy [[Radar — Nghiên cứu Tối ưu hóa, Căn chỉnh & Đánh giá LLM|PsiLogic]] đạt chỉ số kiểm định tốt nhất trong 3 trên 4 môi trường so với Adam, AdamW và Lion.
- **[[Radar — Nghiên cứu Tối ưu hóa, Căn chỉnh & Đánh giá LLM|Normalized Rewards]] ngăn chặn quá tối ưu hóa:** Các thuật toán căn chỉnh trực tiếp (DAAs) như DPO thường bị quá tối ưu hóa mô hình phần thưởng ngầm định, làm giảm xác suất của các phản hồi được ưu tiên trong tập dữ liệu. Nghiên cứu đề xuất thêm một thuật ngữ điều hòa (regularization term) để duy trì tổng xác suất chuẩn hóa theo độ dài của các phản hồi được chọn và bị từ chối. Áp dụng vào DPO và SimPO trên Llama-3.1-8B-Instruct giúp tăng hơn 20% điểm AlpacaEval2 và hơn 9% hiệu năng trên các benchmark chung.
- **BACON - Hiệu chuẩn AI Judge bằng ngân sách con người:** Đánh giá bằng AI Judge có thể bị thiên vị và phụ thuộc vào từng mục tiêu cụ thể. BACON đề xuất quy trình 4 giai đoạn: xây dựng các đặc trưng bổ trợ đầy đủ cho mọi mục mục tiêu (điểm số từ nhiều AI Judge, thống kê độ bất định cấp token, embedding ngữ cảnh), thu thập nhãn con người cho một tập con nhỏ được lấy mẫu, và huấn luyện một mô hình kết quả chéo (cross-fitted outcome model) để tạo ra các dự đoán thay thế được hiệu chuẩn. Phương pháp này giúp giảm thiểu sai lệch và phương sai so với việc chỉ sử dụng AI Judge thuần túy.
- **Tấn công suy luận thành viên [[Radar — Nghiên cứu Tối ưu hóa, Căn chỉnh & Đánh giá LLM|JUMP]] trên dLLM:** [[Radar — Nghiên cứu Tối ưu hóa, Căn chỉnh & Đánh giá LLM|JUMP]] (Joint Uncertainty-Guided Mask Probing) là phương pháp tấn công suy luận thành viên (MIA) một lượt quét (single-pass) dành cho các mô hình ngôn ngữ khuếch tán rời rạc (dLLMs). JUMP tận dụng khả năng giải mã song song và giải mã theo thứ tự bất kỳ của dLLM để chọn ra các vị trí có độ tin cậy tham chiếu thấp, sau đó che (mask) các vị trí này đồng thời và tính toán thống kê khoảng cách tái dựng. Trên mô hình LLaDA-8B-Base, JUMP cải thiện ROC-AUC trung bình từ 0.82 lên 0.90 so với phương pháp SAMA trước đó, đồng thời giảm đáng kể số lượt truy vấn.
- **PriorProof - Đo lường độ mới của chứng minh toán học:** Phương pháp này đánh giá độ không chuẩn mực theo thời gian của các lộ trình chứng minh trong toán học hình thức (Lean). PriorProof trích xuất dấu chân phụ thuộc (dependency footprint) của một định lý Lean và tính điểm ngạc nhiên có trọng số (weighted surprisal) dựa trên một phân phối tiên nghiệm được xây dựng từ một bản chụp (snapshot) lịch sử của thư viện Mathlib trước đó. Phương pháp đạt độ đồng thuận 69.7% với các chuyên gia đánh giá con người.
- **Exact Network Surgery - Phẫu thuật mạng chính xác:** Formal hóa việc chèn trực tiếp một khối residual vào một đồ thị tính toán đang hoạt động sao cho: hàm mạng được bảo toàn chính xác bit-by-bit dưới các giả thuyết dấu phẩy động cụ thể, và các tham số được chèn vào có thể huấn luyện được ngay lập tức. Nghiên cứu chỉ ra một cấu hình suy thoái (phép chiếu đầu ra khởi tạo bằng 0 kết hợp với cổng bằng 0) là một điểm yên ngựa chính xác mà gradient descent không thể thoát ra, và đề xuất giải pháp khắc phục được xác thực trên NeuroDSL trong Julia.
- **[[Radar — Nghiên cứu Tối ưu hóa, Căn chỉnh & Đánh giá LLM|Weights to Words]] - Dịch trọng số thành ngôn ngữ:** Phương pháp tự động khám phá các chiều ưu tiên liên quan đến miền cụ thể từ một tập dữ liệu lựa chọn, mô tả chúng bằng ngôn ngữ tự nhiên và ghép nối với một vectơ trong không gian biểu diễn của mô hình. Điều này giúp người vận hành con người có thể kiểm tra, phản đối hoặc chỉnh sửa các suy luận ưu tiên của mô hình trong thời gian thực.
- **Diversity-Oriented Fine-Tuning phát hiện ảo giác:** Phương pháp tinh chỉnh hướng tới sự đa dạng (SFT và DPO) khuyến khích mô hình tạo ra các câu trả lời đa dạng hơn khi gặp thông tin không chắc chắn. Điều này ngăn mô hình tạo ra các câu trả lời sai giống hệt nhau qua nhiều lần chạy, từ đó làm tăng entropy ngữ nghĩa của các câu trả lời ảo giác và giúp các bộ phát hiện dựa trên entropy hoạt động hiệu quả hơn.
- **Định lượng độ bất định trong bảng xếp hạng LLM:** Nghiên cứu phân tích các nguồn gây bất định trong benchmark MMLU, chỉ ra rằng sự biến động thứ hạng giữa các chủ đề của MMLU là rất lớn và đề xuất sửa đổi các kiểm định giả thuyết để so sánh chính xác hơn năng lực thực sự của các LLM hàng đầu.

---

## Nguồn (11)
- [[2026-07-21_radar_PriorProof_A_Point-in-Time_Mea|PriorProof: A Point-in-Time Measure of Technique Novelty for Formal Proofs]] · [link](https://arxiv.org/abs/2607.16997) · 📅 Tue, 21 Jul 2026 00:00:00 -0400
- [[2026-07-21_radar_JUMP_Single-Pass_Membership_In|JUMP: Single-Pass Membership Inference on Fine-Tuned Diffusion Language Models]] · [link](https://arxiv.org/abs/2607.16207) · 📅 Tue, 21 Jul 2026 00:00:00 -0400
- [[2026-07-21_radar_BACON_Budgeted_Human_Calibrati|BACON: Budgeted Human Calibration for Modeling and Evaluation with Multiple AI Judges]] · [link](https://arxiv.org/abs/2607.16239) · 📅 Tue, 21 Jul 2026 00:00:00 -0400
- [[2026-07-21_radar_PsiLogic_Chaos-Aware_Active_Ca|PsiLogic: Chaos-Aware Active Cancellation for Adam with a Fair Cross-Domain Benchmark]] · [link](https://arxiv.org/abs/2607.16268) · 📅 Tue, 21 Jul 2026 00:00:00 -0400
- [[2026-07-21_radar_Normalized_Rewards_for_Prefere|Normalized Rewards for Preference Optimization]] · [link](https://arxiv.org/abs/2607.16240) · 📅 Tue, 21 Jul 2026 00:00:00 -0400
- [[2026-07-21_radar_K-IPO_Kendall-constrained_Impo|K-IPO: Kendall-constrained Importance Preserving Oversampling for Imbalanced Tabular Data]] · [link](https://arxiv.org/abs/2607.16478) · 📅 Tue, 21 Jul 2026 00:00:00 -0400
- [[2026-07-21_radar_Exact_Network_Surgery_Function|Exact Network Surgery: Functional Invariance and Gradient Plasticity in Reactive Computational Graphs]] · [link](https://arxiv.org/abs/2607.16568) · 📅 Tue, 21 Jul 2026 00:00:00 -0400
- [[2026-07-21_radar_Reducing_Per-Sample_Harm_in_St|Reducing Per-Sample Harm in Stochastic Optimization]] · [link](https://arxiv.org/abs/2607.16261) · 📅 Tue, 21 Jul 2026 00:00:00 -0400
- [[2026-07-21_radar_From_Weights_to_Words_Expressi|From Weights to Words: Expressing and Editing Preference Model Inferences in Natural Language]] · [link](https://arxiv.org/abs/2607.16232) · 📅 Tue, 21 Jul 2026 00:00:00 -0400
- [[2026-07-21_radar_Diversity-Oriented_Fine-Tuning|Diversity-Oriented Fine-Tuning for Uncertainty-Based Hallucination Detection]] · [link](https://arxiv.org/abs/2607.16643) · 📅 Tue, 21 Jul 2026 00:00:00 -0400
- [[2026-07-21_radar_Quantifying_Ranking_Uncertaint|Quantifying Ranking Uncertainty in LLM Benchmarks]] · [link](https://arxiv.org/abs/2607.16259) · 📅 Tue, 21 Jul 2026 00:00:00 -0400