---
type: note
tags: [type/radar, domain/tech, radar-kind/xu-hướng, radar-detail]
updated: 2026-10-19
status: draft
source_count: 4
---

# Tối ưu hóa Context & Bộ nhớ Cho Coding Agent — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Tối ưu hóa Context & Bộ nhớ Cho Coding Agent]] · 4 nguồn · 🗓 2026-10-19

## Tổng hợp đầy đủ

Vấn đề lãng phí token và giới hạn cửa sổ bối cảnh (context window) khi làm việc với AI coding agent đang được giải quyết bằng các công cụ tối ưu hóa dữ liệu đầu vào và chỉ mục codebase:

- **billion-context (Bài 26):** Plugin nén bối cảnh tăng cường dựa trên cơ chế phân tầng lũy tiến (hierarchical compression). Nghiên cứu thực nghiệm kéo dài 4.5 tháng với hơn 18.76 tỷ token đầu vào cho thấy plugin giữ tỷ lệ hit prefix-cache từ 95–97%, giúp các phiên làm việc kéo dài hàng tháng (chứa hàng tỷ token) chạy ổn định trên các mô hình bối cảnh 100K–200K mà không bị vi phạm giới hạn cửa sổ.
- **Repowise (Bài 29):** Hệ thống phân tích codebase cục bộ mã nguồn mở (AGPL-3.0). Repowise tự động lập chỉ mục đồ thị cuộc gọi (call graph), lịch sử Git, kiểm thử và quyết định kiến trúc một lần duy nhất. Khi agent truy vấn, công cụ cung cấp chính xác ngữ cảnh cần thiết mà không yêu cầu LLM phải quét lại toàn bộ thư mục, giảm 31.6% token output và tăng tỷ lệ phát hiện lỗi.
- **Headroom (Bài 37):** Công cụ nén mọi dữ liệu Agent đọc (tool outputs, logs, RAG chunks, tập tin) trước khi gửi tới LLM. Headroom chạy hoàn toàn trên máy cục bộ dưới dạng Python/TS library, proxy hoặc MCP server. Dữ liệu thực tế ghi nhận mức giảm 20% token đối với mã nguồn và 60–95% đối với dữ liệu cấu trúc JSON, giữ nguyên chất lượng câu trả lời.
- **XERJ (Bài 55):** Hệ thống tìm kiếm AI cục bộ tương thích với Elasticsearch, cho phép lập chỉ mục tự động bất kỳ thư mục mã nguồn nào. Công cụ giúp các coding agent tìm chính xác đoạn mã cần thiết thay vì đọc từng tệp bằng grep/sed, giúp giảm token output của agent khoảng 2.7 lần đến 5 lần trong thực tế.

---

## Nguồn (4)
- [[2026-10-14_radar_ranxiangleibillion-context|ranxianglei/billion-context]] · [link](https://github.com/ranxianglei/billion-context)
- [[2026-10-13_radar_repowise-devrepowise|repowise-dev/repowise]] · [link](https://github.com/repowise-dev/repowise)
- [[2026-10-11_radar_headroomlabs-aiheadroom|headroomlabs-ai/headroom]] · [link](https://github.com/headroomlabs-ai/headroom)
- [[2026-10-09_radar_xerj-orgxerj|xerj-org/xerj]] · [link](https://github.com/xerj-org/xerj)
