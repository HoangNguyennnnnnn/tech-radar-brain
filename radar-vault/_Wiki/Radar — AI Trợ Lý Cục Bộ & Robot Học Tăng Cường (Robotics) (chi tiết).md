---
source_count: 4
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-10-25
---

# AI Trợ Lý Cục Bộ & Robot Học Tăng Cường (Robotics) — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — AI Trợ Lý Cục Bộ & Robot Học Tăng Cường (Robotics)]] · 4 nguồn · 🗓 2026-10-25

## Tổng hợp đầy đủ

Lĩnh vực AI nhúng phần cứng và trợ lý [[Radar — Riêng tư trong AI — unlearning, rò rỉ của agent, suy luận trên dữ liệu mã hoá|riêng tư]] cục bộ:
- **ASPIRE từ [[NVIDIA]] (Bài 26):** Cách tiếp cận mới cho robot. Mô hình huấn luyện là một kho lưu trữ kỹ năng cảm biến - vận động (sensorimotor skills). Kết hợp với các mô hình như Claude Opus 4.6 hay GPT-6 Astra, robot đã tự giải được khối Rubik và hoàn thành 99% tác vụ trong bộ benchmark LIBERO-Pro.
- **Microduck (Bài 32):** Mẫu robot hai chân dài 25cm, nặng 800g chạy chip Rockchip RK3566. Hệ thống chạy vòng lặp điều khiển 50Hz điều khiển 15 động cơ servo từ các policy mạng nơ-ron huấn luyện qua [[Radar — Robot học và Học tăng cường (Robotics & Reinforcement Learning)|MuJoCo]]/[[Radar — Phối hợp đa robot và lập kế hoạch di chuyển|PPO]].
- **[[Radar — AI Trợ Lý Cục Bộ & Robot Học Tăng Cường (Robotics)|HEX]] (Bài 4) & Jarvis (Bài 47):** [[Radar — AI Trợ Lý Cục Bộ & Robot Học Tăng Cường (Robotics)|HEX]] hỗ trợ nhập liệu bằng giọng nói trực tiếp on-device cho macOS/Linux/Windows viết bằng Rust. Jarvis cung cấp trải nghiệm trợ lý thoại cá nhân offline qua Ollama, giữ bộ nhớ và kiến thức hoàn toàn trên máy tính người dùng.

---

## Nguồn (4)
- [[2026-10-25_radar_anomalycohex|anomalyco/hex]] · [link](https://github.com/anomalyco/hex)
- [[2026-10-20_radar_NVlabsASPIRE|NVlabs/ASPIRE]] · [link](https://github.com/NVlabs/ASPIRE)
- [[2026-10-18_radar_pollen-roboticsmicroduck|pollen-robotics/microduck]] · [link](https://github.com/pollen-robotics/microduck)
- [[2026-10-16_radar_isairjarvis|isair/jarvis]] · [link](https://github.com/isair/jarvis)