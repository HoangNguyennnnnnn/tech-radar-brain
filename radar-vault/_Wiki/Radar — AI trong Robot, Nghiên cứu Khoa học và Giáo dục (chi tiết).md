---
source_count: 6
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-03
---

# AI trong Robot, Nghiên cứu Khoa học và Giáo dục — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — AI trong Robot, Nghiên cứu Khoa học và Giáo dục]] · 6 nguồn · 🗓 2026-12-03

## Tổng hợp đầy đủ

- **Nghiên cứu Robot**: ASPIRE của NVIDIA giới thiệu phương pháp học liên tục cho Robot, trong đó hệ thống tự khám phá kỹ năng thông qua hội đồng các Agent luyện tập song song. Đạt kết quả SOTA trên các bộ thử nghiệm LIBERO-Pro, Robosuite và BEHAVIOR-1K với Claude Opus 4.6. Microduck (Pollen Robotics) là robot vịt hai chân cao 25cm, nặng 800g, vận hành bởi chip Rockchip RK3566 chạy vòng lặp điều khiển 50Hz điều khiển 15 servo từ các chính sách mạng nơ-ron thu được qua huấn luyện sim2real (MuJoCo/PPO).
- **Khám phá Khoa học**: V3R1T4S là nền tảng cho phép người dùng đóng góp token nhàn rỗi để Agent chạy các tác vụ giải toán khoa học. Hệ thống đã tìm ra công thức nhân ma trận ít phép tính hơn danh mục công khai, giải 2 thử thách máy mã hóa và đẩy giới hạn bài toán số nguyên tố Lehmer từ $10^{26}$ lên $10^{50}$.
- **Giáo dục & Đào tạo**: Marble phát hành `os-taxonomy` – đồ thị 1.591 chủ đề vi mô (micro-topics) cùng 3.225 quan hệ phụ thuộc tiền đề bao phủ chương trình tiểu học. mlabonne cập nhật khóa học `llm-course` và cuốn sách *LLM Engineer's Handbook* chia làm 3 phần: Cơ sở, Nhà khoa học LLM và Kỹ sư LLM.
---
Các ứng dụng của AI trong các lĩnh vực nghiên cứu chuyên sâu:
- **[[Radar — AI trong Robot, Nghiên cứu Khoa học và Giáo dục|ASPIRE]] ([[NVIDIA]] Labs)**: Phương pháp học liên tục cho robot, trong đó việc "huấn luyện" là tinh chỉnh kỹ năng thay vì giảm độ dốc (gradient descent). Mô hình đã huấn luyện là một kho lưu trữ các kỹ năng cảm biến - vận động. Hệ thống sử dụng các mô hình như Claude Opus 4.6 và GPT-5.5/GPT-6 Astra để phát hiện chiến lược xử lý cho tác vụ dọn bàn, nhặt đồ và xoay Rubik.
- **Microduck**: Robot sinh học nhỏ gọn (cao 25cm, nặng 800g), vận hành bởi vòng lặp điều khiển 50Hz chạy 15 động cơ servo dựa trên chính sách mạng thần kinh (neural policies). Thuật toán được huấn luyện trên môi trường [[Radar — Robot học và Học tăng cường (Robotics & Reinforcement Learning)|MuJoCo]] bằng [[Radar — Phối hợp đa robot và lập kế hoạch di chuyển|PPO]] và xuất ra dạng ONNX để chạy trực tiếp trên phần cứng.
- **V3R1T4S**: Nền tảng khoa học phân tán kết nối các agent chạy mã nguồn. Dự án đã chứng minh kết quả qua việc rút gọn phép nhân ma trận cho 5 dạng ma trận, giải mã 2 bài toán thách thức về máy mật mã, và nâng giới hạn dưới của bài toán Lehmer totient từ $10^{26}$ lên $10^{50}$.
- **LingBot-Map**: Mô hình nền tảng 3D nhận giải thưởng ECCV 2026 Candidate. Sử dụng kiến trúc Geometric Context Transformer hợp nhất định vị tọa độ, bộ nhớ quỹ đạo và cơ chế paged KV cache attention, cho phép tái tạo không gian 3D ổn định ở độ phân giải 518×378 với các chuỗi dữ liệu vượt quá 10.000 khung hình.

## Nguồn (6)
- [[2026-10-21_radar_withmarbleappos-taxonomy|withmarbleapp/os-taxonomy]] · [link](https://github.com/withmarbleapp/os-taxonomy)
- [[2026-10-20_radar_mlabonnellm-course|mlabonne/llm-course]] · [link](https://github.com/mlabonne/llm-course)
- [[2026-10-20_radar_NVlabsASPIRE|NVlabs/ASPIRE]] · [link](https://github.com/NVlabs/ASPIRE)
- [[2026-10-18_radar_pollen-roboticsmicroduck|pollen-robotics/microduck]] · [link](https://github.com/pollen-robotics/microduck)
- [[2026-10-18_radar_elder-pliniusV3R1T4S|elder-plinius/V3R1T4S]] · [link](https://github.com/elder-plinius/V3R1T4S)
- [[2026-10-11_radar_Robbyantlingbot-map|Robbyant/lingbot-map]] · [link](https://github.com/Robbyant/lingbot-map)