---
type: note
source_count: 3
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
updated: '2026-10-20'
---

# Robot học và Học tăng cường (Robotics & Reinforcement Learning) — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Robot học và Học tăng cường (Robotics & Reinforcement Learning)]] · 3 nguồn · 🗓 2026-09-01

## Tổng hợp đầy đủ

- **[[Radar — Robot học và Học tăng cường (Robotics & Reinforcement Learning)|Microduck]] RL**: Dự án cung cấp môi trường huấn luyện học tăng cường (RL) cho robot hai chân [[Radar — Robot học và Học tăng cường (Robotics & Reinforcement Learning)|Microduck]] (cao ~25cm, nặng ~800g). Các chính sách (policies) được huấn luyện ở tần số 50 Hz trên môi trường mô phỏng mjlab (MuJoCo Warp), sau đó xuất ra định dạng ONNX để triển khai trực tiếp trên robot thật. Kho lưu trữ chứa toàn bộ công thức Sim2Real bao gồm vật lý cơ cấu kích hoạt BAM, ngẫu nhiên hóa miền (domain randomization) và mô phỏng độ rơ bánh răng (backlash).
- **Open Duck Mini v2**: Dự án chế tạo robot mô phỏng dòng BDX Droid của Disney với chiều cao 42cm khi duỗi thẳng chân. Nhóm phát triển đã công bố các đoạn mã chạy mô phỏng đi bộ trên MuJoCo (`v2_rl_walk_mujoco.py`) sử dụng các mô hình chính sách ONNX đã được huấn luyện thành công, hướng tới mục tiêu tối ưu hóa chi phí phần cứng dưới $400.
- **World of ClaudeCraft**: Một tựa game MMO thời kỳ cổ điển (classic-era) hoàn chỉnh chạy trên trình duyệt. Điểm đặc biệt là trò chơi chia sẻ chung một lõi game (game core) cho cả máy chủ multiplayer chạy Postgres, phiên bản chơi đơn ngoại tuyến trên trình duyệt, và một môi trường RL không đầu (headless RL environment) tương thích với giao diện Gym của Python để huấn luyện các tác nhân AI tự chơi game.

---

## Nguồn (3)
- [[2026-09-01_radar_pollen-roboticsmicroduck_rl|pollen-robotics/microduck_rl]] · [link](https://github.com/pollen-robotics/microduck_rl)
- [[2026-08-31_radar_levy-streetworld-of-claudecraf|levy-street/world-of-claudecraft]] · [link](https://github.com/levy-street/world-of-claudecraft)
- [[2026-08-31_radar_apirroneOpen_Duck_Mini|apirrone/Open_Duck_Mini]] · [link](https://github.com/apirrone/Open_Duck_Mini)

## Liên quan
- [[Radar — Khai phá AI trong Robot, Dựng hình 3D & Khoa học Mở]]
- [[Radar — Học máy tăng cường (RL) và mô phỏng robot học]]