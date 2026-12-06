---
source_count: 11
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: '2026-10-15'
---

# Khung phát triển, Môi trường chạy và Quản lý AI Agent — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Khung phát triển, Môi trường chạy và Quản lý AI Agent]] · 11 nguồn · 🗓 2026-08-12

## Tổng hợp đầy đủ

- **Môi trường phát triển đa tác nhân**:
  - `Orca` cho phép nhà phát triển chạy song song tối đa 5 agent trên các nhánh git worktree riêng biệt để so sánh kết quả và gộp (merge) phần tối ưu nhất. Orca hỗ trợ điều khiển qua điện thoại (Mobile Companion), terminal WebGL (Ghostty-class) và chế độ Design Mode gửi trực tiếp HTML/CSS/screenshot vào prompt của agent.
  - `oh-my-openagent` (OmO / [[Radar — Hệ sinh thái AI Coding Agent và Khung điều phối (Orchestration & Harnesses)|LazyCodex]]) là một [[Radar — Agent tự cải thiện — tiến hoá harness và thiết kế agent tự động|harness]] chuyên dụng cho các [[Radar — Mistral ra mắt AI Agent -Vibe- tối ưu cho mã nguồn quy mô lớn|codebase]] phức tạp, hỗ trợ Codex, OpenCode và được duy trì tự động bởi trợ lý AI Jobdori.
- **Quản lý bộ nhớ và tri thức**:
  - `GBrain` của Garry Tan thực hiện tổng hợp thông tin, duyệt đồ thị (graph traversal) và phân tích khoảng trống dữ liệu (gap analysis). Hệ thống đang vận hành thực tế với hơn 146k trang, 24k người dùng và 5k công ty, tự động hợp nhất ký ức qua đêm.
  - `Hindsight` là hệ thống bộ nhớ [[Radar — Học tập, lưu trữ web và cộng đồng trên Show HN|học tập]] dài hạn cho agent, vượt trội hơn RAG và Knowledge Graph truyền thống, đạt hiệu suất tối ưu trên [[Radar — Đánh giá hiệu năng và Bảo mật cho AI Agent doanh nghiệp|benchmark]] [[Radar — Bộ nhớ bền vững cho AI|LongMemEval]] (được kiểm chứng độc lập bởi Virginia Tech và The Washington Post).
- **Bảo mật và Tích hợp**:
  - `Corsair` giải quyết vấn đề bảo mật khi cấp quyền cho agent. Khi agent gọi các API nhạy cảm (như gửi email qua Gmail), Corsair sẽ chặn lại và tạo yêu cầu phê duyệt (approval request) hiển thị rõ nội dung cho người dùng duyệt trước khi thực thi.
- **Hạ tầng Backend và Giao diện**:
  - `Rivet Actors` quản lý trạng thái trong bộ nhớ (in-memory) và tự động đồng bộ hóa, hỗ trợ hàng đợi (queues) và truyền phát (streaming) dữ liệu thời gian thực đến client.
  - `InsForge` cung cấp đầy đủ các nguyên mẫu backend (database migrations, edge functions, storage buckets) để agent tự vận hành như một kỹ sư backend thực thụ thông qua MCP Server hoặc CLI.
  - `Kun` kết nối GUI và TUI qua một runtime `kun serve` duy nhất, hỗ trợ lập trình, viết lách, thiết kế và nghiên cứu tài liệu cục bộ mà không bị ràng buộc vào một mô hình AI cố định nào.
  - `octo-web` là client (Web & Electron) cho không gian làm việc OCTO, tối ưu hóa trải nghiệm tương tác giữa người và AI Agent (Lobsters) với các thành phần UI như tool-call preview, typing indicator, và phân biệt danh tính agent/human.

## Nguồn (11)
- [[2026-08-11_radar_stablyaiorca|stablyai/orca]] · [link](https://github.com/stablyai/orca)
- [[2026-08-11_radar_garrytangbrain|garrytan/gbrain]] · [link](https://github.com/garrytan/gbrain)
- [[2026-08-11_radar_eigent-aieigent|eigent-ai/eigent]] · [link](https://github.com/eigent-ai/eigent)
- [[2026-08-11_radar_corsairdevcorsair|corsairdev/corsair]] · [link](https://github.com/corsairdev/corsair)
- [[2026-08-11_radar_code-yeongyuoh-my-openagent|code-yeongyu/oh-my-openagent]] · [link](https://github.com/code-yeongyu/oh-my-openagent)
- [[2026-08-09_radar_vectorize-iohindsight|vectorize-io/hindsight]] · [link](https://github.com/vectorize-io/hindsight)
- [[2026-08-09_radar_rivet-devrivet|rivet-dev/rivet]] · [link](https://github.com/rivet-dev/rivet)
- [[2026-08-09_radar_msitarzewskiagency-agents|msitarzewski/agency-agents]] · [link](https://github.com/msitarzewski/agency-agents)
- [[2026-08-09_radar_Mininglamp-OSSocto-web|Mininglamp-OSS/octo-web]] · [link](https://github.com/Mininglamp-OSS/octo-web)
- [[2026-08-09_radar_InsForgeInsForge|InsForge/InsForge]] · [link](https://github.com/InsForge/InsForge)
- [[2026-08-09_radar_KunAgentKun|KunAgent/Kun]] · [link](https://github.com/KunAgent/Kun)

## Liên quan
- [[Radar — Nền tảng và Công cụ Phát triển AI Agent]]