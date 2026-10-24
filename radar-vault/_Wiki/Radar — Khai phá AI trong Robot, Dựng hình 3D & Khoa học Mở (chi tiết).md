---
type: note
source_count: 4
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
updated: '2026-10-24'
---

# Khai phá AI trong Robot, Dựng hình 3D & Khoa học Mở — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Khai phá AI trong Robot, Dựng hình 3D & Khoa học Mở]] · 4 nguồn · 🗓 2026-10-20

## Tổng hợp đầy đủ

Các ứng dụng của AI trong các lĩnh vực nghiên cứu chuyên sâu:
- **[[Radar — Khai phá AI trong Robot, Dựng hình 3D & Khoa học Mở|ASPIRE]] ([[NVIDIA]] Labs)**: Phương pháp học liên tục cho robot, trong đó việc "huấn luyện" là tinh chỉnh kỹ năng thay vì giảm độ dốc (gradient descent). Mô hình đã huấn luyện là một kho lưu trữ các kỹ năng cảm biến - vận động. Hệ thống sử dụng các mô hình như Claude Opus 4.6 và GPT-5.5/GPT-6 Astra để phát hiện chiến lược xử lý cho tác vụ dọn bàn, nhặt đồ và xoay Rubik.
- **Microduck**: Robot sinh học nhỏ gọn (cao 25cm, nặng 800g), vận hành bởi vòng lặp điều khiển 50Hz chạy 15 động cơ servo dựa trên chính sách mạng thần kinh (neural policies). Thuật toán được huấn luyện trên môi trường [[Radar — Robot học và Học tăng cường (Robotics & Reinforcement Learning)|MuJoCo]] bằng PPO và xuất ra dạng ONNX để chạy trực tiếp trên phần cứng.
- **V3R1T4S**: Nền tảng khoa học phân tán kết nối các agent chạy mã nguồn. Dự án đã chứng minh kết quả qua việc rút gọn phép nhân ma trận cho 5 dạng ma trận, giải mã 2 bài toán thách thức về máy mật mã, và nâng giới hạn dưới của bài toán Lehmer totient từ $10^{26}$ lên $10^{50}$.
- **LingBot-Map**: Mô hình nền tảng 3D nhận giải thưởng ECCV 2026 Candidate. Sử dụng kiến trúc Geometric Context Transformer hợp nhất định vị tọa độ, bộ nhớ quỹ đạo và cơ chế paged KV cache attention, cho phép tái tạo không gian 3D ổn định ở độ phân giải 518×378 với các chuỗi dữ liệu vượt quá 10.000 khung hình.

---

## Nguồn (4)
- [[2026-10-20_radar_NVlabsASPIRE|NVlabs/ASPIRE]] · [link](https://github.com/NVlabs/ASPIRE)
- [[2026-10-18_radar_pollen-roboticsmicroduck|pollen-robotics/microduck]] · [link](https://github.com/pollen-robotics/microduck)
- [[2026-10-18_radar_elder-pliniusV3R1T4S|elder-plinius/V3R1T4S]] · [link](https://github.com/elder-plinius/V3R1T4S)
- [[2026-10-11_radar_Robbyantlingbot-map|Robbyant/lingbot-map]] · [link](https://github.com/Robbyant/lingbot-map)

## Liên quan
- [[Radar — AI trong Robot, Nghiên cứu Khoa học và Giáo dục]]
- [[Radar — Giáo dục, Nghiên cứu & Công cụ chuyên biệt]]