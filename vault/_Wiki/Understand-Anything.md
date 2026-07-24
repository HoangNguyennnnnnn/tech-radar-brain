---
source_count: 1
sources:
- '[[2026-06-20_GitHub_-_Egonex-AIUnderstand-Anything_Gr|2026-06-20 GitHub - Egonex-AIUnderstand-Anything
  Gr]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
---

# Understand-Anything

Understand-Anything là một plugin và công cụ mã nguồn mở được phát triển bởi [[Egonex]] (tạo ra ban đầu bởi *Lum1104*), hỗ trợ biến bất kỳ mã nguồn, [[Knowledge base|cơ sở tri thức]] hoặc tài liệu nào thành một [[Knowledge Graph]] tương tác. Công cụ này giúp người dùng dễ dàng khám phá, tìm kiếm và đặt câu hỏi về cấu trúc dự án mà không cần phải đọc mã nguồn một cách mù quáng.

## Các tính năng chính

- **Khám phá đồ thị cấu trúc (Structural Graph):** Điều hướng mã nguồn dưới dạng [[Knowledge Graph|đồ thị tri thức]] tương tác với các node đại diện cho file, hàm, class.
- **Hiểu logic nghiệp vụ (Domain View):** Chuyển đổi góc nhìn sang quy trình kinh doanh thực tế (các domain, luồng và bước thực hiện).
- **Phân tích [[Knowledge base|cơ sở tri thức]] Karpathy-pattern LLM Wiki:** Sử dụng lệnh `/understand-knowledge` để trỏ tới một wiki dạng Karpathy-pattern (như [[LLM Wiki Pattern by Andrej Karpathy]]) nhằm tạo ra [[Knowledge Graph|đồ thị tri thức]] [[Community structure|phân cụm cộng đồng]] (community clustering). Bộ phân tích xác định cú pháp trích xuất wikilink từ `index.md`, trong khi các [[AI Agent]] khám phá mối quan hệ ẩn, trích xuất entity và đánh giá claim.
- **Guided Tours:** Tự động tạo hướng dẫn bước đi qua kiến trúc theo thứ tự phụ thuộc.
- **Fuzzy & [[Semantic Search]]:** Tìm kiếm thông tin qua từ khóa hoặc ý nghĩa ngữ nghĩa (`[[Semantic Search]]`).
- **Diff Impact Analysis:** Phân tích tác động lan truyền (ripple effects) trước khi commit code.
- **Persona-Adaptive UI:** Tự động điều chỉnh mức độ chi tiết theo người dùng (junior dev, PM, power user).
- **Layer Visualization:** Tự động nhóm theo lớp kiến trúc (API, Service, Data, UI, Utility).

## Các lệnh cốt lõi

- `/understand`: Quét dự án qua pipeline đa agent và xây dựng [[Knowledge Graph|đồ thị tri thức]] lưu tại `.understand-anything/knowledge-graph.json`. Hỗ trợ chạy tăng cường (incremental) mặc định và tham số `--language` để bản địa hóa (hỗ trợ `en`, `zh`, `zh-TW`, `ja`, `ko`, `ru`).
- `/understand-dashboard`: Mở bảng điều khiển web tương tác trực quan.
- `/understand-chat`: Hỏi đáp về mã nguồn (ví dụ: luồng thanh toán hoạt động thế nào).
- `/understand-diff`: Phân tích tác động của các thay đổi hiện tại.
- `/understand-explain`: Đi sâu vào một file hoặc hàm cụ thể.
- `/understand-onboard`: Tạo hướng dẫn hội nhập cho thành viên mới trong nhóm.
- `/understand-domain`: Trích xuất tri thức miền nghiệp vụ.
- `/understand-knowledge`: Phân tích [[LLM Wiki Pattern by Andrej Karpathy]].

## Khả năng tương thích nền tảng
Understand-Anything hỗ trợ đa nền tảng AI coding và IDE như Claude Code, Cursor, VS Code + GitHub Copilot, Codex, [[Gemini CLI]], [[AI Hermes (Nous Research)|Hermes]], Cline, Kiro, v.v., thông qua cơ chế cài đặt plugin native hoặc script tự động (`install.sh`, `install.ps1`).

---
Liên kết liên quan: [[Knowledge Graph]], [[LLM Wiki Pattern by Andrej Karpathy]], [[AI Agent]], [[Semantic Search]]