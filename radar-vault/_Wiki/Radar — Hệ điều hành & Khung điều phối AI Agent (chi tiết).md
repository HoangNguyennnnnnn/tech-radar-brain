---
source_count: 10
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
type: note
updated: '2026-09-19'
---

# Hệ điều hành & Khung điều phối AI Agent — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Hệ điều hành & Khung điều phối AI Agent]] · 10 nguồn · 🗓 2026-08-14

## Tổng hợp đầy đủ

Mảng công nghệ [[AI Agent]] đang chứng kiến sự bùng nổ của các nền tảng điều phối (orchestration) và không gian làm việc tích hợp (workspaces). Thay vì chạy các dòng lệnh đơn lẻ, các dự án như **holaOS** (21), **Centaur** (22), **Omnigent** (25) và **Orca** (39) đang định hình khái niệm "Agent OS" - nơi người dùng có thể chạy song song nhiều Agent hàng đầu như Claude Code, Codex, Cursor hay Pi trong cùng một môi trường, chia sẻ chung bộ nhớ (shared memory) và ngữ cảnh.

Để giải quyết bài toán kết nối, giao thức **Model Context Protocol (MCP)** được áp dụng rộng rãi, tiêu biểu là **Apify MCP Server** (2) giúp Agent truy cập hàng ngàn công cụ cào dữ liệu web, hay **Corsair** (52) đóng vai trò lớp tích hợp hợp nhất bảo mật, cho phép người dùng kiểm soát quyền truy cập nhạy cảm (như gửi email) thông qua cơ chế phê duyệt thủ công.

Về mặt hạ tầng, **Centaur** của Paradigm cung cấp môi trường sandbox cô lập dựa trên Kubernetes để chạy Agent an toàn cho doanh nghiệp. Trong khi đó, **Switchyard** (35) từ NVIDIA-NeMo hoạt động như một proxy dịch thuật giao thức giữa các API của OpenAI và Anthropic, cho phép các coding agent giao tiếp mượt mà với các mô hình mã nguồn mở chạy trên vLLM hay Ollama. Các framework như **Embabel** (26) mang đến khả năng lập kế hoạch động (OODA loop) cho JVM, còn **Eigent** (47) cung cấp giải pháp máy tính ảo (Cowork desktop) mã nguồn mở thay thế cho các dịch vụ trả phí.

---

## Nguồn (10)
- [[2026-08-14_radar_apifyapify-mcp-server|apify/apify-mcp-server]] · [link](https://github.com/apify/apify-mcp-server)
- [[2026-08-13_radar_holaboss-aiholaOS|holaboss-ai/holaOS]] · [link](https://github.com/holaboss-ai/holaOS)
- [[2026-08-13_radar_paradigmxyzcentaur|paradigmxyz/centaur]] · [link](https://github.com/paradigmxyz/centaur)
- [[2026-08-13_radar_omnigent-aiomnigent|omnigent-ai/omnigent]] · [link](https://github.com/omnigent-ai/omnigent)
- [[2026-08-13_radar_embabelembabel-agent|embabel/embabel-agent]] · [link](https://github.com/embabel/embabel-agent)
- [[2026-08-13_radar_NVIDIA-NeMoSwitchyard|NVIDIA-NeMo/Switchyard]] · [link](https://github.com/NVIDIA-NeMo/Switchyard)
- [[2026-08-11_radar_stablyaiorca|stablyai/orca]] · [link](https://github.com/stablyai/orca)
- [[2026-08-11_radar_eigent-aieigent|eigent-ai/eigent]] · [link](https://github.com/eigent-ai/eigent)
- [[2026-08-11_radar_corsairdevcorsair|corsairdev/corsair]] · [link](https://github.com/corsairdev/corsair)
- [[2026-08-11_radar_code-yeongyuoh-my-openagent|code-yeongyu/oh-my-openagent]] · [link](https://github.com/code-yeongyu/oh-my-openagent)

## Liên quan
- [[Radar — Hệ sinh thái và Framework phát triển AI Agent]]
- [[Radar — Hệ điều hành và Khung điều phối AI Agent]]