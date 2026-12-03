---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-summary]
aliases: ["billion-context", "Repowise", "Headroom", "XERJ", "Token Saving", "dsh-context", "Context Compression", "DeepSeek Harness", "Token Savings"]
updated: 2026-12-03
status: draft
source_count: 5
---

# Tối ưu Context & Quản lý Mã nguồn Cho LLM

> 🔬 Nghiên cứu · 5 nguồn · 🗓 🔄 Cập nhật 2026-12-03

## Điểm chính

- Giải quyết bài toán giới hạn cửa sổ ngữ cảnh (Context Window) và chi phí token đắt đỏ khi vận hành các [[AI Agent]] thời gian dài.
- Công nghệ nén ngữ cảnh phân tầng cho phép duy trì các phiên làm việc kéo dài hàng tháng với lượng token tích lũy lên tới hàng tỷ mà không vượt quá giới hạn cửa sổ.
- Các công cụ cắt giảm dữ liệu đầu vào (Tool outputs, RAG chunks, logs) trước khi gửi tới LLM giúp tiết kiệm từ 20% đến 95% số lượng token.
- Trực quan hóa vòng đời context giúp lập trình viên hiểu rõ cách ngữ cảnh được tạo ra, nén và tiến hóa qua các Agent.
- Xu hướng nén bối cảnh (context compression) và lập chỉ mục (indexing) giúp giảm chi phí token và kéo dài phiên làm việc của Agent.
- billion-context cho phép duy trì phiên làm việc kéo dài hàng tháng, tiết kiệm 5 lần token chỉ với cửa sổ bối cảnh 100K.
- Repowise lập chỉ mục codebase cục bộ một lần duy nhất, giúp agent giảm 31.6% lượng token đầu ra và giảm số lượng tool call từ 7.2 xuống 3.8.
- Headroom đóng vai trò thư viện/proxy/MCP server giúp nén dữ liệu đầu vào (logs, RAG, JSON) trực tiếp trên máy người dùng, cắt giảm 20–95% token.
- XERJ tự động lập chỉ mục codebase/PDF/logs để tra cứu tức thì, tiêu tốn ít hơn 40 lần token so với việc dùng grep và sed.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Tối ưu Context & Quản lý Mã nguồn Cho LLM (chi tiết)|Tối ưu Context & Quản lý Mã nguồn Cho LLM — chi tiết]]

## Nguồn (5)
- [[2026-10-24_radar_bowenliang123dsh-context|bowenliang123/dsh-context]] · [link](https://github.com/bowenliang123/dsh-context)
- [[2026-10-14_radar_ranxiangleibillion-context|ranxianglei/billion-context]] · [link](https://github.com/ranxianglei/billion-context)
- [[2026-10-11_radar_headroomlabs-aiheadroom|headroomlabs-ai/headroom]] · [link](https://github.com/headroomlabs-ai/headroom)
- [[2026-10-13_radar_repowise-devrepowise|repowise-dev/repowise]] · [link](https://github.com/repowise-dev/repowise)
- [[2026-10-09_radar_xerj-orgxerj|xerj-org/xerj]] · [link](https://github.com/xerj-org/xerj)

## Liên quan
- [[Radar — Tối ưu hóa & Nén dữ liệu cho LLM]]
- [[Radar — Các tiến bộ kỹ thuật, tối ưu hóa hệ thống và thuật toán AI mới (chi tiết)]]
- [[Radar — Giải pháp Nén Ngữ cảnh & Tối ưu Token cho LLM (chi tiết)]]
