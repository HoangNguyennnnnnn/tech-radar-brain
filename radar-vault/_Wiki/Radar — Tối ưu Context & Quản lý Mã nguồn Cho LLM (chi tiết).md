---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-12-03
status: draft
source_count: 5
---

# Tối ưu Context & Quản lý Mã nguồn Cho LLM — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Tối ưu Context & Quản lý Mã nguồn Cho LLM]] · 5 nguồn · 🗓 2026-12-03

## Tổng hợp đầy đủ

- **billion-context (Bài 17):** Plugin nén ngữ cảnh áp dụng phương pháp nén phân tầng lũy tiến dựa trên mô hình (Model-Driven Incremental Hierarchical Compression, không qua huấn luyện), giữ tỷ lệ prefix-cache hit ở mức 95–97%. Hệ thống giúp giảm 5 lần lượng token tiêu thụ và cho phép một phiên làm việc kéo dài hàng tháng chỉ với cửa sổ ngữ cảnh 100K-200K. Đã được thử nghiệm thực nghiệm qua 4.5 tháng với hơn 18.76 tỷ input token tích lũy mà không vi phạm cửa sổ ngữ cảnh.
- **Repowise (Bài 20):** Đánh chỉ mục mã nguồn, đồ thị cuộc gọi (call graph), lịch sử git và tài liệu trực tiếp trên máy cục bộ. Đồ thị cuộc gọi kiểm tra đạt độ chính xác 0.976 - 0.995 trên Go và TypeScript, hoàn toàn không gọi LLM để trích xuất, giúp agent giảm 31.6% output token và 2.3x lượt gọi công cụ.
- **Headroom (Bài 32):** Trạm/công cụ nén dữ liệu cục bộ chạy trước khi dữ liệu chạm tới LLM, nén mọi thông tin agent đọc (log, kết quả tool, file, đoạn dữ liệu RAG, lịch sử chat). Giúp giảm 20% token đối với các công cụ lập trình và từ 60-95% đối với dữ liệu cấu trúc JSON mà vẫn giữ nguyên chất lượng câu trả lời. Cung cấp dạng thư viện Python/TypeScript, Proxy (`headroom proxy`), lệnh bọc agent (`headroom wrap`) và máy chủ MCP (`headroom_compress`). Hỗ trợ bộ nhớ chung giữa các Agent (Claude, Codex, Gemini, Grok) và học hỏi từ các phiên thất bại để ghi lại quy tắc vào file hướng dẫn.
- **XERJ (Bài 46):** Công cụ tìm kiếm nội bộ tương thích Elasticsearch, giúp agent không phải đọc từng tệp tin lẻ bằng grep/sed. Giúp cắt giảm 2.7x đến 5x output token của coding agent trong thực tế.
- **dsh-context:** Plugin trực quan hóa context dành cho DeepSeek Harness, cung cấp bảng điều khiển Context Insights, theo dõi KPI sử dụng token/chi phí trong 7 ngày, bản đồ nhiệt hoạt động, biểu đồ phân rã ngữ cảnh và quản lý mạng lưới Agent (Fleet tab).
Vấn đề lãng phí token và giới hạn cửa sổ bối cảnh (context window) khi làm việc với AI coding agent đang được giải quyết bằng các công cụ tối ưu hóa dữ liệu đầu vào và chỉ mục codebase:
- **billion-context (Bài 26):** Plugin nén bối cảnh tăng cường dựa trên cơ chế phân tầng lũy tiến (hierarchical compression). Nghiên cứu thực nghiệm kéo dài 4.5 tháng với hơn 18.76 tỷ token đầu vào cho thấy plugin giữ tỷ lệ hit prefix-cache từ 95–97%, giúp các phiên làm việc kéo dài hàng tháng (chứa hàng tỷ token) chạy ổn định trên các mô hình bối cảnh 100K–200K mà không bị vi phạm giới hạn cửa sổ.
- **Repowise (Bài 29):** Hệ thống phân tích codebase cục bộ mã nguồn mở (AGPL-3.0). Repowise tự động lập chỉ mục đồ thị cuộc gọi (call graph), lịch sử Git, kiểm thử và quyết định kiến trúc một lần duy nhất. Khi agent truy vấn, công cụ cung cấp chính xác ngữ cảnh cần thiết mà không yêu cầu LLM phải quét lại toàn bộ thư mục, giảm 31.6% token output và tăng tỷ lệ phát hiện lỗi.
- **Headroom (Bài 37):** Công cụ nén mọi dữ liệu Agent đọc (tool outputs, logs, RAG chunks, tập tin) trước khi gửi tới LLM. Headroom chạy hoàn toàn trên máy cục bộ dưới dạng Python/TS library, proxy hoặc MCP server. Dữ liệu thực tế ghi nhận mức giảm 20% token đối với mã nguồn và 60–95% đối với dữ liệu cấu trúc JSON, giữ nguyên chất lượng câu trả lời.
- **XERJ (Bài 55):** Hệ thống tìm kiếm AI cục bộ tương thích với Elasticsearch, cho phép lập chỉ mục tự động bất kỳ thư mục mã nguồn nào. Công cụ giúp các coding agent tìm chính xác đoạn mã cần thiết thay vì đọc từng tệp bằng grep/sed, giúp giảm token output của agent khoảng 2.7 lần đến 5 lần trong thực tế.
---

## Nguồn (5)
- [[2026-10-24_radar_bowenliang123dsh-context|bowenliang123/dsh-context]] · [link](https://github.com/bowenliang123/dsh-context)
- [[2026-10-14_radar_ranxiangleibillion-context|ranxianglei/billion-context]] · [link](https://github.com/ranxianglei/billion-context)
- [[2026-10-11_radar_headroomlabs-aiheadroom|headroomlabs-ai/headroom]] · [link](https://github.com/headroomlabs-ai/headroom)
- [[2026-10-13_radar_repowise-devrepowise|repowise-dev/repowise]] · [link](https://github.com/repowise-dev/repowise)
- [[2026-10-09_radar_xerj-orgxerj|xerj-org/xerj]] · [link](https://github.com/xerj-org/xerj)
