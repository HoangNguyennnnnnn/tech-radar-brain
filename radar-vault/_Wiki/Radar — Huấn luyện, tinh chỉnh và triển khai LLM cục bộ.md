---
aliases:
- Unsloth
- MiniMind
- Fizgig
- Heretic
- Club-3090
- Dify
source_count: 6
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-summary
type: note
updated: '2026-09-04'
---

# Huấn luyện, tinh chỉnh và triển khai LLM cục bộ

> 📄 Thông tin · 6 nguồn · 🗓 🆕 Mới 2026-09-03

## Điểm chính

- Dự án MiniMind chứng minh khả năng huấn luyện một LLM 64M tham số hoàn toàn từ đầu chỉ trong 2 giờ với chi phí 3 USD trên một GPU RTX 3090 duy nhất.
- Unsloth ra mắt ứng dụng desktop hỗ trợ chạy, huấn luyện cục bộ các mô hình lớn (Qwen, Kimi K3, Gemma 4) và tích hợp gọi công cụ cho các agent.
- Fizgig 5.0 cho phép tinh chỉnh toàn phần (full fine-tuning) các mô hình cơ sở như MiniMax H3 và Krea 2 trên GPU tiêu dùng từ 16GB VRAM.
- Heretic tự động loại bỏ bộ lọc an toàn (censorship) của LLM bằng kỹ thuật triệt tiêu định hướng (abliteration) kết hợp tối ưu hóa tham số qua Optuna.
- Cộng đồng Club-3090 chia sẻ các cấu hình Docker Compose tối ưu để chạy các mô hình lớn ([[Radar — Sparse autoencoder và điều khiển mô hình qua đặc trưng nội bộ|Qwen3]].6, [[Radar — Huấn luyện và Chạy mô hình AI cục bộ (Local LLM Training & Inference)|Gemma 4]]) trên card [[Radar — Các nghiên cứu và đột phá kỹ thuật mới (AI, Đồ họa, Hệ thống)|đồ họa]] RTX 3090/4090/5090 tại nhà.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Huấn luyện, tinh chỉnh và triển khai LLM cục bộ (chi tiết)|Huấn luyện, tinh chỉnh và triển khai LLM cục bộ — chi tiết]]

## Nguồn (6)
- [[2026-09-03_radar_langgeniusdify|langgenius/dify]] · [link](https://github.com/langgenius/dify)
- [[2026-09-03_radar_noonghunnaclub-3090|noonghunna/club-3090]] · [link](https://github.com/noonghunna/club-3090)
- [[2026-09-03_radar_jingyaogongminimind|jingyaogong/minimind]] · [link](https://github.com/jingyaogong/minimind)
- [[2026-09-01_radar_unslothaiunsloth|unslothai/unsloth]] · [link](https://github.com/unslothai/unsloth)
- [[2026-09-01_radar_shootthesoundFizgig|shootthesound/Fizgig]] · [link](https://github.com/shootthesound/Fizgig)
- [[2026-08-31_radar_p-e-wheretic|p-e-w/heretic]] · [link](https://github.com/p-e-w/heretic)

## Liên quan
- [[Radar — Khung phát triển, Suy luận và Công nghệ RAG]]
- [[Radar — Huấn luyện, Định tuyến và Tối ưu hóa Mô hình AI (chi tiết)]]
- [[Radar — Huấn luyện và Chạy mô hình AI cục bộ (Local LLM Training & Inference)]]
- [[Radar — Huấn luyện, Định tuyến và Tối ưu hóa Mô hình AI]]