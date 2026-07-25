---
source_count: 3
sources:
- '[[2026-06-20_GitHub_-_lucasastorianllmwiki_Open_Sourc|2026-06-20 GitHub - lucasastorianllmwiki
  Open Sourc]]'
- '[[2026-06-20_gist_LLM_Wiki|2026-06-20 gist LLM Wiki]]'
- '[[2026-06-20_gist_LLM_Wiki_2|2026-06-20 gist LLM Wiki 2]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
---

# 2026-06-20 GitHub - lucasastorianllmwiki Open Sourc

=== PAGE: [[LLM Wiki App (lucasastorian)]]
[[LLM Wiki App (lucasastorian)]] là hiện thực hóa nguồn mở dựa theo [[LLM Wiki Pattern by Andrej Karpathy]], giúp chuyển đổi các tài liệu đọc rời rạc và nghiên cứu thành một [[Personal Knowledge Management|bộ não thứ hai (second brain)]] được bảo trì tự động bởi AI. Dự án này được thiết kế để hoạt động ở ba quy mô khác nhau: cho cá nhân, cho AI ([[AI Agent]]), và cho tổ chức nhằm duy trì trí nhớ tập thể.

== Tính năng chính ==
- **Kết nối qua MCP**: Cho phép tích hợp các ứng dụng tương thích với Model Context Protocol như [[CLAUDE]].ai, [[CLAUDE]] Cowork, [[Claude Code]] hoặc Codex ([[Hướng dẫn — Lệnh & MCP tools]]).
- **Tiện ích mở rộng Chrome**: Cho phép [[Tool — Capture (nạp nguồn)|cắt (clip) trang web và PDF]], đánh dấu các phần quan trọng và để lại bình luận mà AI có thể nhìn thấy qua MCP.
- **Hỗ trợ tải lên đa dạng**: Xử lý các định dạng Markdown, PowerPoint, PDF, Word, Excel, hình ảnh, v.v.
- **Giao diện Web**: Xây dựng bằng Next.js giúp người dùng duyệt wiki, xem các nguồn gốc, trực quan hóa biểu đồ [[Knowledge Graph]], sơ đồ Mermaid và các biểu đồ trực quan khác.

== Kiến trúc & Vận hành ==
Ứng dụng hỗ trợ hai chế độ chạy chính:
1. **Chế độ cục bộ (Local mode)**: Chạy trực tiếp trên máy cá nhân (`./llmwiki open`), lưu trữ tệp Markdown trong thư mục `wiki/` của workspace và sử dụng SQLite (`index.db`) cho việc tìm kiếm.
2. **Chế độ lưu trữ đám mây (Hosted mode)**: Sử dụng cơ sở dữ liệu PostgreSQL kết hợp với S3.

Thông qua lớp trừu tượng lưu trữ **[[VaultFS]]**, các thao tác của AI (đọc, tạo, chỉnh sửa, xóa, kiểm tra [[Tool — Lint & Hygiene|lỗi định dạng]]) hoạt động đồng nhất bất kể backend là tệp cục bộ hay cơ sở dữ liệu đám mây. Dự án cũng hỗ trợ quy trình tự động hóa ban đêm ([[Tool — Dream (Nightly Dreaming)]]) để định kỳ tổng hợp nguồn mới và cập nhật các trang wiki.

== Xem thêm ==
- [[LLM Wiki Pattern by Andrej Karpathy]]
- Model Context Protocol (MCP)
- [[Tool — Capture (nạp nguồn)]]
- [[Tool — Lint & Hygiene]]

## Liên quan
- [[Open-Source LLM Wiki Implementations and Guides]]
- [[Wiki Compiler App (atomicstrata)]]
- [[ussumantllm-wiki-compiler-github-repository]]
- [[LLM Wiki Compiler]]
- [[Wiki Compiler Implementations (Insight)]]
- [[Kiến trúc ba lớp LLM Wiki]]
- [[atomicstrata-llm-wiki-compiler]]
- [[Wiki Log]]
- [[Learning Layers (LLM Wiki)]]
- [[Awesome LLM Knowledge Bases]]
- [[LLM Wiki App (nashsu)]]


