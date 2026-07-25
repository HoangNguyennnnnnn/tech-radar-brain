---
source_count: 1
sources:
- '[[2026-06-20_gist_LLM_Wiki|2026-06-20 gist LLM Wiki]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
---

# LLM Wiki và Hệ thống Tri thức Cá nhân

type: concept
summary: Hệ thống [[Personal Knowledge Management|quản lý tri thức cá nhân]] dựa trên [[Large Language Model]] và cấu trúc [[Obsidian (software)]] markdown tích lũy.

## Tổng quan và Triết lý Vận hành
Mô hình [[LLM Wiki Pattern by Andrej Karpathy|LLM-Wiki]] (Karpathy) tận dụng khả năng của [[Large Language Model]] để xây dựng và duy trì [[Personal Knowledge Management|các cơ sở tri thức cá nhân]] một cách tự động và liên tục. Khác với phương pháp [[Retrieval-Augmented Generation]] truyền thống vốn dựa trên việc tải lên tệp, truy xuất đoạn văn bản tại thời điểm truy vấn ([[qmd]]) và sinh câu trả lời, [[LLM Wiki Pattern by Andrej Karpathy|LLM-Wiki]] (Karpathy) chuyển hóa tri thức thành một wiki có cấu trúc gồm các tệp markdown liên kết chéo.

Hệ thống này mang tính chất tích lũy bền vững, được ví như sự kế thừa tư tưởng từ [[Vannevar Bush's Memex]] xuất bản vào năm 1945 — một kho lưu trữ tri thức cá nhân được tuyển chọn với các đường dẫn liên kết (associative trails) giữa các tài liệu. Toàn bộ wiki thực chất là một kho lưu trữ [[Git Version Control for Wikis|Git]] chứa các tệp markdown files. Trong hệ sinh thái này, [[Raw sources|các nguồn thô]] đóng vai trò bất biến (immutable), chỉ được [[Large Language Model|LLM]] đọc chứ không bao giờ bị chỉnh sửa trực tiếp. Thay vào đó, [[Large Language Model|LLM]] nắm giữ hoàn toàn [[Wiki layer (LLM Wiki)]], chịu trách nhiệm tự động tạo lập, cập nhật trang và duy trì [[Purpose.md — Linh hồn của Wiki]].

## Quy trình Nạp liệu và Cấu trúc Hệ thống
Khi tiếp nhận một nguồn dữ liệu mới (chẳng hạn như các luồng tin từ Slack, bản ghi cuộc họp, tài liệu dự án hoặc cuộc gọi với khách hàng), [[Large Language Model|LLM]] sẽ tiến hành xử lý qua một chuỗi các bước chuẩn hóa:
1. Đọc hiểu nguồn dữ liệu mới và thảo luận về các điểm cốt lõi với người dùng.
2. Viết một trang tóm tắt nội dung mới.
3. Cập nhật trang index.md.
4. Cập nhật các trang thực thể ([[Named entity recognition]]) và khái niệm có liên quan.
5. Ghi thêm một dòng mục mới vào log.md.

Trong quá trình này, một nguồn thông tin đơn lẻ thường có sức ảnh hưởng chạm tới từ 10 đến 15 wiki pages. Hệ thống tuân thủ theo [[Schema (LLM Wiki)]] — tài liệu định hướng cách thức tổ chức cấu trúc wiki và các quy ước cần tuân thủ. Tài liệu này có thể được mô tả chi tiết thông qua [[CLAUDE]] ([[CLAUDE.md]]) nhằm định hướng cách [[AI Agent]] kiến tạo tri thức mới.

## Quản lý Thư mục và Công cụ Hỗ trợ
Việc vận hành wiki kết hợp chặt chẽ với các công cụ hiển thị và quản lý tập tin thực tế:
- [[Obsidian (software)]] cho phép duyệt kết quả wiki theo thời gian thực, trong đó [[Obsidian (software)|Obsidian]]'s graph view là phương pháp trực quan nhất để quan sát hình thù và độ liên kết của wiki.
- [[Obsidian Web Clipper]] hỗ trợ chuyển đổi các bài báo trên web thành định dạng markdown.
- Trong cấu hình [[Obsidian (software)|Obsidian]], đường dẫn thư mục đính kèm được cố định thông qua cài đặt *Files and links* (ví dụ: `raw/assets/`), đồng thời tính năng tải tệp đính kèm được gán phím tắt (Ctrl+Shift+D) tại *Hotkeys*.

Bên cạnh đó, các tệp quản lý cốt lõi gồm có:
- index.md: Mang tính định hướng nội dung, đóng vai trò là mục lục tổng hợp mọi thành phần trong wiki, được [[Large Language Model|LLM]] cập nhật sau mỗi lần nạp liệu. Cấu trúc này hoạt động hiệu quả ở quy mô vừa phải (khoảng 100 nguồn, hàng trăm trang) và loại bỏ sự phụ thuộc vào hạ tầng RAG dựa trên embedding.
- log.md: Mang tính chất niên đại, là nhật ký chỉ ghi nối (append-only) ghi nhận sự kiện diễn ra và thời gian. Khi định dạng tiền tố mỗi dòng trong nhật ký được giữ đồng nhất, tệp log có thể dễ dàng phân tích bằng [[Unix tools]] thông qua các lệnh như `grep "^## \[" log.md | tail -5` để lấy ra 5 mục gần nhất.

## Liên quan
- [[Zettelkasten]]
- [[Hướng dẫn xây dựng LLM Wiki theo Andrej Karpathy]]
- [[Claude Routines và Quy trình Tự động hóa tri thức]]
- [[Công cụ và Thực thi LLM Wiki]]
- [[LLM Wiki Pattern by Andrej Karpathy]]
- [[Kiến trúc Tự động hóa và Kiểm tra Sức khỏe LLM Wiki]]