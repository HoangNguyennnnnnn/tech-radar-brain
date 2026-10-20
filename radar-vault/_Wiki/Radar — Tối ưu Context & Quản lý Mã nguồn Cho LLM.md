---
type: note
aliases:
- billion-context
- Repowise
- Headroom
- XERJ
- Token Saving
source_count: 4
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-summary
updated: '2026-10-20'
---

# Tối ưu Context & Quản lý Mã nguồn Cho LLM

> 📈 Xu hướng · 4 nguồn · 🗓 🆕 Mới 2026-10-17

## Điểm chính

- Các giải pháp giảm chi phí token và nén ngữ cảnh (context) giúp agent duy trì phiên làm việc dài hạn mà không vượt giới hạn cửa sổ văn bản.
- billion-context cho phép giảm 5 lần token và duy trì phiên làm việc hàng tỷ token trên cửa sổ 100K.
- Repowise lập chỉ mục tĩnh cho codebase (call graph, git, test) mà không tiêu tốn lượt gọi LLM nào.
- Headroom nén đầu ra công cụ, log, RAG chunk giúp giảm từ 20% đến 95% token trước khi gửi tới LLM.
- XERJ tự động đánh chỉ mục codebase/[[Radar — Công cụ xử lý tài liệu & OCR|PDF]]/log, tiêu tốn ít hơn 40 lần token so với các lệnh grep/sed truyền thống.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Tối ưu Context & Quản lý Mã nguồn Cho LLM (chi tiết)|Tối ưu Context & Quản lý Mã nguồn Cho LLM — chi tiết]]

## Nguồn (4)
- [[2026-10-14_radar_ranxiangleibillion-context|ranxianglei/billion-context]] · [link](https://github.com/ranxianglei/billion-context)
- [[2026-10-13_radar_repowise-devrepowise|repowise-dev/repowise]] · [link](https://github.com/repowise-dev/repowise)
- [[2026-10-11_radar_headroomlabs-aiheadroom|headroomlabs-ai/headroom]] · [link](https://github.com/headroomlabs-ai/headroom)
- [[2026-10-09_radar_xerj-orgxerj|xerj-org/xerj]] · [link](https://github.com/xerj-org/xerj)

## Liên quan
- [[Radar — Giải pháp Nén Ngữ cảnh & Tối ưu Token cho LLM]]
- [[Radar — Tối ưu hóa Context & Bộ nhớ Cho Coding Agent]]
- [[Radar — Tối ưu hóa và Mô hình AI chuyên biệt]]
- [[Radar — Tối ưu hóa Context và Token cho AI Coding Agents]]
- [[Radar — Công cụ hỗ trợ AI Agent & Tối ưu hóa Prompt (chi tiết)]]