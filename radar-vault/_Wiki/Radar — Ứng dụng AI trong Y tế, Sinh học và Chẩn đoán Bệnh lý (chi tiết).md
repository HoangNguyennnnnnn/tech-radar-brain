---
source_count: 10
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-21
---

# Ứng dụng AI trong Y tế, Sinh học và Chẩn đoán Bệnh lý — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Ứng dụng AI trong Y tế, Sinh học và Chẩn đoán Bệnh lý]] · 10 nguồn · 🗓 2026-12-21

## Tổng hợp đầy đủ

Dưới đây là bản tổng hợp tin công nghệ đã được cập nhật và tích hợp đầy đủ thông tin cũ và mới:

### 1. Cảnh báo Sự cố Y tế & Chẩn đoán Lâm sàng
- **Hệ thống cảnh báo ngã sớm ở bệnh nhân Parkinson**: Thuật toán dự báo ngã trước nhiều giây dựa trên cảm biến động học (IMU) gắn ở giày và [[Radar — AI chẩn đoán qua ảnh bệnh học, mắt, răng, tim và tiêu bản máu|điện tâm đồ]] ([[Radar — AI chẩn đoán qua ảnh bệnh học, mắt, răng, tim và tiêu bản máu|ECG]]) đeo ở ngực. Nhờ trích xuất [[Radar — Sparse autoencoder và điều khiển mô hình qua đặc trưng nội bộ|đặc trưng]] từ hai [[Radar — Chuỗi thời gian và luồng dữ liệu — mô hình nền, drift, autoscaling|mô hình nền]] tảng NormWear và ECGFounder, hệ thống đạt AUROC 0.748 ở mốc dự báo trước 25 giây (dựa trên IMU) và AUROC 0.725 ở mốc 5 giây (nhờ sự kết hợp bổ trợ dữ liệu [[Radar — AI chẩn đoán qua ảnh bệnh học, mắt, răng, tim và tiêu bản máu|ECG]] tự chủ).
- **Mô hình [[Radar — Ứng dụng AI trong Y tế, Sinh học và Chẩn đoán Bệnh lý|Evidence-Bottleneck Agent]] trong chẩn đoán tâm thần**: Giải quyết hiện tượng LLM bị nhiễu bởi thông tin bệnh nhân tự chẩn đoán hoặc biểu lộ cảm xúc bằng cách trích xuất ghi chú theo từng câu, liên kết nguồn gốc và chỉ cung cấp hồ sơ bằng chứng lâm sàng đã làm sạch cho mô hình quyết định. Kết quả trên MentalBench giúp giảm ảnh hưởng của nhãn tự chẩn đoán sai từ 1.62–3.60 xuống 0.00–0.18 log-odds units; hơn 91% ghi chú được các bác sĩ tâm thần đánh giá đạt chất lượng lâm sàng.
- **Tối ưu hóa thử nghiệm lâm sàng Alzheimer**: Nghiên cứu trên dữ liệu bệnh nhân [[Radar — Nghiên cứu AI trong Y tế và Khoa học|Alzheimer]] (NCT00428389 và Mayo Clinic) ứng dụng Agentic AI kết hợp ghép điểm xu hướng (propensity-score matching). Việc phân tách nhóm lợi ích dự đoán và rủi ro dự đoán giúp xác định chính xác nhóm bệnh nhân sử dụng Rivastigmine hoặc Donepezil đạt hiệu quả giảm tỷ lệ sự cố ngoài ý muốn (HR = 0.434, P = 0.0287).

### 2. AI Y tế Đa phương thức & Suy luận
- **Mô hình InfiMed2**: Giải quyết hạn chế thiếu giải thích chuyên môn của các tập VQA ngắn. Đã được huấn luyện trên ngữ liệu 55B token chuyên ngành kết hợp chiến lược tạo câu trả lời giải thích có kiểm soát độ ổn định:
  - **InfiMed2-4B**: Đạt 66.73% chính xác sau RLVR (vượt Qwen3.5-9B).
  - **InfiMed2-27B**: Thiết lập kỷ lục mới với 73.72% độ chính xác trung bình trên 5 bộ benchmark y khoa.