## Mẫu Triển khai trong Cộng đồng

Mô hình [[LLM Wiki Pattern by Andrej Karpathy]] đã truyền cảm hứng cho nhiều triển khai mã nguồn mở và quy trình làm việc thực tế từ cộng đồng developer:

### 1. Quy trình thư mục `.brain` (samflipppy)
Người dùng samflipppy sử dụng một thư mục `.brain` ngay tại root của dự án chứa các tệp markdown nhằm duy trì ngữ cảnh liên tục giữa các phiên làm việc của [[AI Agent]]. 
- **Tác động:** Cách tiếp cận này thay đổi hoàn toàn các phiên làm việc với AI: thay vì phải giải thích lại toàn bộ dự án từ đầu, agent chỉ cần đọc tệp `.brain` để bắt đầu công việc ngay lập tức.
- **Xử lý trích xuất dữ liệu:** Hệ thống của samflipppy đã chuyển từ việc bắt buộc tuân thủ schema bằng Genkit sang giải mã JSON thủ công (manual JSON parsing) do mô hình Gemini liên tục thất bại trong việc thực thi đầu ra có cấu trúc (structured output enforcement).

### 2. Triển khai llmbase (Hosuke)
Hosuke đã phát triển một phiên bản mã nguồn mở của hệ thống mang tên `llmbase` (mã nguồn có sẵn tại `https://github.com/Hosuke/llmbase`).
- **Đặc điểm:** `llmbase` tích hợp sẵn giao diện web bằng React, loại bỏ sự phụ thuộc vào [[Obsidian (software)]] làm frontend. Điều này giúp hệ thống trở nên khép kín (self-contained) và có thể triển khai chỉ bằng một câu lệnh.

### 3. Quy trình Học tập Tự động (Bhagyeshsp & Logancautrell)
- **Hệ thống của Bhagyeshsp:** Duy trì một thư mục 'learning' cá nhân gồm các thư mục con cho từng chủ đề chuyên biệt và một tệp root `progress.md`. Quy trình bao gồm các phiên học tập nhanh (learning sprint) kéo dài từ 15-30 phút với sự hỗ trợ của agent. Agent giảng dạy các khái niệm theo hồ sơ và sở thích của người học. Khi hoàn thành một lớp khái niệm, agent kết thúc phiên làm việc, cập nhật tệp tiến độ của chủ đề, đồng thời đánh dấu ghi chú và mục tiêu phiên tiếp theo cho thể hiện agent (agent instance) kế tiếp.
- **Triển khai của Logancautrell:** Áp dụng quy trình tương tự kết hợp giữa Zed code và [[Obsidian (software)]].

## Cơ chế Bắt lỗi và Độ tin cậy (Model Fallback Chains)
Các chuỗi mô hình dự phòng (Model fallback chains) được đánh giá là rất hữu ích trong vận hành thực tế. Khi mô hình LLM chính bị hết thời gian xử lý (timeout) trong quá trình biên dịch giữa chừng, việc tự động chuyển sang mô hình phụ sẽ đảm bảo wiki tiếp tục tăng trưởng mà không cần sự can thiệp thủ công. Cơ chế fallback này đặc biệt phát huy hiệu quả khi kết hợp với một tiến trình tự động (autonomous worker) thực hiện việc nạp dữ liệu liên tục.


- Type: GitHub Repository / Discussion Source
- Aliases: `GitHub LLM Wiki Open Source`, `lucasastorian/llm-wiki`
- Summary: Nguồn tài nguyên và thảo luận mã nguồn mở từ GitHub về pattern [[LLM Wiki Pattern by Andrej Karpathy|LLM-Wiki]] của Karpathy.