---
source_count: 1
sources:
- '[[2026-06-20_gist_LLM_Wiki|2026-06-20 gist LLM Wiki]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
summary: "Cơ chế tự động hóa, kiểm tra chất lượng và xử lý các vấn đề như mâu thuẫn thông tin, trang mồ côi trong hệ thống LLM Wiki."
aliases: []
---

# Kiến trúc Tự động hóa và Kiểm tra Sức khỏe LLM Wiki

Cơ chế tự động hóa, kiểm tra chất lượng và các biến thể mã nguồn mở của hệ thống LLM Wiki.

## Tự động hóa Tác vụ và Kiểm tra Sức khỏe Hệ thống
Trong mô hình [[LLM Wiki Pattern by Andrej Karpathy|LLM-Wiki]] (Karpathy), [[LLM Agent]] đóng vai trò chủ đạo trong việc xây dựng các chi tiết chuyên sâu thông qua sự cộng tác tương tác với người dùng. Người dùng không trực tiếp viết hay duy trì wiki, mà [[Large Language Model|LLM]] sẽ thực hiện các chỉnh sửa dựa trên ngữ cảnh hội thoại. Để đảm bảo độ bền vững của cấu trúc, [[Large Language Model|LLM]] thực hiện các đợt kiểm tra sức khỏe định kỳ (*health-check*) nhằm phát hiện và xử lý:
- Các mâu thuẫn thông tin ([[Case 5 — Mâu thuẫn (thông tin trái nhau)]]).
- Các tuyên bố đã cũ hoặc lỗi thời ([[Case 6 — Supersede (claim cũ sai)]]).
- Các trang mồ côi (*orphan pages*), trang còn thiếu, thiếu liên kết chéo hoặc các khoảng trống dữ liệu (*data gaps*).

Khi người dùng thực hiện truy vấn đối với wiki, [[Large Language Model|LLM]] sẽ tự chủ động tìm kiếm các trang liên quan, đọc chúng và tổng hợp câu trả lời kèm theo các trích dẫn nguồn rõ ràng. Hình thức trả lời vô cùng linh hoạt tùy thuộc vào bản chất câu hỏi, bao gồm tệp markdown, bảng so sánh (Bảng markdown cho so sánh số liệu khi có nhiều biến thể model), bộ slide trình bày sử dụng định dạng [[Marp]], biểu đồ, hoặc canvas.

## Các Giải pháp Kỹ thuật và Biến thể Mã nguồn mở
Sự phát triển của hệ thống ghi nhận sự đóng góp từ cộng đồng thông qua nhiều triển khai mã nguồn mở và công cụ tích hợp:
- llmbase: Một phiên bản mã nguồn mở đi kèm giao diện React web UI hoàn chỉnh.
- samflipppy's .brain folder: Bộ tập tin markdown đóng vai trò là trí nhớ bền vững xuyên suốt các phiên làm việc, bao gồm các tệp như `index.md`, `architecture.md`, `decisions.md`, `changelog.md`, `deployment.md`, `firestore-schema.md`, và `pipeline.md` (lưu ý: thư mục này không được đưa vào [[Git Version Control for Wikis|Git]]).
- Các cơ chế dự phòng như chuỗi chuyển đổi mô hình (model fallback chains) tỏ ra cực kỳ hữu ích khi mô hình [[Large Language Model|LLM]] chính gặp sự cố quá thời gian (*timeout*) giữa chừng trong quá trình biên dịch. Cơ chế này phối hợp nhịp nhàng với các tác nhân tự động chạy ngầm (*autonomous worker*) để đảm bảo quá trình nạp liệu diễn ra liên tục.

Về mặt công cụ truy xuất và bổ trợ:
- [[Dataview]]: Plugin của [[Obsidian (software)|Obsidian]] cho phép thực hiện các truy vấn dựa trên trường frontmatter của trang. Tuy nhiên, plugin [[Bases plugin]] (first-party) cũng được đánh giá là một lựa chọn tối ưu cho việc truy vấn dữ liệu.
- [[qmd]]: Công cụ tìm kiếm cục bộ dành cho tệp markdown hỗ trợ [[Thuật toán — Hybrid Search|tìm kiếm lai]] ghép kết hợp [[Thuật toán — BM25]] và vector search đi kèm khả năng tái xếp hạng bằng [[Large Language Model|LLM]] hoàn toàn chạy trên thiết bị (*on-device*).

Một số thách thức kỹ thuật thực tế cũng được ghi nhận, chẳng hạn như việc các [[Large Language Model|LLM]] không thể đọc nguyên bản các tệp markdown chứa hình ảnh nội dòng trong một lần duyệt duy nhất (*one pass*). Đồng thời, trong một số cấu hình sử dụng Genkit schema enforcement, hệ thống phải chuyển đổi từ việc ép buộc cấu trúc sang phân tích cú pháp JSON thủ công do Gemini liên tục gặp lỗi khi xuất dữ liệu có cấu trúc.

## Liên quan
- [[LLM Wiki v2 và Các Mở rộng Nâng cao]]
- [[LLM-as-Judge Evaluation and Kripke Structure M]]
- [[Hệ thống Ngữ cảnh, Truy vấn và Tiện ích Mở rộng trong LLM Wiki]]
- [[LLM Wiki App (lucasastorian)]]
- [[LLM Wiki Pattern by Andrej Karpathy]]
- [[Kiến trúc ba lớp LLM Wiki]]
- [[LLM Wiki Pattern by Andrej Karpathy]]