---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
updated: '2026-12-20'
status: draft
source_count: 4
---

# Tương tác người - robot và tạo chính sách hành động liên tục — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Tương tác người - robot và tạo chính sách hành động liên tục]] · 4 nguồn · 🗓 2026-12-12

## Tổng hợp đầy đủ

Cải thiện giao tiếp người - máy và tính liên tục trong biểu diễn hành động vật lý:
- Gaze-Aware VLMs nghiên cứu cách truyền dữ liệu hướng mắt từ cảm biến robot vào VLM. Kết quả cho thấy việc áp dụng đánh dấu ánh mắt kết hợp ở duy nhất khung hình được dự đoán có sự chú ý đạt hiệu quả cao hơn hẳn việc vẽ đường nhìn lên toàn bộ chuỗi video hoặc chỉ dùng mô hình GPT-4o gốc.
- DSAL thay đổi góc nhìn về học bắt chước (imitation learning): thay vì coi hành động là các mẫu rời rạc, DSAL coi tiến trình hành động là một phương trình vi phân thường (ODE). Bằng cách dùng nghiệm giải tích dạng đóng làm mục tiêu giám sát không chứa sai số tích phân, DSAL cho phép các mô hình VLA và World Action Models tạo chuỗi hành động song song cực nhanh.
- Kỹ thuật điều khiển Flow-Matching ghi lại chuyển động thô của robot vào không gian nhiễu Gaussian ban đầu theo một hệ cơ sở chuẩn hóa. Người vận hành hoặc thuật toán lập kế hoạch có thể ghi đè thành phần này để điều khiển robot di chuyển theo các quỹ đạo ngoài tập huấn luyện như hình số 8 hay đường tròn.
- Cải tiến NoMaD phát hiện ra rằng mô hình khuếch tán điều hướng NoMaD thất bại khi né chướng ngại vật chủ yếu do thiếu ngữ cảnh phù hợp. Việc fine-tune lại bộ mã hóa thị giác cùng bộ biến đổi Transformer trên dữ liệu của chuyên gia hỗn hợp đã giải quyết triệt để hạn chế này.

---

## Nguồn (4)
- [[2026-12-10_radar_Gaze-Aware_VLMs_for_Object_Gro|Gaze-Aware VLMs for Object Grounding in Human-Robot Interaction]] · [link](https://arxiv.org/abs/2612.14553) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_Improving_Obstacle_Avoidance_i|Improving Obstacle Avoidance in NoMaD: Training-Free and Expert-Guided Fine-Tuning]] · [link](https://arxiv.org/abs/2612.14329) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_Dynamism_of_a_Trajectory_Encod|Dynamism of a Trajectory: Encoding Coarse Intent into the Source of Flow-Matching Policies]] · [link](https://arxiv.org/abs/2612.13884) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_Dynamics-Supervised_Continuous|Dynamics-Supervised Continuous Action Learning]] · [link](https://arxiv.org/abs/2612.14443) · 📅 Thu, 10 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Robot điều khiển và Điều hướng tự hành]]