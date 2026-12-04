---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-12-04
status: draft
source_count: 12
---

# Nghiên cứu Lý thuyết Mô hình AI và Khoa học Hành vi — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Nghiên cứu Lý thuyết Mô hình AI và Khoa học Hành vi]] · 12 nguồn · 🗓 2026-12-04

## Tổng hợp đầy đủ

Trong lý thuyết học sâu, nghiên cứu về cơ chế chú ý tuyến tính Hebbian khẳng định rằng khi được tự do lựa chọn biểu diễn key-value, dung lượng lưu trữ truy xuất chính xác đạt mức $d$, nhưng với yêu cầu tái tạo gần đúng hoặc định danh, dung lượng đạt mức siêu tuyến tính $\Omega(d^{4/3}/(\log d)^{1/3})$ và có ngưỡng trên $O(d^2)$. Với mạng thần kinh bậc hai (Quadratic Random-Feature Model), các nhà khoa học đã xây dựng công thức khép kín chứng minh việc học đặc trưng làm thay đổi hệ số nhân của quy luật scaling law nhưng giữ nguyên số mũ biểu diễn.

Ứng dụng AI cho toán lý, khung PGME-AWL giải quyết tình trạng lệch biên độ tổn thất trong mạng PINN khi dựng lại trường vật lý không đồng nhất, giúp giảm lỗi relative $L_2$ tới 96.40% trên bài toán Maxwell. Phương pháp lặp IterCorr (Iterative Physics-informed Corrections) cải thiện việc giải PDE bằng cách bổ sung các bước hiệu chỉnh cộng gộp được điều hòa qua nhiễu luyện kim.

Về mặt đo lường và dữ liệu, công cụ Loss Landscape Analysis (LLA) phiên bản 1.3 bổ sung 4 chỉ số phân tích phân bố embedding, giúp giải thích khoảng cách tổng quát hóa khi có dịch chuyển miền dữ liệu (domain shift). Phương pháp EvoSelect tối ưu hóa việc chọn lọc dữ liệu tổng hợp (synthetic data) cho LLM thông qua bài toán Vận tải Tối ưu (Optimal Transport), cân bằng giữa độ tương thích tác vụ và tính đa dạng. Phân tích về phân bổ tín dụng (Credit Assignment) trong RL mở rộng Định lý Lý trí Profit Sharing cho các hàm thưởng giảm dần theo cấp số nhân $\gamma \leq 1/(L+1)$. Nghiên cứu ngưỡng Bradley-Terry Regression cho thấy tổn thất kiểm tra của đầu phân loại xếp hạng phân kỳ đúng bằng hạng đồ thị (graph rank) của dữ liệu so sánh đôi.

Đối với khoa học hành vi và xã hội, nghiên cứu kiểm định các bộ phân loại văn bản đo lường giá trị con người (theo thuyết Schwartz) chỉ ra rằng việc căn chỉnh ngưỡng xác suất giúp khớp tổng số đề cập giá trị trên toàn bộ tập dữ liệu, nhưng để so sánh đúng giữa các nhóm ngôn ngữ cần có sự hiệu chỉnh từ tài liệu được gán nhãn của chính nhóm đó. Mô hình CCDIP (Cognition-Conditioned Deep Inverse Planning) ước tính thành công các tham số nhận thức và chiến lược chia nhỏ tác vụ của con người từ dữ liệu hành vi lái xe thực tế. Trong hạ tầng phân tán, Onchain Labs đề xuất tài khoản thông minh gán với NFT, cho phép phân quyền, cấp ngân sách và ghi nhận đóng góp của AI agent trong các dự án khoa học phi tập trung (DeSci).

## Nguồn (12)
- [[2026-12-04_radar_Physics-Guided_Moment_Estimati|Physics-Guided Moment Estimation Adaptive Weighting Learning for Heterogeneous Field Reconstruction]] · [link](https://arxiv.org/abs/2612.03349) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_Onchain_Labs_A_Smart_Account_P|Onchain Labs: A Smart Account Primitive for Human and AI Agent Research Teams]] · [link](https://arxiv.org/abs/2612.02549) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_Neural_Scaling_Laws_in_Quadrat|Neural Scaling Laws in Quadratic Neural Networks]] · [link](https://arxiv.org/abs/2612.03672) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_Measuring_Human_Values_in_Text|Measuring Human Values in Text With Classifiers: Decision Rules, Bias, and Group Comparisons]] · [link](https://arxiv.org/abs/2601.14172) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_Loss_Landscape_Analysis_librar|Loss Landscape Analysis library version 1.3: embedding distribution analysis metrics]] · [link](https://arxiv.org/abs/2612.03570) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_Linear_Attention_Has_Superline|Linear Attention Has Superlinear Capacity]] · [link](https://arxiv.org/abs/2612.03155) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_Learning_the_Myopic_Policy_in_|Learning the Myopic Policy in Restless Bandits with Unknown Markovian Dynamics]] · [link](https://arxiv.org/abs/2612.03635) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_Learn_Less_Evolve_More_Data_Se|Learn Less, Evolve More: Data Selection for Self-Improving LLM Agents]] · [link](https://arxiv.org/abs/2604.26170) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_Iterative_Physics-Informed_Cor|Iterative Physics-Informed Corrections for PDE Solving]] · [link](https://arxiv.org/abs/2612.03113) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_Interpolation_and_Separability|Interpolation and Separability Thresholds of Bradley-Terry Regression on Comparison Graphs]] · [link](https://arxiv.org/abs/2612.03258) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_Inheriting_the_Rationality_of_|Inheriting the Rationality of Profit Sharing in Policy Extraction: Preservation Conditions and Implications for Geometrically Decaying Credit Assignment]] · [link](https://arxiv.org/abs/2612.03490) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_Inferring_cognitive_profiles_w|Inferring cognitive profiles with cognition-conditioned deep inverse planning]] · [link](https://arxiv.org/abs/2612.04336) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
