---
source_count: 6
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-11-03
---

# Suy luận LLM Cục bộ, Bảo mật AI và Môi trường Sandbox — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Suy luận LLM Cục bộ, Bảo mật AI và Môi trường Sandbox]] · 6 nguồn · 🗓 2026-11-03

## Tổng hợp đầy đủ

- **Tối ưu suy luận cục bộ**: `FlashML-org/FreeToken` là engine phục vụ mô hình MoE cạnh biên (edge-native), kết hợp GPU, CPU và RAM máy tính thành nền tảng suy luận linh hoạt. Hệ thống hỗ trợ chạy các mô hình lớn như DeepSeek-V4-Flash, Qwen3.6-35B-A3B với bộ nhớ đệm KV và tính năng gán lại VRAM động. `janhq/jan` cung cấp ứng dụng máy tính nguồn mở hỗ trợ tải và chạy LLM cục bộ (Llama, Gemma, Qwen) hoặc kết nối API đám mây, hỗ trợ giao thức MCP và API tương thích OpenAI.
- **An toàn & Bảo mật AI**: `anthropics/sandbox-runtime` (srt) từ Anthropic là công cụ sandbox nhẹ sử dụng cơ chế gốc của HĐH (`sandbox-exec` trên macOS, `bubblewrap` trên Linux) để hạn chế quyền truy cập tệp và mạng của process agent. `beenuar/AiSOC` là trung tâm vận hành an ninh mạng mã nguồn mở tự host, sử dụng [[AI Agent]] để tự động phân loại cảnh báo, điều tra theo khung [[Radar — An ninh mạng AI, Đội ngũ SOC và Nghiên cứu Mẫu Prompt Jailbreak|MITRE ATT&CK]] và xuất nhật ký quyết định cho con người phê duyệt. `togg53192-cmd/jailbreaks` tổng hợp 32 system prompt, jailbreak và chính sách workspace trên 26+ mô hình AI nhằm phục vụ nghiên cứu an ninh mạng.
- **Điều khiển Nhà thông minh**: `homeassistant-ai/ha-mcp` cung cấp MCP Server chính thức cho Home Assistant, cho phép các trợ lý AI tương tác và điều khiển thiết bị [[Radar — Ứng dụng LLM theo ngành — IoT, nhà thông minh, logistics, công nghiệp|nhà thông minh]] bằng ngôn ngữ tự nhiên.

---

## Nguồn (6)
- [[2026-11-03_radar_FlashML-orgFreeToken|FlashML-org/FreeToken]] · [link](https://github.com/FlashML-org/FreeToken)
- [[2026-11-03_radar_beenuarAiSOC|beenuar/AiSOC]] · [link](https://github.com/beenuar/AiSOC)
- [[2026-11-01_radar_togg53192-cmdjailbreaks|togg53192-cmd/jailbreaks]] · [link](https://github.com/togg53192-cmd/jailbreaks)
- [[2026-11-01_radar_janhqjan|janhq/jan]] · [link](https://github.com/janhq/jan)
- [[2026-10-28_radar_homeassistant-aiha-mcp|homeassistant-ai/ha-mcp]] · [link](https://github.com/homeassistant-ai/ha-mcp)
- [[2026-10-26_radar_anthropicssandbox-runtime|anthropics/sandbox-runtime]] · [link](https://github.com/anthropics/sandbox-runtime)