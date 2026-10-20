---
source_count: 5
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-08-20
---

# Mô hình nền tảng, Học tăng cường & Huấn luyện LLM — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Mô hình nền tảng, Học tăng cường & Huấn luyện LLM]] · 5 nguồn · 🗓 2026-08-20

## Tổng hợp đầy đủ

- **slime**: Framework hậu huấn luyện LLM cho RL scaling do THUDM phát triển. Kết nối Megatron (huấn luyện hiệu năng cao) với SGLang (rollout nhanh), hỗ trợ tạo dữ liệu linh hoạt và tính toán phần thưởng. Slime đã được kiểm chứng qua các đợt huấn luyện thực tế cho các mô hình từ GLM-4.5 đến GLM-5.2.
- **TimesFM**: Mô hình nền tảng chỉ giải mã (decoder-only) cho dự báo chuỗi thời gian của Google Research. Phiên bản mới nhất hỗ trợ tích hợp trong BigQuery ML, Google Sheets, Vertex Model Garden và bổ sung kỹ năng gọi Agent (TimesFM SKILL.md).
- **Grok-1**: Mô hình MoE 314B tham số của xAI, sử dụng 2 chuyên gia (experts) cho mỗi token. Mã nguồn ví dụ viết bằng JAX hỗ trợ sharding hoạt hóa và lượng hóa 8-bit, yêu cầu phần cứng GPU rất lớn để chạy thử nghiệm.
- **RD-Agent**: Công cụ tự động khai thác nhân tố (factor mining) và tối ưu hóa mô hình trong R&D đầu tư định lượng ([[Radar — Ứng dụng AI và Công cụ phân tích trong thị trường tài chính|Quant]]), tích hợp trực tiếp vào nền tảng đầu tư AI [[Radar — Ứng dụng AI trong Dự báo, Mô phỏng và Đầu tư|Qlib]] của Microsoft.
- **GenLayer Project Boilerplate**: Cung cấp mã nguồn mẫu cho việc triển khai hợp đồng thông minh thông minh (intelligent contracts) tích hợp LLM và truy cập web, đi kèm Next.js 15 frontend và các bộ kiểm thử in-memory nhanh.

---

## Nguồn (5)
- [[2026-08-19_radar_genlayerlabsgenlayer-project-b|genlayerlabs/genlayer-project-boilerplate]] · [link](https://github.com/genlayerlabs/genlayer-project-boilerplate)
- [[2026-08-18_radar_microsoftqlib|microsoft/qlib]] · [link](https://github.com/microsoft/qlib)
- [[2026-08-17_radar_xai-orggrok-1|xai-org/grok-1]] · [link](https://github.com/xai-org/grok-1)
- [[2026-08-17_radar_google-researchtimesfm|google-research/timesfm]] · [link](https://github.com/google-research/timesfm)
- [[2026-08-17_radar_THUDMslime|THUDM/slime]] · [link](https://github.com/THUDM/slime)