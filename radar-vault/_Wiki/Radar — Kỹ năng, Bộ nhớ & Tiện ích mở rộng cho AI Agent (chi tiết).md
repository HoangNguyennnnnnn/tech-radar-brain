---
source_count: 10
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-08-30
---

# Kỹ năng, Bộ nhớ & Tiện ích mở rộng cho AI Agent — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Kỹ năng, Bộ nhớ & Tiện ích mở rộng cho AI Agent]] · 10 nguồn · 🗓 2026-08-30

## Tổng hợp đầy đủ

- **agentmemory**: Giải quyết điểm yếu "mất trí nhớ" của Agent sau mỗi phiên làm việc. Công cụ này mở rộng mô hình LLM Wiki của Karpathy, tích hợp điểm tin cậy, vòng đời thông tin, đồ thị tri thức và tìm kiếm lai (hybrid search). Tương thích với hầu hết các MCP client.
- **BrowserSkill (Tencent)**: Cho phép Agent sử dụng trình duyệt thực tế đã đăng nhập của người dùng thông qua CLI `bsk` và extension. Agent chỉ mượn tab được chỉ định và trả lại khi xong việc, chạy trong một cửa sổ riêng biệt để không ảnh hưởng đến công việc của người dùng. Có cơ chế dừng lại chờ con người giải quyết Captcha hoặc xác thực.
- **Chrome DevTools MCP**: Máy chủ MCP cho phép Agent điều khiển Chrome qua Puppeteer, phân tích yêu cầu mạng, chụp ảnh màn hình, kiểm tra log console và trích xuất dữ liệu hiệu năng (performance traces).
- **Graphify**: Thay vì dùng cơ sở dữ liệu vector (vector store) dễ gây nhiễu, Graphify phân tích cú pháp AST cục bộ bằng tree-sitter để dựng đồ thị tri thức của dự án. Phân biệt rõ ràng giữa các liên kết tường minh (EXTRACTED) và liên kết suy luận (INFERRED).
- **Scientific Agent Skills (K-Dense AI)**: Thư viện kỹ năng khoa học hàng đầu, hỗ trợ các lĩnh vực sinh học, hóa học, y học và phát triển thuốc. Đi kèm K-Dense BYOK - không gian nghiên cứu khoa học AI chạy cục bộ trên máy tính cá nhân.
- **Context Engineering Kit (CEK)**: Bộ kỹ năng tối ưu hóa ngữ cảnh cho Claude Code và các Agent khác, tập trung vào việc giảm thiểu lượng token tiêu thụ bằng cách ưu tiên các kỹ năng hướng lệnh (command-oriented) và sub-agents.
- **go-modern-guidelines (JetBrains)**: Bộ hướng dẫn giúp [[AI Agent]] viết mã nguồn Go hiện đại (Go 1.26 - 1.27), khắc phục tình trạng Agent tạo ra code lỗi thời do dữ liệu huấn luyện cũ hoặc thiên lệch tần suất (frequency [[Radar — Bất bình đẳng nguy cơ báo nhầm của công cụ phát hiện văn bản AI|bias]]).
- **[[Radar — Quản lý Kỹ năng (Skills) & Bộ nhớ (Context-Memory) cho AI Agent|last30days-skill]]**: Kỹ năng tìm kiếm và tổng hợp thông tin đa nguồn (Reddit, X, YouTube, Polymarket, arXiv) được chấm điểm dựa trên tương tác thực tế của người dùng và tỷ lệ đặt cược tài chính, thay vì thuật toán của các biên tập viên.

---

## Nguồn (10)
- [[2026-08-29_radar_qdrantqdrant|qdrant/qdrant]] · [link](https://github.com/qdrant/qdrant)
- [[2026-08-29_radar_cursorplugins|cursor/plugins]] · [link](https://github.com/cursor/plugins)
- [[2026-08-29_radar_mvanhornlast30days-skill|mvanhorn/last30days-skill]] · [link](https://github.com/mvanhorn/last30days-skill)
- [[2026-08-29_radar_K-Dense-AIscientific-agent-ski|K-Dense-AI/scientific-agent-skills]] · [link](https://github.com/K-Dense-AI/scientific-agent-skills)
- [[2026-08-29_radar_Graphify-Labsgraphify|Graphify-Labs/graphify]] · [link](https://github.com/Graphify-Labs/graphify)
- [[2026-08-29_radar_JetBrainsgo-modern-guidelines|JetBrains/go-modern-guidelines]] · [link](https://github.com/JetBrains/go-modern-guidelines)
- [[2026-08-29_radar_ChromeDevToolschrome-devtools-|ChromeDevTools/chrome-devtools-mcp]] · [link](https://github.com/ChromeDevTools/chrome-devtools-mcp)
- [[2026-08-28_radar_rohitg00agentmemory|rohitg00/agentmemory]] · [link](https://github.com/rohitg00/agentmemory)
- [[2026-08-28_radar_TencentBrowserSkill|Tencent/BrowserSkill]] · [link](https://github.com/Tencent/BrowserSkill)
- [[2026-08-28_radar_NeoLabHQcontext-engineering-ki|NeoLabHQ/context-engineering-kit]] · [link](https://github.com/NeoLabHQ/context-engineering-kit)