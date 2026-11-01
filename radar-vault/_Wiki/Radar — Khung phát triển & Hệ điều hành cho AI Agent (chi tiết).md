---
source_count: 5
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-08-31
---

# Khung phát triển & Hệ điều hành cho AI Agent — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Khung phát triển & Hệ điều hành cho AI Agent]] · 5 nguồn · 🗓 2026-08-31

## Tổng hợp đầy đủ

- **Hệ điều hành Agentic**: [[Radar — Khung phát triển & Hệ điều hành cho AI Agent|ANOLISA]] (Agentic Nexus Operating Layer & Interface System Architecture) của Alibaba hoạt động như một lớp OS cho các tác vụ của Agent. Nó giải quyết các rào cản về chi phí token bằng công nghệ nén phản hồi không dùng token (Tokenless response compression), đồng thời cung cấp môi trường sandbox bảo mật (Blaze) và khả năng khôi phục trạng thái (ws-ckpt).
- **Định tuyến và Tối ưu chi phí**: Weave Router hoạt động như một proxy trung gian cho Anthropic, OpenAI và Gemini. Sử dụng bộ nhúng siêu nhỏ trên thiết bị (on-box embedder) dựa trên Avengers-Pro, nó tự động chọn mô hình phù hợp nhất cho từng hành động cụ thể (route per action) thay vì định tuyến theo lượt hội thoại, giúp cắt giảm chi phí đáng kể.
- **Tương tác giọng nói thời gian thực**: LiveKit Agents là khung phát triển cho phép tạo ra các agent có thể nghe, nhìn và hiểu. Khung này hỗ trợ tích hợp linh hoạt các công nghệ STT, [[Radar — Công nghệ Âm thanh & Video AI|TTS]], LLM, tích hợp điện thoại, phát hiện lượt nói bằng mô hình transformer để giảm thiểu việc ngắt lời, và hỗ trợ MCP chỉ với một dòng mã.
- **Quản lý và Cộng tác**: Agenta là một workspace mã nguồn mở cho phép người dùng tự xây dựng agent thông qua trò chuyện, kết nối ứng dụng và chạy ngầm theo lịch trình. Tutti giải quyết điểm nghẽn khi người dùng phải làm "người đưa tin" giữa các agent khác nhau (ví dụ: chuyển code từ Claude sang Codex để làm frontend). Tutti tạo ra một không gian làm việc chung, đồng bộ ngữ cảnh thời gian thực để các agent và con người cùng phối hợp mượt mà.

## Nguồn (5)
- [[2026-08-31_radar_alibabaanolisa|alibaba/anolisa]] · [link](https://github.com/alibaba/anolisa)
- [[2026-08-31_radar_workweaverouter|workweave/router]] · [link](https://github.com/workweave/router)
- [[2026-08-29_radar_livekitagents|livekit/agents]] · [link](https://github.com/livekit/agents)
- [[2026-08-29_radar_Agenta-AIagenta|Agenta-AI/agenta]] · [link](https://github.com/Agenta-AI/agenta)
- [[2026-08-28_radar_tutti-ostutti|tutti-os/tutti]] · [link](https://github.com/tutti-os/tutti)