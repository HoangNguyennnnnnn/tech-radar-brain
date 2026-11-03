---
aliases:
- Unsloth
- Fizgig
- Open Interpreter
- Weave Router
- Heretic
- ANOLISA
- LoRA
- Kimi K3
source_count: 6
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-summary
type: note
updated: '2026-09-03'
---

# Huấn luyện, Định tuyến và Tối ưu hóa Mô hình AI

> 📄 Thông tin · 6 nguồn · 🗓 🆕 Mới 2026-09-01

## Điểm chính

- [[Radar — Huấn luyện, tinh chỉnh và triển khai LLM cục bộ|Unsloth]] ra mắt ứng dụng desktop cục bộ hỗ trợ chạy và huấn luyện nhiều dòng LLM/Diffusion (GGUF, MLX, Kimi K3, FLUX).
- Fizgig 5.0 cho phép tinh chỉnh toàn phần (full fine-tuning) các mô hình lớn như MiniMax H3 và Krea 2 trên GPU tiêu dùng chỉ từ 16GB.
- Open Interpreter tối ưu hóa tác vụ lập trình cho các mô hình giá rẻ, tái triển khai harness Kimi Code bằng Rust để đạt hiệu năng tối đa với Kimi K3.
- Weave Router giúp định tuyến prompt đến đúng mô hình tối ưu trong dưới 50ms, cắt giảm chi phí từ 40-70%.
- Heretic tự động hóa hoàn toàn việc gỡ bỏ kiểm duyệt ("safety alignment") của LLM thông qua phương pháp abliteration kết hợp tối ưu hóa tham số Optuna.
- Alibaba giới thiệu ANOLISA, một lớp hệ điều hành cho Agent tích hợp nén phản hồi không dùng token (Tokenless compression) giúp giảm chi phí.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Huấn luyện, Định tuyến và Tối ưu hóa Mô hình AI (chi tiết)|Huấn luyện, Định tuyến và Tối ưu hóa Mô hình AI — chi tiết]]

## Nguồn (6)
- [[2026-09-01_radar_openinterpreteropeninterpreter|openinterpreter/openinterpreter]] · [link](https://github.com/openinterpreter/openinterpreter)
- [[2026-09-01_radar_shootthesoundFizgig|shootthesound/Fizgig]] · [link](https://github.com/shootthesound/Fizgig)
- [[2026-09-01_radar_unslothaiunsloth|unslothai/unsloth]] · [link](https://github.com/unslothai/unsloth)
- [[2026-08-31_radar_workweaverouter|workweave/router]] · [link](https://github.com/workweave/router)
- [[2026-08-31_radar_p-e-wheretic|p-e-w/heretic]] · [link](https://github.com/p-e-w/heretic)
- [[2026-08-31_radar_alibabaanolisa|alibaba/anolisa]] · [link](https://github.com/alibaba/anolisa)

## Liên quan
- [[Radar — Huấn luyện, tinh chỉnh và triển khai LLM cục bộ]]
- [[Radar — Tối ưu hóa Phần cứng và Chạy Mô hình Ngôn ngữ Lớn Cục bộ]]
- [[Radar — Tối ưu hóa hạ tầng, Huấn luyện & Phục vụ Mô hình AI (chi tiết)]]
- [[Radar — Huấn luyện và Chạy mô hình AI cục bộ (Local LLM Training & Inference)]]