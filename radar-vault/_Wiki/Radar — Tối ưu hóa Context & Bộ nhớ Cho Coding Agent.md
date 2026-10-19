---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-summary
aliases:
- Context Compression
- Repowise
- Headroom
- XERJ
- Token Savings
updated: '2026-10-19'
status: draft
source_count: 4
---

# Tối ưu hóa Context & Bộ nhớ Cho Coding Agent

> 📈 Xu hướng · 4 nguồn · 🗓 🆕 Mới 2026-10-19

## Điểm chính

- Xu hướng nén bối cảnh (context compression) và lập chỉ mục (indexing) giúp giảm chi phí token và kéo dài phiên làm việc của Agent.
- billion-context cho phép duy trì phiên làm việc kéo dài hàng tháng, tiết kiệm 5 lần token chỉ với cửa sổ bối cảnh 100K.
- Repowise lập chỉ mục codebase cục bộ một lần duy nhất, giúp agent giảm 31.6% lượng token đầu ra và giảm số lượng tool call từ 7.2 xuống 3.8.
- Headroom đóng vai trò thư viện/proxy/MCP server giúp nén dữ liệu đầu vào (logs, RAG, JSON) trực tiếp trên máy người dùng, cắt giảm 20–95% token.
- XERJ tự động lập chỉ mục codebase/PDF/logs để tra cứu tức thì, tiêu tốn ít hơn 40 lần token so với việc dùng grep và sed.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Tối ưu hóa Context & Bộ nhớ Cho Coding Agent (chi tiết)|Tối ưu hóa Context & Bộ nhớ Cho Coding Agent — chi tiết]]

## Nguồn (4)
- [[2026-10-14_radar_ranxiangleibillion-context|ranxianglei/billion-context]] · [link](https://github.com/ranxianglei/billion-context)
- [[2026-10-13_radar_repowise-devrepowise|repowise-dev/repowise]] · [link](https://github.com/repowise-dev/repowise)
- [[2026-10-11_radar_headroomlabs-aiheadroom|headroomlabs-ai/headroom]] · [link](https://github.com/headroomlabs-ai/headroom)
- [[2026-10-09_radar_xerj-orgxerj|xerj-org/xerj]] · [link](https://github.com/xerj-org/xerj)

## Liên quan
- [[Radar — Tối ưu Context & Quản lý Mã nguồn Cho LLM]]