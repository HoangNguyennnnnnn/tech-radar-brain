---
source_count: 4
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: '2026-09-06'
---

# Tối ưu Ngữ cảnh và Bản đồ Mã nguồn cho AI (Context Engineering & Code — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Tối ưu Ngữ cảnh và Bản đồ Mã nguồn cho AI (Context Engineering & Code]] · 4 nguồn · 🗓 2026-08-07

## Tổng hợp đầy đủ

- **[[Radar — Tối ưu Ngữ cảnh và Bản đồ Mã nguồn cho AI (Context Engineering & Code|GitNexus]]**: Công cụ tạo bản đồ tri thức phía máy khách (client-side) chạy hoàn toàn trên trình duyệt. Nó lập chỉ mục bất kỳ kho mã nguồn nào (GitHub, GitLab, Local, ZIP) thành một bản đồ tương tác thể hiện các mối quan hệ phụ thuộc, chuỗi gọi hàm và luồng thực thi. GitNexus cung cấp các công cụ MCP thông minh giúp các AI Agent (Cursor, Claude Code) không bị sót ngữ cảnh kiến trúc. Dự án lưu ý không có bất kỳ token tiền điện tử chính thức nào.
- **code-review-graph**: Công cụ lập bản đồ trí tuệ mã nguồn ưu tiên cục bộ (local-first) cho MCP và CLI. Bằng cách sử dụng Tree-sitter để phân tích cú pháp và theo dõi các thay đổi một cách tuần tự, công cụ này giúp các trợ lý AI chỉ đọc những phần mã nguồn thực sự quan trọng, giảm thiểu chi phí token trong các tác vụ review trên các kho lưu trữ lớn.
- **LeanCTX (Lean Context)**: Lớp kỹ thuật ngữ cảnh chạy cục bộ dưới dạng tệp nhị phân Rust. LeanCTX giải quyết vấn đề đọc tệp lặp đi lặp lại và gửi lại toàn bộ lịch sử trò chuyện bằng cách nén dữ liệu (ví dụ: git status từ 800 token xuống 120 token) và lưu bộ nhớ đệm (re-read từ 2000 token xuống 13 token). Nó cũng tích hợp các công cụ bảo vệ và sổ cái tiết kiệm có chữ ký xác thực.
- **LoopX**: Nhân trạng thái nhẹ và mặt phẳng điều khiển cục bộ cho kỹ nghệ vòng lặp (loop engineering) của các nhóm [[AI Agent]]. LoopX giữ cho các mục tiêu dài hạn, rào cản kiểm duyệt, danh sách việc cần làm (todos), nhật ký bằng chứng và hạn ngạch chi tiêu luôn ổn định khi các agent thực hiện các lượt chạy giới hạn, ngăn chặn việc agent tự động chi tiêu vô ích khi không có tiến triển.

## Nguồn (4)
- [[2026-08-07_radar_abhigyanpatwariGitNexus|abhigyanpatwari/GitNexus]] · [link](https://github.com/abhigyanpatwari/GitNexus)
- [[2026-08-07_radar_tirth8205code-review-graph|tirth8205/code-review-graph]] · [link](https://github.com/tirth8205/code-review-graph)
- [[2026-08-06_radar_yvgudelean-ctx|yvgude/lean-ctx]] · [link](https://github.com/yvgude/lean-ctx)
- [[2026-08-06_radar_huangruitengloopx|huangruiteng/loopx]] · [link](https://github.com/huangruiteng/loopx)

## Liên quan
- [[Radar — Quản lý và Tối ưu hóa Mã nguồn và Môi trường Phát triển]]
- [[Radar — Công nghệ Quản lý Ngữ cảnh và Bản đồ Tri thức cho AI (Context Engineering)]]