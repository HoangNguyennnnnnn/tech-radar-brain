---
source_count: 15
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-12-21
---

# Khung phát triển (Framework) & Nền tảng Quản lý AI Agent — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Khung phát triển (Framework) & Nền tảng Quản lý AI Agent]] · 15 nguồn · 🗓 2026-12-21

## Tổng hợp đầy đủ

# KẾT QUẢ (Bản tổng hợp tin công nghệ)

Sự phát triển của các tác nhân AI (AI Agents) đang chuyển dịch từ các thử nghiệm đơn lẻ sang các hệ thống có cấu trúc chặt chẽ, dễ quản lý, có thể giám sát và sở hữu bộ nhớ dài hạn. Lĩnh vực này đang chứng kiến sự bùng nổ về cả vốn đầu tư lẫn hạ tầng công nghệ, điển hình là việc sàn giao dịch hàng hóa Enmacc (Đức) huy động 75 triệu EUR (dẫn đầu bởi Sixth Street) để mở rộng các [[AI Agent]] thực hiện giao dịch năng lượng.

**Hệ sinh thái phát triển Agent:**
- **Pydantic AI**: Dẫn đầu xu hướng trong hệ sinh thái Python bằng cách cung cấp SDK hướng kiểu hoàn chỉnh từ đầu đến cuối và khả năng định kiểu tĩnh toàn diện. Hệ sinh thái bao gồm: `Pydantic Graph` (kiểm soát luồng dữ liệu), `Pydantic Evals` (kiểm thử hành vi), `Pydantic Logfire` (nền tảng quan sát tích hợp OpenTelemetry để giám sát hiệu năng), `Pydantic AI Gateway` (hỗ trợ kiểm soát ngân sách, quản lý chi phí LLM và giám sát thời gian thực) và tích hợp với **Monty** để chạy mã an toàn trong môi trường sandbox. SDK này cũng tích hợp khả năng tạo giọng nói thời gian thực và hình ảnh.
- **VoltAgent**: Nền tảng kỹ nghệ agent đầu-cuối phía TypeScript, bao gồm khung mã nguồn mở (`@voltagent/core`, công cụ workflow, quản lý supervisor/sub-agent, tích hợp MCP) hỗ trợ RAG, Guardrails và quy trình làm việc đa bước khai báo. Đi kèm là `VoltOps Console` (hỗ trợ cả Cloud và Self-hosted) để quan sát, tự động hóa, triển khai, đánh giá các nhóm agent trong thực tế và quản lý prompt.
- **Agno**: Cung cấp SDK và runtime `AgentOS` giúp các tổ chức tự vận hành nền tảng agent trên hạ tầng riêng (Docker, AWS, GCP, Kubernetes). Hệ thống cho phép nhà phát triển sở hữu toàn bộ stack, quản lý trực quan qua `AgentOS UI`, đồng thời hỗ trợ kiểm soát dữ liệu, bộ nhớ và bảo mật RBAC dựa trên JWT.
- **Cập nhật công cụ (theo MarkTechPost 2026)**:
    - **LangGraph (v1.3.5)**: Đạt 46.500 stars trên GitHub.
    - **OpenAI Agents SDK (v0.28.0)**: Bổ sung tính năng sandbox agent.
    - **Mastra (v1.91.0)**: Đạt 300.000 lượt tải npm hàng tuần cho hệ sinh thái TypeScript.

**Giải pháp bộ nhớ dài hạn và tri thức:**
Vấn đề mất ngữ cảnh giữa các phiên làm việc của agent được giải quyết bằng nhiều cách tiếp cận:
- **Cognee**: Nền tảng bộ nhớ mã nguồn mở miễn phí, chuyển đổi tài liệu, mã nguồn và hội thoại thành đồ thị tri thức cục bộ (knowledge graph) bằng các mô hình nhỏ chạy trên CPU mà không cần khóa API.
- **OptMem**: Cung cấp bộ nhớ vĩnh viễn cho agent thông qua một prompt tối giản chỉ 426 token và một kịch bản Python siêu nhẹ (`~/.optmem/memo`). Hoạt động theo cơ chế ghi nhận và truy vấn cục bộ, không chạy ngầm, lưu trữ và truy hồi ký ức dạng cây phân cấp.
- **[[Radar — Tối ưu hóa hiệu năng và Bộ nhớ cho AI Coding Agent|Obsidian Mind]]**: Tận dụng cấu trúc thư mục của Obsidian vault để tạo "bộ não" ghi chép, liên kết và theo dõi tiến độ cho các agent như Claude Code hay [[Radar — Nền tảng và Công cụ Phát triển AI Agent|Gemini]].
- **[[Radar — Khung phát triển (Framework) & Nền tảng Quản lý AI Agent|Knolo]] (v6.2.0)**: Dự án mã nguồn mở giới thiệu cơ chế KAR giúp các AI agent chia sẻ tri thức cục bộ dưới dạng "Knowledge Image" có mã xác minh định danh (digest) mà không phụ thuộc vào [[Radar — Hệ thống bộ nhớ & Cơ sở dữ liệu vector cho AI Agent|Vector DB]].

