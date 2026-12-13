---
source_count: 7
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: '2026-08-27'
---

# Kiến trúc và Khung phát triển AI Agent (Agent Frameworks) — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Kiến trúc và Khung phát triển AI Agent (Agent Frameworks)]] · 7 nguồn · 🗓 2026-08-02

## Tổng hợp đầy đủ

- **Các framework xây dựng Agent**:
  - **[[Radar — Kiến trúc và Khung phát triển AI Agent (Agent Frameworks)|Flowise]]** (bài 3) đơn giản hóa việc xây dựng agent bằng giao diện trực quan, hỗ trợ chạy qua Docker và tích hợp nhiều thành phần bên thứ ba.
  - **Deep Agents** (bài 23) xây dựng trên nền tảng [[Radar — Kiến trúc và Khung phát triển AI Agent (Agent Frameworks)|LangGraph]], tối ưu hóa cho các tác vụ dài hạn (long-[[Radar — Dự án tái cấu trúc game Minecraft bằng ngôn ngữ Rust|horizon]]) với khả năng persistence, checkpointing và hỗ trợ can thiệp của con người (human-in-the-loop).
  - **Hermes Agent** (bài 27) của Nous Research nổi bật với khả năng tự cải tiến: tự tạo kỹ năng mới sau các tác vụ phức tạp, tìm kiếm lịch sử hội thoại cũ và hoạt động đa nền tảng (Telegram, Discord, Slack, CLI).
- **Quản lý dữ liệu và ngữ cảnh**:
  - **CocoIndex** (bài 14) giải quyết bài toán dữ liệu bị lỗi thời bằng cách theo dõi và chỉ xử lý phần thay đổi (delta) từ các nguồn như Slack, [[Radar — Dịch Thuật Tự Động, OCR & Xử Lý Tài Liệu Bằng AI|PDF]], video, mã nguồn để làm mới ngữ cảnh cho agent trong vòng 10 phút.
  - **[[Radar — Khung phát triển & Quản lý bộ nhớ cho AI Agent (Agent Frameworks & Memory)|TencentDB Agent Memory]]** (bài 9) đóng vai trò là trung tâm lưu trữ bộ nhớ cấp đội ngũ, phân tách thành Chat [[Radar — Hệ sinh thái AI Agent & Công cụ hỗ trợ|Memory]], Skill, LLM-Wiki và Code-Graph.
- **Ứng dụng thực tế và tài liệu**:
  - Nền tảng hỗ trợ khách hàng **[[Radar — AI Agent ứng dụng- Sáng tạo nội dung, Chăm sóc khách hàng & Tự động hóa|Chatwoot]]** (bài 33) ra mắt AI Agent "Captain" để tự động trả lời các câu hỏi thường gặp của khách hàng.
  - Cuốn sách *"Understanding AI Agents: Design Principles and Engineering Practices"* của Bojie Li (bài 48) được mở nguồn hoàn toàn (bao gồm PDF, EPUB và 94 bài thực hành bằng nhiều ngôn ngữ, có cả tiếng Việt) giúp người đọc nắm vững công thức: Agent = LLM + Ngữ cảnh + Công cụ.

---

## Nguồn (7)
- [[2026-08-02_radar_FlowiseAIFlowise|FlowiseAI/Flowise]] · [link](https://github.com/FlowiseAI/Flowise)
- [[2026-08-02_radar_TencentCloudTencentDB-Agent-Me|TencentCloud/TencentDB-Agent-Memory]] · [link](https://github.com/TencentCloud/TencentDB-Agent-Memory)
- [[2026-08-02_radar_cocoindex-iococoindex|cocoindex-io/cocoindex]] · [link](https://github.com/cocoindex-io/cocoindex)
- [[2026-08-02_radar_langchain-aideepagents|langchain-ai/deepagents]] · [link](https://github.com/langchain-ai/deepagents)
- [[2026-08-02_radar_NousResearchhermes-agent|NousResearch/hermes-agent]] · [link](https://github.com/NousResearch/hermes-agent)
- [[2026-08-02_radar_chatwootchatwoot|chatwoot/chatwoot]] · [link](https://github.com/chatwoot/chatwoot)
- [[2026-08-01_radar_bojieliai-agent-book|bojieli/ai-agent-book]] · [link](https://github.com/bojieli/ai-agent-book)

## Liên quan
- [[Radar — Khung phát triển (Framework) & Nền tảng triển khai AI Agent]]
- [[Radar — Nền tảng và Framework Phát triển AI Agent]]
- [[Radar — Nền tảng và Framework Phát triển AI Agent]]
- [[Radar — Hạ tầng & Điều phối AI Agent]]
- [[Radar — Khung phát triển & Quản lý bộ nhớ cho AI Agent (Agent Frameworks & Memory)]]