- **Medical SysOne**: Với các bài toán có tập lựa chọn cố định (chẩn đoán hình ảnh, trắc nghiệm lâm sàng), việc chuyển từ giải mã tự hồi quy sinh token sang mô hình quyết định trực tiếp (System One / Jev) giúp tăng tốc độ xử lý và cải thiện khả năng từ chối trả lời (abstention) khi độ tin cậy thấp.
- **Khung DELVE**: Đóng vai trò trọng tài lựa chọn giữa các hành động **Keep**, **Refine**, **Override**, và **Abstain** khi có mâu thuẫn giữa LLM và công cụ thị giác chuyên môn, giúp nâng chỉ số Localization IoU từ 0.430 lên 0.572 trên MedArbLoc-Bench.

### 3. Sinh học Tính toán & Phát triển Thuốc
- **Kỹ thuật Permuted Evolutionary Tuning**: Áp dụng mục tiêu giải mã chuỗi đồng dạng bị đảo trật tự để tinh chỉnh mô hình protein ProtT5:
  - Tăng hệ số tương quan Spearman trong dự đoán hiệu ứng biến thể đơn (substitutions) từ 0.397 lên 0.432 (vượt qua mô hình ESM2 là 0.414).
  - Đột phá lớn nhất nằm ở khả năng dự đoán các đột biến thêm/bớt axit amin (indels), tăng chỉ số từ 0.215 lên 0.491.
- **DuET-MD**: Điều hướng quá trình lấy mẫu chuyển đổi cấu hình protein hiếm thông qua hai quá trình hạt song song mà không cần huấn luyện lại mô hình surrogate.
- **Agentic-TPH**: Tự động thu thập dữ liệu thí nghiệm mới, huấn luyện lại mô hình và đề xuất các ứng viên TCR-pMHC cho các nhà nghiên cứu, đạt độ chính xác recall top-100 lên đến 44.3%.
- **Mô hình BRUSH**: Biểu diễn phân tử và tế bào trong không gian khái niệm chung giải thích được, cho phép các nhà khoa học truy vết trực tiếp từ mảnh hóa học đến thay đổi hình thái tế bào tương ứng.

## Nguồn (10)
- [[2026-12-17_radar_Agentic_AI_for_Real-World_Evid|Agentic AI for Real-World Evidence-Driven Eligibility Optimization in Clinical Trials]] · [link](https://arxiv.org/abs/2612.23428) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_Evidence-Bottleneck_Agent_for_|Evidence-Bottleneck Agent for Psychiatric Diagnosis: Measuring and Restricting What Moves the Decision]] · [link](https://arxiv.org/abs/2612.23655) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_DuET-MD_Training-Free_Rare-Eve|DuET-MD: Training-Free Rare-Event Steering for Frozen Molecular Dynamics Surrogates]] · [link](https://arxiv.org/abs/2612.23629) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-16_radar_Continual_evolution_of_TCR-pMH|Continual evolution of TCR-pMHC binding prediction with a multi-agent virtual dry-wet loop]] · [link](https://arxiv.org/abs/2612.19276) · 📅 Tue, 15 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_Fast_Decisions_Like_Jev_Dissec|Fast Decisions Like Jev: Dissecting System One Modeling for Multimodal Medical Reasoning]] · [link](https://arxiv.org/abs/2612.23041) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_DELVE_Learning_Model-Tool_Arbi|DELVE: Learning Model-Tool Arbitration for Medical Reasoning Localization]] · [link](https://arxiv.org/abs/2612.23555) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_BRUSH_Bottleneck_Retrieval_Usi|BRUSH: Bottleneck Retrieval Using Stain-level Human-interpretable concepts]] · [link](https://arxiv.org/abs/2612.23259) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_Predicting_falls_and_near_fall|Predicting falls and near falls with wearable IMU and ECG in parkinson]] · [link](https://arxiv.org/abs/2612.03135) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_Permuted_Evolutionary_Tuning_I|Permuted Evolutionary Tuning Improves Protein Language Modeling for Variant Effect Prediction]] · [link](https://arxiv.org/abs/2612.04304) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_InfiMed2_Medical_MLLMs_from_He|InfiMed2: Medical MLLMs from Heterogeneous Evidence and Stability-Aware Explanatory Supervision]] · [link](https://arxiv.org/abs/2609.34798) · 📅 Thu, 03 Dec 2026 00:00:00 -0500