---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
updated: '2026-10-20'
status: draft
source_count: 4
---

# Tối ưu Context & Quản lý Mã nguồn Cho LLM — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Tối ưu Context & Quản lý Mã nguồn Cho LLM]] · 4 nguồn · 🗓 2026-10-17

## Tổng hợp đầy đủ

- **billion-context (Bài 17):** Plugin nén ngữ cảnh phân cấp dựa trên mô hình (không qua huấn luyện), giữ tỷ lệ prefix-cache hit ở mức 95–97%. Đã được thử nghiệm qua 4.5 tháng với hơn 18.76 tỷ input token tích lũy mà không vi phạm vi phạm cửa sổ ngữ cảnh.
- **Repowise (Bài 20):** Đánh chỉ mục mã nguồn, đồ thị cuộc gọi (call graph), lịch sử git và tài liệu trực tiếp trên máy cục bộ. Đồ thị cuộc gọi kiểm tra đạt độ chính xác 0.976 - 0.995 trên Go và TypeScript, hoàn toàn không gọi LLM để trích xuất, giúp agent giảm 31.6% output token và 2.3x lượt gọi công cụ.
- **Headroom (Bài 32):** Công cụ nén mọi thông tin agent đọc (log, kết quả tool, RAG, lịch sử chat) trên máy cục bộ. Cung cấp dạng thư viện Python/TypeScript, Proxy (`headroom proxy`), lệnh bọc agent (`headroom wrap`) và máy chủ MCP (`headroom_compress`).
- **XERJ (Bài 46):** Công cụ tìm kiếm nội bộ tương thích Elasticsearch, giúp agent không phải đọc từng tệp tin lẻ bằng grep/sed. Giúp cắt giảm 2.7x đến 5x output token của coding agent trong thực tế.

---

## Nguồn (4)
- [[2026-10-14_radar_ranxiangleibillion-context|ranxianglei/billion-context]] · [link](https://github.com/ranxianglei/billion-context)
- [[2026-10-13_radar_repowise-devrepowise|repowise-dev/repowise]] · [link](https://github.com/repowise-dev/repowise)
- [[2026-10-11_radar_headroomlabs-aiheadroom|headroomlabs-ai/headroom]] · [link](https://github.com/headroomlabs-ai/headroom)
- [[2026-10-09_radar_xerj-orgxerj|xerj-org/xerj]] · [link](https://github.com/xerj-org/xerj)

## Liên quan
- [[Radar — Giải pháp Nén Ngữ cảnh & Tối ưu Token cho LLM]]