---
source_count: 4
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-09-26
---

# Bộ nhớ dài hạn & Đồ thị tri thức cho AI — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Bộ nhớ dài hạn & Đồ thị tri thức cho AI]] · 4 nguồn · 🗓 2026-09-26

## Tổng hợp đầy đủ

Để giải quyết giới hạn ngữ cảnh của LLM, các giải pháp quản lý bộ nhớ và tri thức đang được nâng cấp mạnh mẽ. Mem0 công bố thuật toán bộ nhớ mới (tháng 4/2026) giúp nâng điểm số chính xác truy xuất lên 92.5% (trên LoCoMo) và 94.4% (trên LongMemEval) nhờ cơ chế trích xuất một lần (ADD-only), liên kết thực thể (entity linking) và suy luận thời gian (temporal reasoning). Claude-Mem cung cấp hệ thống nén bộ nhớ ngữ cảnh tự động cho Claude Code và các agent khác, giúp lưu trữ tóm tắt ngữ nghĩa của các phiên làm việc trước đó và nạp lại khi cần. Về mặt hiểu cấu trúc mã nguồn, Codebase-Memory MCP cho phép lập chỉ mục toàn bộ kho mã nguồn thành đồ thị tri thức (knowledge graph) chỉ trong vài mili-giây (hoặc 3 phút đối với nhân Linux 28 triệu dòng code) nhờ phân tích cú pháp AST bằng Tree-sitter kết hợp phân giải kiểu ngữ nghĩa Hybrid LSP. Ngoài ra, LLM Wiki Compiler (llmwiki) hỗ trợ biên dịch các thư mục tài liệu thô thành một wiki định dạng markdown có liên kết chéo và khả năng truy vết nguồn gốc (provenance) rõ ràng, giúp con người và Agent dễ dàng tra cứu.

---

## Nguồn (4)
- [[2026-09-26_radar_atomicstratallm-wiki-compiler|atomicstrata/llm-wiki-compiler]] · [link](https://github.com/atomicstrata/llm-wiki-compiler)
- [[2026-09-25_radar_thedotmackclaude-mem|thedotmack/claude-mem]] · [link](https://github.com/thedotmack/claude-mem)
- [[2026-09-25_radar_DeusDatacodebase-memory-mcp|DeusData/codebase-memory-mcp]] · [link](https://github.com/DeusData/codebase-memory-mcp)
- [[2026-09-21_radar_mem0aimem0|mem0ai/mem0]] · [link](https://github.com/mem0ai/mem0)