**Kiểm định và đánh giá:**
Để đảm bảo các agent hoạt động đúng kỳ vọng của tổ chức:
- **iFixAi**: Cung cấp giải pháp kiểm định độc lập trong vòng 120 giây. Khác với các công cụ đánh giá kỹ thuật thông thường (đo lường độ trễ, token), iFixAi tập trung đánh giá xem agent có hoàn thành công việc theo KPI doanh nghiệp và cấu trúc tổ chức hay không thông qua 32 chỉ số kiểm tra thuộc 5 trụ cột cốt lõi.

**Ứng dụng thực thi và quy trình làm việc:**
- **[[Radar — Khung phát triển (Framework) & Nền tảng Quản lý AI Agent|Agency Agents]]**: Giải quyết bài toán phân mảnh định dạng agent bằng cách cung cấp một trình cài đặt native giúp đồng bộ hóa các vai trò agent trên các [[Radar — Hệ sinh thái công cụ và ứng dụng AI|công cụ lập trình]] phổ biến như Claude Code, Cursor, hay Copilot.
- **[[Radar — Khung phát triển (Framework) & Nền tảng Quản lý AI Agent|pstack-claude]]**: Mang đến các quy trình làm việc (workflow) nghiêm ngặt được tối ưu hóa từ Cursor sang các nền tảng agent khác, hỗ trợ cả kiểm chứng mô hình [[Radar — Công cụ lập trình mới — ty 1.0, TLA+ trên GPU, ZAR, font và GUI Rust|TLA+]] và chứng minh Lean thông qua plugin bổ sung.
- **Moli**: Trình duyệt mã nguồn mở (viết bằng Rust) cung cấp môi trường headless nhẹ, hỗ trợ CDP và WebDriver giúp AI agent cào dữ liệu và duyệt web tối ưu tài nguyên.

## Nguồn (15)
- [[2026-12-21_radar_Enmacc_raises_75_million_led_b|Enmacc raises €75 million led by Sixth Street for commodity trading AI agents]] · [link](https://digestai.news/story/enmacc-raises-75-million-led-by-sixth-street-for-commodity-trading-ai?utm_source=rss) · 📅 Sun, 20 Dec 2026 06:40:00 GMT
- [[2026-12-21_radar_HiveForensics-AIknolo-core|HiveForensics-AI/knolo-core]] · [link](https://github.com/HiveForensics-AI/knolo-core)
- [[2026-12-21_radar_MarkTechPost_ranks_top_AI_agen|MarkTechPost ranks top AI agent frameworks for 2026]] · [link](https://digestai.news/story/marktechpost-ranks-top-ai-agent-frameworks-for-2026?utm_source=rss) · 📅 Sun, 20 Dec 2026 15:20:41 GMT
- [[2026-12-20_radar_lexmountmoli|lexmount/moli]] · [link](https://github.com/lexmount/moli)
- [[2026-10-08_radar_msitarzewskiagency-agents-app|msitarzewski/agency-agents-app]] · [link](https://github.com/msitarzewski/agency-agents-app)
- [[2026-10-06_radar_michael-denyerpstack-claude|michael-denyer/pstack-claude]] · [link](https://github.com/michael-denyer/pstack-claude)
- [[2026-10-05_radar_agno-agiagno|agno-agi/agno]] · [link](https://github.com/agno-agi/agno)
- [[2026-10-02_radar_pydanticpydantic-ai|pydantic/pydantic-ai]] · [link](https://github.com/pydantic/pydantic-ai)
- [[2026-10-01_radar_VoltAgentvoltagent|VoltAgent/voltagent]] · [link](https://github.com/VoltAgent/voltagent)
- [[2026-10-07_radar_VictorTaelinOptMem|VictorTaelin/OptMem]] · [link](https://github.com/VictorTaelin/OptMem)
- [[2026-10-02_radar_ifixai-aiiFixAi|ifixai-ai/iFixAi]] · [link](https://github.com/ifixai-ai/iFixAi)
- [[2026-09-30_radar_topoteretescognee|topoteretes/cognee]] · [link](https://github.com/topoteretes/cognee)
- [[2026-10-05_radar_minghinmatthewlampi-gui|minghinmatthewlam/pi-gui]] · [link](https://github.com/minghinmatthewlam/pi-gui)
- [[2026-10-05_radar_breferrariobsidian-mind|breferrari/obsidian-mind]] · [link](https://github.com/breferrari/obsidian-mind)
- [[2026-10-02_radar_colbymchenrycodegraph|colbymchenry/codegraph]] · [link](https://github.com/colbymchenry/codegraph)