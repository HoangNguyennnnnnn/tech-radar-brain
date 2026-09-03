---
aliases:
- mjlab
- Microduck RL
- MuJoCo Warp
- Isaac Lab
- Sim2Real
- Pollen Robotics
source_count: 2
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
type: note
updated: '2026-09-03'
---

# Học máy tăng cường (RL) và mô phỏng robot học

> 🔬 Nghiên cứu · 2 nguồn · 🗓 🆕 Mới 2026-09-03

## Điểm chính

- mjlab kết hợp API quản lý của Isaac Lab với MuJoCo Warp để tăng tốc mô phỏng vật lý bằng GPU phục vụ nghiên cứu RL và robot.
- Microduck RL cung cấp môi trường huấn luyện học máy tăng cường cho robot bipedal [[Radar — Robot học và Học tăng cường (Robotics & Reinforcement Learning)|Microduck]] cao 25cm của Pollen Robotics.
- Quy trình Sim2Real hoàn chỉnh được mã hóa bao gồm vật lý cơ cấu chấp hành BAM, ngẫu nhiên hóa miền (domain randomization) và mô phỏng độ rơ (backlash).
- Các chính sách (policies) được huấn luyện bằng thuật toán PPO ở tần số 50 Hz, xuất ra định dạng ONNX để chạy trực tiếp trên robot thật.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Học máy tăng cường (RL) và mô phỏng robot học (chi tiết)|Học máy tăng cường (RL) và mô phỏng robot học — chi tiết]]

## Nguồn (2)
- [[2026-09-03_radar_mujocolabmjlab|mujocolab/mjlab]] · [link](https://github.com/mujocolab/mjlab)
- [[2026-09-01_radar_pollen-roboticsmicroduck_rl|pollen-robotics/microduck_rl]] · [link](https://github.com/pollen-robotics/microduck_rl)

## Liên quan
- [[Radar — Điều khiển Robot và Mô phỏng chuyển động]]
- [[Radar — Robot học và Học tăng cường (Robotics & Reinforcement Learning) (chi tiết)]]
- [[Radar — Robot học và Học tăng cường (Robotics & Reinforcement Learning)]]