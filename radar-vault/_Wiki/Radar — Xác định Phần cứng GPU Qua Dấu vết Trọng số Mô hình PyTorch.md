---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-summary
aliases:
- Will DePue
- PyTorch Weights
- Nvidia Chips
- Chinese AI Models
- DeepSeek
updated: '2026-12-15'
status: draft
source_count: 1
---

# Xác định Phần cứng GPU Qua Dấu vết Trọng số Mô hình PyTorch

> 📄 Thông tin · 1 nguồn · 🗓 🆕 Mới 2026-12-15

## Điểm chính

- Nhà nghiên cứu Will DePue phát hiện 4 mô hình AI Trung Quốc được huấn luyện trên phần cứng GPU Nvidia bị hạn chế.
- Phương pháp dựa trên việc phân tích mẫu khởi tạo trọng số ngẫu nhiên của PyTorch phụ thuộc vào luồng (thread layout) của chip.
- Đã xác nhận chữ ký phần cứng trên mô hình của DeepSeek, Moonshot AI, MiniMax và Ant Group.
- Viện Tiến bộ (Institute for Progress) và các chuyên gia độc lập đã thẩm định tính chính xác của phương pháp pháp y này.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Xác định Phần cứng GPU Qua Dấu vết Trọng số Mô hình PyTorch (chi tiết)|Xác định Phần cứng GPU Qua Dấu vết Trọng số Mô hình PyTorch — chi tiết]]

## Nguồn (1)
- [[2026-12-15_radar_Researcher_uses_model_weights_|Researcher uses model weights to identify Nvidia chips in four Chinese AI models]] · [link](https://digestai.news/story/researcher-uses-model-weights-to-identify-nvidia-chips-in-four-chinese?utm_source=rss) · 📅 Sat, 12 Dec 2026 14:00:01 GMT

## Liên quan
- [[Radar — Nvidia — điều tra của SEC, chip lậu sang Trung Quốc và biến động lãnh đạo]]
- [[Radar — Nvidia — điều tra của SEC, chip lậu sang Trung Quốc và biến động lãnh đạo (chi tiết)]]