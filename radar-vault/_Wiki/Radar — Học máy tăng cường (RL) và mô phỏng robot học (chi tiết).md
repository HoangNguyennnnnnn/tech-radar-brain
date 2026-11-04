---
source_count: 2
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-09-04
---

# Học máy tăng cường (RL) và mô phỏng robot học — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Học máy tăng cường (RL) và mô phỏng robot học]] · 2 nguồn · 🗓 2026-09-04

## Tổng hợp đầy đủ

# KẾT QUẢ (bản đã tích hợp)

- **Hạ tầng mô phỏng tăng tốc bằng GPU**: 
    - `mjlab` (16) là một khung công việc kết hợp API quản lý của Isaac Lab với MuJoCo Warp (phiên bản MuJoCo được tăng tốc bằng GPU của NVIDIA). 
    - Dự án cung cấp các khối xây dựng có thể lắp ghép và tùy biến để thiết kế môi trường mô phỏng, cho phép truy cập trực tiếp vào cấu trúc dữ liệu MuJoCo gốc nhằm tối ưu hóa tốc độ huấn luyện RL và nghiên cứu robot với số lượng phụ thuộc tối thiểu. 
    - `mjlab` yêu cầu GPU NVIDIA để huấn luyện và hỗ trợ các bài toán như theo dõi vận tốc (Velocity Tracking) trên robot hình người Unitree G1 hoặc bắt chước chuyển động (Motion Imitation).
- **Ứng dụng thực tế trên robot bipedal**: 
    - `Microduck RL` (31) từ [[Radar — Học máy tăng cường (RL) và mô phỏng robot học|Pollen Robotics]] là môi trường huấn luyện RL chuyên biệt cho robot bipedal [[Radar — Robot học và Học tăng cường (Robotics & Reinforcement Learning)|Microduck]] (nặng ~800g, cao ~25cm). 
    - Quy trình huấn luyện sử dụng thuật toán PPO trên nền tảng `mjlab` ở tần số 50 Hz. 
    - Điểm đặc biệt của dự án là việc mã hóa thành công công thức Sim2Real (chuyển đổi từ mô phỏng sang thực tế) thông qua việc mô phỏng chính xác vật lý cơ cấu chấp hành BAM, áp dụng ngẫu nhiên hóa miền (domain randomization), mô phỏng độ rơ cơ học (backlash) và thiết kế hàm thưởng. 
    - Sau khi huấn luyện, các chính sách được xuất ra tệp ONNX để triển khai trực tiếp lên phần cứng của robot thật.

## Nguồn (2)
- [[2026-09-03_radar_mujocolabmjlab|mujocolab/mjlab]] · [link](https://github.com/mujocolab/mjlab)
- [[2026-09-01_radar_pollen-roboticsmicroduck_rl|pollen-robotics/microduck_rl]] · [link](https://github.com/pollen-robotics/microduck_rl)