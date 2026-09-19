---
source_count: 7
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-07-19
---

# AI trong Công nghiệp, Giao thông và Đô thị — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — AI trong Công nghiệp, Giao thông và Đô thị]] · 7 nguồn · 🗓 2026-07-19

## Tổng hợp đầy đủ

- **Giải thích tối ưu hóa công nghiệp**: Áp dụng Định lý Hàm ẩn (IFT) để tính toán độ nhạy tham số chính xác từ các điều kiện tối ưu, giúp tăng tốc độ tính toán [[Radar — AI trong Công nghiệp, Giao thông và Đô thị|GradientSHAP]] hơn 40 lần so với KernelSHAP. Kết hợp với LLM để tạo ra các giải thích bằng ngôn ngữ tự nhiên cho người vận hành máy nghiền áp lực cao (HPGR) có 22 đặc trưng.
- **Giám sát tài xế với InCarEmo**: Bộ dữ liệu tích hợp video RGB và hồng ngoại, âm thanh trong cabin và văn bản hội thoại từ các kịch bản mô phỏng hành vi lái xe thực tế. Bộ dữ liệu hỗ trợ ba tác vụ: nhận diện cảm xúc đa phương thức, phát hiện mệt mỏi và giám sát sự xao nhãng, kèm theo một [[Radar — Đánh giá hiệu năng và Bảo mật cho AI Agent doanh nghiệp|benchmark]] tiếng Anh phụ trợ.
- **Phân tích nhân quả [[Radar — Nghiên cứu AI- Ứng dụng Khoa học, Năng lượng & Giao thông|giao thông]] ([[Radar — AI trong Công nghiệp, Giao thông và Đô thị|teLLMe]])**: Hệ thống phân tích nhân quả khám phá cho dữ liệu lái xe đô thị từ video dashcam. teLLMe kết hợp thuật toán PC, kiểm tra độ ổn định bootstrap và thư viện DoWhy, sử dụng LLM để chuyển câu hỏi tự nhiên thành truy vấn nhân quả và trả về "Causal Card" giải thích chi tiết.
- **An toàn cho robot (BadWAM & DiMaS)**:
  - *BadWAM*: Tấn công lệch hướng Thế giới - Hành động (World-Action Drift Attacks) sử dụng các nhiễu loạn hình ảnh nhỏ để phá vỡ sự liên kết giữa những gì mô hình tưởng tượng và hành động thực thi. Tấn công có thể trực tiếp dẫn đến hành động thất bại hoặc âm thầm thay đổi hành động trong khi vẫn giữ hình ảnh tưởng tượng gần như bình thường.
  - *DiMaS*: Chiến lược bẻ lái phân phối (Distribution-Matching Steering) dành cho các mô hình VLA dựa trên flow-matching. DiMaS dịch chuyển giữa các phân phối biểu diễn thay vì dịch chuyển theo hướng tuyến tính cố định, giúp kiểm soát hành vi robot tinh tế hơn.
- **Tối ưu hóa truy xuất tại Pinterest**: Pinterest triển khai mô hình đa tác vụ sâu dự đoán kết quả và mức độ cải thiện (uplift) của nhiều sự kiện để quyết định kích hoạt bộ tạo ứng viên mua sắm ở giai đoạn truy xuất sớm. Hệ thống giúp giảm 85% lượt kích hoạt mua sắm, tiết kiệm tài nguyên hạ tầng lớn trong khi giữ nguyên số phiên mua sắm chính và tăng tổng số phiên (+0.26%) cũng như lượt lưu Pin (+1.10%).
- **Lỗi của World Models trong Atari Pong**: Đánh giá 5 mô hình thế giới trực quan (DreamerV3, DIAMOND, TWISTER, Simulus, STORM) qua chẩn đoán rollout vòng lặp kín cho thấy nhiều lỗi nghiêm trọng (mất bóng, chuyển động sai, tương tác vợt-bóng không hợp lệ). Khi huấn luyện chính sách mới hoàn toàn trong các mô hình thế giới đóng băng này, hiệu suất giảm mạnh so với môi trường thực tế (ví dụ DreamerV3 giảm từ -5.5 xuống -20.9).

---

## Nguồn (7)
- [[2026-07-18_radar_Explaining_Process_Control_Opt|Explaining Process Control Optimisation Recommendations via GradientSHAP and Implicit Differentiation]] · [link](https://arxiv.org/abs/2607.14970) · 📅 Sat, 18 Jul 2026 00:00:00 -0400
- [[2026-07-18_radar_InCarEmo_A_Multimodal_Dataset_|InCarEmo: A Multimodal Dataset for In-Cabin Emotion Recognition and Driver State Monitoring]] · [link](https://arxiv.org/abs/2607.14683) · 📅 Sat, 18 Jul 2026 00:00:00 -0400
- [[2026-07-18_radar_teLLMe_Why_Aint_Nothing_but_a_|teLLMe Why (Ain't Nothing but a Jam): Exploratory Causal Analysis of Urban Driving Data]] · [link](https://arxiv.org/abs/2607.15254) · 📅 Sat, 18 Jul 2026 00:00:00 -0400
- [[2026-07-18_radar_DiMaS_Distribution_Matching_fo|DiMaS: Distribution Matching for Steering Vision-Language-Action Models]] · [link](https://arxiv.org/abs/2607.14280) · 📅 Sat, 18 Jul 2026 00:00:00 -0400
- [[2026-07-18_radar_BadWAM_When_World-Action_Model|BadWAM: When World-Action Models Dream Right but Act Wrong]] · [link](https://arxiv.org/abs/2607.15207) · 📅 Sat, 18 Jul 2026 00:00:00 -0400
- [[2026-07-18_radar_Deep-learning_Causal_Retrieval|Deep-learning Causal Retrieval Optimization for Efficient e-commerce Distribution in Pinterest]] · [link](https://arxiv.org/abs/2607.14161) · 📅 Sat, 18 Jul 2026 00:00:00 -0400
- [[2026-07-18_radar_Concept-Guided_Spatial_Regular|Concept-Guided Spatial Regularization for World Models in Atari Pong]] · [link](https://arxiv.org/abs/2607.15142) · 📅 Sat, 18 Jul 2026 00:00:00 -0400