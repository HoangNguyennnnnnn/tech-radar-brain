---
source_count: 5
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-08-08
---

# Công nghệ Quản lý Ngữ cảnh và Bản đồ Tri thức cho AI (Context Engineering) — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Công nghệ Quản lý Ngữ cảnh và Bản đồ Tri thức cho AI (Context Engineering)]] · 5 nguồn · 🗓 2026-08-08

## Tổng hợp đầy đủ

- **LeanCTX (Lean Context)**: Lớp xử lý ngữ cảnh cục bộ viết bằng Rust dành cho AI coding agent. Nó giải quyết vấn đề lãng phí token do việc đọc lại file liên tục (ví dụ: giảm từ 2000 token xuống còn 13 token nhờ cache) và nén dữ liệu trạng thái git (từ 800 token xuống 120 token). LeanCTX cũng cung cấp sổ cái tiết kiệm (savings ledger) có chữ ký xác thực để chứng minh lượng token đã tiết kiệm được.
- **code-review-graph**: Công cụ xây dựng đồ thị thông tin mã nguồn cục bộ cho MCP và CLI. Bằng cách sử dụng Tree-sitter để phân tích cấu trúc và theo dõi các thay đổi một cách gia tăng, công cụ này giúp các trợ lý AI giảm thiểu lượng ngữ cảnh phải đọc khi thực hiện tác vụ review code trên các kho lưu trữ lớn.
- **GitNexus**: Công cụ tạo đồ thị tri thức phía máy khách (client-side) chạy hoàn toàn trong trình duyệt. Người dùng chỉ cần thả một kho lưu trữ Git hoặc file ZIP vào để nhận được một đồ thị tương tác biểu diễn mọi phụ thuộc, chuỗi gọi hàm và luồng thực thi, kết hợp với một Graph RAG Agent để khám phá mã nguồn.
- **[[Radar — Công nghệ Quản lý Ngữ cảnh và Bản đồ Tri thức cho AI (Context Engineering)|Semantica]]**: Được ví như "Palantir mã nguồn mở cho [[AI Agent]]", Semantica là hạ tầng đồ thị gốc giúp quản lý ngữ cảnh, xây dựng đồ thị tri thức (Knowledge Graph) và thực hiện suy luận nhân quả mà không cần LLM cho việc dựng đồ thị. Nó đảm bảo tính minh bạch, khả năng kiểm toán và truy vết nguồn gốc quyết định (provenance) cho các hệ thống AI trong các lĩnh vực yêu cầu tính tuân thủ cao như tài chính, ngân hàng.
- **Open Mercato**: Khung phát triển giải quyết điểm yếu của các trợ lý AI (như Cursor, Claude Code) khi chúng chỉ biết viết code chứ không biết cách tổ chức thư mục hay đưa ra quyết định kiến trúc nhất quán. Open Mercato cung cấp các quy ước kiến trúc sẵn có, các kỹ năng hợp tác với con người (code review, sửa lỗi) và các mô-đun CRM/ERP dựng sẵn để agent phát triển ứng dụng nhanh chóng.

---

## Nguồn (5)
- [[2026-08-08_radar_open-mercatoopen-mercato|open-mercato/open-mercato]] · [link](https://github.com/open-mercato/open-mercato)
- [[2026-08-08_radar_semantica-agisemantica|semantica-agi/semantica]] · [link](https://github.com/semantica-agi/semantica)
- [[2026-08-07_radar_tirth8205code-review-graph|tirth8205/code-review-graph]] · [link](https://github.com/tirth8205/code-review-graph)
- [[2026-08-07_radar_abhigyanpatwariGitNexus|abhigyanpatwari/GitNexus]] · [link](https://github.com/abhigyanpatwari/GitNexus)
- [[2026-08-06_radar_yvgudelean-ctx|yvgude/lean-ctx]] · [link](https://github.com/yvgude/lean-ctx)