---
source_count: 8
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: '2026-09-17'
---

# Khung phát triển & Quản lý bộ nhớ cho AI Agent (Agent Frameworks & Memory) — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Khung phát triển & Quản lý bộ nhớ cho AI Agent (Agent Frameworks & Memory)]] · 8 nguồn · 🗓 2026-08-03

## Tổng hợp đầy đủ

- **Quản lý bộ nhớ cấp doanh nghiệp**:
  - *TencentDB-Agent-Memory*: Hệ thống quản lý bộ nhớ nhóm giúp chuyển đổi hội thoại, tài liệu và mã nguồn thành 4 tài sản bộ nhớ tái sử dụng: Chat Memory, Skill, LLM-Wiki và Code-Graph. Hỗ trợ triển khai nhanh qua Docker và tích hợp trực tiếp với Claude.
  - *CocoIndex*: Động cơ xử lý gia tăng (incremental engine) giúp đồng bộ hóa liên tục mã nguồn, ghi chú họp, email, Slack, PDF và video thành ngữ cảnh thời gian thực cho [[AI Agent]] mà không cần xử lý lại toàn bộ dữ liệu từ đầu.
- **Khung phát triển Agent ([[Radar — Tùy chỉnh và Mở rộng Khả năng AI|Agent Frameworks]])**:
  - *[[Radar — Khung phát triển & Quản lý bộ nhớ cho AI Agent (Agent Frameworks & Memory)|DeerFlow]] 2.0 ([[Radar — Đánh giá năng lực tác vụ thị giác của AI Agent trên bộ chuẩn See2Work|ByteDance]])*: Khung vận hành SuperAgent mã nguồn mở hỗ trợ điều phối sub-agent, bộ nhớ, môi trường sandbox và kỹ năng để xử lý các tác vụ phức tạp kéo dài từ vài phút đến vài giờ. Khuyên dùng với các mô hình Doubao-Seed-2.0-Code, DeepSeek v3.2 và Kimi 2.5.
  - *Deep Agents (LangChain)*: Thư viện JavaScript/TypeScript được tối ưu hóa cho các tác vụ dài hạn, đa bước. Tích hợp sẵn khả năng phân rã sub-agent, quản lý ngữ cảnh, truy cập shell trong sandbox, bộ nhớ vĩnh viễn và cơ chế duyệt thủ công (human-in-the-loop). Đi kèm công cụ dòng lệnh `dcode`.
  - *Flowise*: Công cụ xây dựng [[AI Agent]] trực quan (no-code/low-code) hỗ trợ cài đặt nhanh qua npm hoặc [[Radar — Công cụ phát triển & Hạ tầng phần mềm|Docker]].
  - *[[Radar — Hệ điều hành và Khung quản lý AI Agent|500 AI Agents Projects]]*: Bộ sưu tập tuyển chọn hơn 500 dự án và trường hợp sử dụng [[AI Agent]] thực tế trên nhiều lĩnh vực (Y tế, Tài chính, Giáo dục) sử dụng các khung phổ biến như [[Radar — Kiến trúc và Khung phát triển AI Agent (Agent Frameworks)|LangGraph]], [[Radar — Hệ sinh thái AI Agent & Công cụ điều phối|CrewAI]], AutoGen, [[Radar — Khung phát triển, Quản lý & Đánh giá AI Agent (AI Agent Frameworks & Platforms)|Agno]].
- **Nghiên cứu tự trị**:
  - *autoresearch (Karpathy)*: Dự án thử nghiệm cho phép [[AI Agent]] tự động chạy các thí nghiệm huấn luyện mô hình [[Radar — Hạ Tầng Huấn Luyện, Suy Luận & Cổng AI Gateway|nanochat]] trên một GPU duy nhất. Agent tự sửa mã nguồn, chạy thử 5 phút, đánh giá kết quả và lặp lại liên tục dựa trên tệp cấu hình `program.md`.
  - *Hermes Agent (Nous Research)*: [[AI Agent]] tự cải tiến với vòng lặp học tập tích hợp, tự tạo kỹ năng từ trải nghiệm và lưu trữ bộ nhớ phiên làm việc qua FTS5.

---

## Nguồn (8)
- [[2026-08-03_radar_ashishpatel26500-AI-Agents-Pro|ashishpatel26/500-AI-Agents-Projects]] · [link](https://github.com/ashishpatel26/500-AI-Agents-Projects)
- [[2026-08-03_radar_karpathyautoresearch|karpathy/autoresearch]] · [link](https://github.com/karpathy/autoresearch)
- [[2026-08-03_radar_bytedancedeer-flow|bytedance/deer-flow]] · [link](https://github.com/bytedance/deer-flow)
- [[2026-08-02_radar_langchain-aideepagents|langchain-ai/deepagents]] · [link](https://github.com/langchain-ai/deepagents)
- [[2026-08-02_radar_cocoindex-iococoindex|cocoindex-io/cocoindex]] · [link](https://github.com/cocoindex-io/cocoindex)
- [[2026-08-02_radar_TencentCloudTencentDB-Agent-Me|TencentCloud/TencentDB-Agent-Memory]] · [link](https://github.com/TencentCloud/TencentDB-Agent-Memory)
- [[2026-08-02_radar_NousResearchhermes-agent|NousResearch/hermes-agent]] · [link](https://github.com/NousResearch/hermes-agent)
- [[2026-08-02_radar_FlowiseAIFlowise|FlowiseAI/Flowise]] · [link](https://github.com/FlowiseAI/Flowise)

## Liên quan
- [[Radar — Công cụ và Nền tảng Tích hợp & API]]
- [[Radar — Hệ thống bộ nhớ & Cơ sở dữ liệu vector cho AI Agent]]
- [[Radar — Giải pháp bộ nhớ dài hạn & Lớp ngữ cảnh cho AI Agent]]
- [[Radar — Bộ nhớ dài hạn và Hệ thống quản lý tri thức cho AI]]
- [[Radar — Bộ nhớ, Tìm kiếm & Trích xuất tri thức cho AI]]
- [[Radar — Khung phát triển, Bộ nhớ và Kỹ năng cho AI Agent (Agent Frameworks, Memory &]]