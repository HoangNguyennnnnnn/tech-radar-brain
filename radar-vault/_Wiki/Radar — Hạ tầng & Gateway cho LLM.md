---
aliases:
- Uzu
- Shepherd Model Gateway
- Otari
- LibreChat
- MaxKB
- BitNet
- uzu
- SMG
- ZLUDA
- OpenClaude
source_count: 8
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-summary
type: note
updated: 2026-12-03
---

# Hạ tầng & Gateway cho LLM

> 📄 Thông tin · 8 nguồn · 🗓 🔄 Cập nhật 2026-12-03

## Điểm chính

- Các giải pháp Gateway (SMG, Otari) giúp quản lý tập trung nhiều nhà cung cấp LLM, kiểm soát ngân sách và bảo mật API key.
- Công nghệ inference engine (Uzu, BitNet) tập trung vào hiệu suất cao, độ trễ thấp và tối ưu hóa cho phần cứng cục bộ (Apple Silicon, CPU).
- Các nền tảng như LibreChat và MaxKB cung cấp giải pháp RAG và quản lý agent doanh nghiệp mã nguồn mở.
- Xu hướng tự triển khai Gateway để quản lý, điều hướng và kiểm soát chi phí gọi API từ nhiều nhà cung cấp LLM khác nhau.
- Tối ưu hóa hiệu năng suy luận (Inference) trên phần cứng máy tính cá nhân hoặc máy chủ nội bộ bằng Rust và thuật toán lượng hóa 1-bit.
- ZLUDA tiếp tục duy trì khả năng chạy các tác vụ CUDA của [[NVIDIA]] trên phần cứng GPU AMD.
- Các công cụ dòng lệnh (CLI) giúp chuẩn hóa thao tác lập trình AI qua nhiều backend mô hình khác nhau.
- Xuất hiện các Gateway tập trung hỗ trợ định tuyến, kiểm soát ngân sách và tương thích API OpenAI/Anthropic.
- Tối ưu hóa hạ tầng suy luận ([[Radar — Chip AI Jalapeño của OpenAI|inference]]) bằng Rust và gRPC để tận dụng tối đa GPU/CPU.
- Microsoft cập nhật BitNet với các mô hình [[Radar — Nghiên cứu RAG và truy xuất — mâu thuẫn tri thức, embedding, reranker|Embedding]] 1-bit và engine [[Radar — AI giọng nói — nhận dạng đa ngôn ngữ, đánh giá thực thể, agent giọng nói|ASR]] chạy cực nhanh trên CPU.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Hạ tầng & Gateway cho LLM (chi tiết)|Hạ tầng & Gateway cho LLM — chi tiết]]

## Nguồn (8)
- [[2026-10-23_radar_trymiraiuzu|trymirai/uzu]] · [link](https://github.com/trymirai/uzu)
- [[2026-10-21_radar_smg-projectsmg|smg-project/smg]] · [link](https://github.com/smg-project/smg)
- [[2026-10-20_radar_mozilla-aiotari|mozilla-ai/otari]] · [link](https://github.com/mozilla-ai/otari)
- [[2026-10-20_radar_LibreChat-AILibreChat|LibreChat-AI/LibreChat]] · [link](https://github.com/LibreChat-AI/LibreChat)
- [[2026-10-15_radar_1Panel-devMaxKB|1Panel-dev/MaxKB]] · [link](https://github.com/1Panel-dev/MaxKB)
- [[2026-10-14_radar_microsoftBitNet|microsoft/BitNet]] · [link](https://github.com/microsoft/BitNet)
- [[2026-10-16_radar_vosenZLUDA|vosen/ZLUDA]] · [link](https://github.com/vosen/ZLUDA)
- [[2026-10-15_radar_Twigpineopenclaude|Twigpine/openclaude]] · [link](https://github.com/Twigpine/openclaude)

## Liên quan
- [[Radar — Hạ tầng Gateway, Analytics & RAG Doanh nghiệp (chi tiết)]]
- [[Radar — Cổng kết nối, Tối ưu hóa Token và Quản lý Hạ tầng Tính toán LLM (LLM Gateways (chi tiết)]]
- [[Radar — Tối ưu hóa & Nén dữ liệu cho LLM]]