---
source_count: 4
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: '2026-08-17'
---

# Khung phát triển và Đào tạo AI Agent (Agent Frameworks & Training) — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Khung phát triển và Đào tạo AI Agent (Agent Frameworks & Training)]] · 4 nguồn · 🗓 2026-08-07

## Tổng hợp đầy đủ

- **[[Radar — Khung phát triển và Đào tạo AI Agent (Agent Frameworks & Training)|AutoGPT]]**: Nền tảng [[Radar — Tác nhân AI và Khả năng Giải thích Mô hình|tác nhân AI]] mã nguồn mở với hơn 185.000 sao trên GitHub. Hệ thống cung cấp bốn bề mặt tương tác: AutoPilot (chuyển hội thoại thành agent), Agents (giám sát hoạt động và chi phí), Marketplace (chợ agent mẫu) và Build (giao diện kéo thả trực quan để thiết lập các bước logic phức tạp).
- **[[Radar — Khung phát triển và Đào tạo AI Agent (Agent Frameworks & Training)|ai-agents-from-zero]]**: Tài liệu hướng dẫn thực chiến [[AI Agent]] từ cơ bản đến cấp độ doanh nghiệp. Lộ trình bao phủ các công nghệ như LangChain, LangGraph, Coze, Dify, MCP, RAG và tinh chỉnh mô hình. Dự án đã hoàn thành hai dự án thực tế lớn: "Đơn hàng hỏi đáp" (NL2SQL + LangGraph) và "Nghiên cứu sâu" (DeepAgents).
- **Weft**: [[Radar — Ngôn ngữ lập trình mới — Truss cho agent, Type-C, và Advent of Code 2026|Ngôn ngữ lập trình]] dành cho việc điều phối AI (đang được xây dựng lại trong nhánh `mvp` dự kiến phát hành tháng 8/2026). Weft tích hợp sẵn các nguyên mẫu (primitives) cho việc gọi LLM, khởi tạo cơ sở dữ liệu, chờ phản hồi từ con người và điều phối tác nhân, đi kèm một bộ thực thi bền bỉ (durable executor).
- **SkyRL**: Thư viện RL full-stack hỗ trợ huấn luyện và suy luận cho LLM. Thư viện bao gồm các thành phần: `skyrl-train` (khung huấn luyện mô-đun hóa), `skyrl-tx` (backend cho Tinker API), `skyrl-agent` (tối ưu hóa đường ống tác nhân đa lượt cho các tác vụ dài hạn) và `skyrl-gym` (môi trường giả lập [[Radar — Mô hình đa phương thức GPT-6.3 Astra từ OpenAI|toán học]], lập trình, tìm kiếm và [[Radar — Kiến trúc bộ nhớ AI Agent dựa trên truy vấn nhật ký sự kiện|SQL]]).

## Nguồn (4)
- [[2026-08-07_radar_Significant-GravitasAutoGPT|Significant-Gravitas/AutoGPT]] · [link](https://github.com/Significant-Gravitas/AutoGPT)
- [[2026-08-06_radar_didililiai-agents-from-zero|didilili/ai-agents-from-zero]] · [link](https://github.com/didilili/ai-agents-from-zero)
- [[2026-08-06_radar_WeaveMindAIweft|WeaveMindAI/weft]] · [link](https://github.com/WeaveMindAI/weft)
- [[2026-08-06_radar_NovaSky-AISkyRL|NovaSky-AI/SkyRL]] · [link](https://github.com/NovaSky-AI/SkyRL)

## Liên quan
- [[Radar — Mô hình nền tảng và Khung huấn luyện AI]]
- [[Radar — Khung phát triển, Bộ nhớ và Kỹ năng cho AI Agent (Agent Frameworks, Memory &]]