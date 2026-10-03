---
type: note
source_count: 3
sources:
- 2026-06-20_GitHub_-_nashsullm_wiki_LLM_Wiki_is_a_cr
- 2026-06-21_httpsrawgithubusercontentcomnashsullm_wi
status: review
tags:
- type/note
updated: '2026-10-03'
summary: LLM Wiki App (nashsu) là ứng dụng desktop đa nền tảng sử dụng Tauri v2 để
  tự động hóa việc chuyển đổi tài liệu thô thành cơ sở tri thức liên kết.
aliases:
- nashsu/llm_wiki
---

# LLM Wiki App (nashsu)

Ứng dụng desktop đa nền tảng hiện thực hóa [[LLM Wiki Pattern by Andrej Karpathy]], tự động hóa biến đổi tài liệu thành [[Knowledge base|cơ sở tri thức]] liên kết chặt chẽ.

## Tổng quan và Trạng thái Dự án
LLM Wiki App (nashsu) (kho mã nguồn GitHub `nashsu/llm_wiki` tại `https://github.com/nashsu/llm_wiki.git`) là một ứng dụng desktop đa nền tảng giúp tự động hóa quá trình chuyển đổi các [[Raw sources|tài liệu thô]] thành một hệ thống [[Knowledge base|cơ sở tri thức]] có tổ chức và liên kết chẽ 1. Dự án này là một hiện thực hóa cụ thể từ [[LLM Wiki Pattern by Andrej Karpathy]] được mô tả trong tài liệu `llm-wiki.md` 8. 

Tính đến thời điểm ghi nhận, kho lưu trữ đã đạt được 12.2k stars, 1.5k forks, 51 watchers, tổng cộng 607 commits, và có 42 bản phát hành 2, 3, 70, 71. Phiên bản mới nhất là `v0.4.25` được phát hành vào ngày 18 tháng 6 năm 2026 72. Về mặt thành phần mã nguồn, TypeScript chiếm tỷ trọng lớn nhất với 81.2%, tiếp theo là Rust chiếm 13.8%, và JavaScript chiếm 4.4% 73, 74, 75. Dự án được cấp phép theo giấy phép GNU General Public License v3.0 68.

## Kiến trúc và Thành phần Kỹ thuật
Ứng dụng được xây dựng dựa trên Tauri v2 nhằm hỗ trợ nguyên bản trên các hệ điều hành macOS, Windows và Linux 52. Các gói cài đặt được phân phối dưới dạng file `.dmg` (hỗ trợ cả Apple Silicon và Intel) trên macOS, file `.msi` trên Windows, cùng định dạng `.deb` và `.AppImage` trên Linux 57, 58, 59. Quá trình biên dịch mã nguồn yêu cầu Node.js phiên bản 20 trở lên và Rust phiên bản 1.70 trở lên 54, 55, 60, 61.

Hệ thống tuân thủ cấu trúc ba lớp gồm [[Raw sources]] (tài liệu thô bất biến), [[Wiki layer (LLM Wiki)]] (các trang wiki do [[Large Language Model]] tạo ra), và một [[Schema (LLM Wiki)]] quy định các nguyên tắc hoạt động 12. Trong đó, tệp [[Purpose.md — Linh hồn của Wiki]] đóng vai trò định nghĩa các mục tiêu, câu hỏi trọng tâm, phạm vi nghiên cứu và luận điểm đang tiến hóa của wiki 16. [[LLM]] sẽ đọc tệp này trong mọi thao tác nạp tài liệu ([[Ingestion Process (LLM Wiki)]]) và truy vấn ([[Tool — Truy hồi (Search, Query, Ask)]]) để cung cấp ngữ cảnh bám sát mục tiêu 13, 17.

Giao diện người dùng (User Interface) thiết kế theo mô hình ba cột, bao gồm Knowledge Tree, giao diện Chatbot hoặc cửa sổ trò chuyện, và bảng xem trước (Preview panel) 15.

## Quy trình Nạp tài liệu và Xử lý Ngữ cảnh
Quá trình nạp tài liệu ([[Ingestion Process (LLM Wiki)]]) áp dụng phương pháp tư duy chuỗi hai bước (Two-Step [[Chain-of-Thought]] [[Tool — Ingest & WiCER|Ingest]]), trong đó [[LLM]] tiến hành phân tích tài liệu trước khi tạo ra các trang wiki có kèm theo khả năng truy xuất nguồn gốc (source traceability) 14, 18. Để tối ưu hiệu suất, hệ thống sử dụng SHA256 incremental cache nhằm băm nội dung tệp nguồn và tự động bỏ qua các tệp không thay đổi trong quá trình nạp 19. Hàng đợi nạp tài liệu bền vững (Persistent ingest queue) có cơ chế tự động thử lại các tác vụ thất bại tối đa 3 lần 20, cùng với thời gian chờ giới hạn (Timeout) định mức ở mức 15 phút để tránh việc các thao tác nạp dài bị lỗi sớm 53.

Đối với các định dạng tài liệu phức tạp chứa bảng, công thức và bố cục dày đặc như PDF, ứng dụng tích hợp tùy chọn MinerU cloud parsing 10. Phản hồi từ [[LLM]] được tạo ra theo cấu hình ngôn ngữ của người dùng, cụ thể hỗ trợ tiếng Anh hoặc tiếng Trung 21.

## Hệ thống Tìm kiếm, Đồ thị Tri thức và API
Hệ thống tích hợp tìm kiếm văn bản có phân tách token (Tokenized Search), hỗ trợ tách từ bằng CJK bigram cho văn bản tiếng Trung, kết hợp với điểm thưởng +10 cho khớp tiêu đề (Title match) 34, 35. [[Semantic Search|Tìm kiếm ngữ nghĩa]] vector (Vector Search) được lưu trữ qua LanceDB sử dụng backend viết bằng ngôn ngữ Rust để tối ưu tốc độ truy xuất, đồng thời tương thích với bất kỳ endpoint nào tuân thủ chuẩn OpenAI 6, 36.

Khả năng trực quan hóa [[Knowledge Graph|đồ thị tri thức]] (Graph Visualization) vận hành thông qua các thư viện `sigma.js`, `graphology`, và [[Bản đồ — Thuật toán & Kỹ thuật (toàn bộ)|thuật toán]] bố cục `ForceAtlas2` 26. Kích thước của các node trong đồ thị được co giãn theo căn bậc hai của số lượng liên kết (Node sizes) 27. Hệ thống quản lý thông qua Local HTTP API và MCP server tích hợp, chạy trên cổng `127.0.0.1:19828` được bảo vệ bằng mã thông báo bảo mật (Token-protected) 7, 63. API này cung cấp endpoint kiểm tra trạng thái tại `GET /api/v1/health` không yêu cầu xác thực 64, và endpoint tìm kiếm hỗn hợp tại `POST /api/v1/projects/{id}/search` trả về các tham số `tokenHits` và `vectorScore` 65. Ngoài ra, gói mở rộng trình duyệt Chrome Extension xây dựng trên nền tảng Manifest V3 giao tiếp với ứng dụng qua cổng `19827`, đi kèm công cụ theo dõi đoạn cắt (Clip watcher) quét tài liệu mới mỗi 3 giây 46, 47, 48.

## Liên quan
- [[LLM Wiki Compiler]]
- [[Công cụ và Thực thi LLM Wiki]]
- [[LLM Wiki App (lucasastorian)]]
- [[Deno Desktop]] — cách khác đóng gói ứng dụng web thành app desktop (thay cho Tauri v2)