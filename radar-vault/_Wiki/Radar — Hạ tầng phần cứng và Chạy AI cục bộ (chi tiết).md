---
source_count: 3
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
type: note
updated: 2026-08-17
---

# Hạ tầng phần cứng và Chạy AI cục bộ — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Hạ tầng phần cứng và Chạy AI cục bộ]] · 3 nguồn · 🗓 2026-08-17

## Tổng hợp đầy đủ

Việc chạy các mô hình AI lớn cục bộ ngày càng khả thi nhờ các giải pháp tối ưu phần cứng sáng tạo:
- **exo (Bài 28):** Cho phép kết nối các thiết bị cá nhân (như nhiều máy Mac Studio) thành một cụm AI duy nhất. exo tự động phát hiện thiết bị, phân tách mô hình thông qua cơ chế song song hóa tensor (Tensor Parallelism) và hỗ trợ RDMA qua Thunderbolt 5 giúp giảm thiểu độ trễ truyền tải. Hệ thống tương thích với các API của OpenAI, Claude và Ollama.
- **oMLX (Bài 7):** Trình phục vụ [[Radar — Đo và hiểu năng lực suy luận của LLM — câu đố, không gian, theo dõi trạng thái|suy luận LLM]] dành riêng cho [[Radar — Công Cụ Tối Ưu Hệ Điều Hành, Mạng & Tối Ưu Máy Tính|macOS]], quản lý trực tiếp từ thanh menu bar. Điểm đặc biệt của oMLX là khả năng lưu trữ KV cache phân tầng (hot tier trên RAM và cold tier trên SSD), giúp giữ lại ngữ cảnh hội thoại dài cho các tác vụ lập trình cục bộ mà không tốn tài nguyên RAM liên tục.
- **llmfit (Bài 4):** Công cụ dòng lệnh (TUI/CLI) giúp người dùng đo đạc hiệu năng phần cứng thực tế (tok/s) và tự động tìm kiếm, đề xuất các mô hình LLM có kích thước và mức định lượng ([[Radar — Tối ưu hóa Mô hình AI, Quantization và Kernel GPU|quantization]]) phù hợp nhất với dung lượng RAM, CPU, GPU hiện có.

---

## Nguồn (3)
- [[2026-08-17_radar_AlexsJonesllmfit|AlexsJones/llmfit]] · [link](https://github.com/AlexsJones/llmfit)
- [[2026-08-17_radar_jundotomlx|jundot/omlx]] · [link](https://github.com/jundot/omlx)
- [[2026-08-15_radar_exo-exploreexo|exo-explore/exo]] · [link](https://github.com/exo-explore/exo)