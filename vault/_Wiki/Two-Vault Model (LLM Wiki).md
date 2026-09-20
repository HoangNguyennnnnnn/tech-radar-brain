---
source_count: 0
sources: []
status: review
tags:
- type/note
type: note
updated: '2026-07-24'
summary: "Two-Vault Model là kiến trúc tách biệt Machine-Compiled Vault và Human-Curated Vault để tránh việc AI ghi đè lên các phân tích sâu sắc của con người."
aliases: []
---

# Two-Vault Model (LLM Wiki)

**Two-Vault Model** (Mô hình Hai Hầm chứa) hay còn gọi là **Separation of Concerns**, là một giải pháp thiết kế kiến trúc nâng cao dành cho [[LLM Wiki Pattern by Andrej Karpathy]]. Mô hình này được đề xuất để giải quyết một rủi ro lớn: Sự hủy hoại tri thức do AI biên dịch đè lên suy nghĩ của con người.

## Vấn đề của mô hình một Vault
Trong các hệ thống [[Wiki Compiler]] thông thường, AI đóng vai trò như một "nhà biên dịch", liên tục ghi đè và cập nhật các file Markdown trong thư mục `wiki/`. 
Tuy nhiên, nếu người dùng tự tay viết một bài phân tích sâu sắc (human-curated insight) vào chính thư mục này, trong lần chạy `wiki_compile` tiếp theo, AI có thể vô tình xóa bỏ những suy nghĩ cá nhân đó và thay thế bằng văn bản tóm tắt trung lập của nó.

## Giải pháp Hai Hầm chứa
Kiến trúc Second Brain tách biệt vật lý kho tri thức thành hai "Vault" (hoặc hai nhánh thư mục không can thiệp nhau):

1. **Machine-Compiled Vault:** 
   - Khu vực "sân chơi" của AI. 
   - Chứa kết quả biên dịch từ các [[Raw sources|tài liệu thô]] ([[Raw sources]]). 
   - AI có toàn quyền Thêm/Sửa/Xóa tại đây. Con người chỉ đóng vai trò người đọc (read-only).

2. **Human-Curated Vault:**
   - Khu vực thiêng liêng của con người.
   - Nơi chứa các ghi chú cá nhân, bài luận, ý tưởng độc đáo, góc nhìn mang tính chủ quan.
   - Khi chạy quá trình biên dịch hoặc [[Semantic Search]], AI được cấp quyền **đọc** Vault này để lấy ngữ cảnh (context), nhưng **tuyệt đối không được cấp quyền ghi**.

Thông qua mô hình này, hệ thống sẽ bảo vệ được sự sáng tạo của con người, đồng thời vẫn tận dụng được tốc độ biên dịch khối lượng kiến thức khổng lồ của AI.

## Liên quan
- [[WiCER (Wiki-memory Compile, Evaluate, Refine)]]
- [[Kiến trúc ba lớp LLM Wiki]]
- [[VaultFS]]
- [[Personal Knowledge Management]]
- [[Wiki Compiler App (zhangpelf)]]
- [[Large Language Model]]
- [[KV Cache]]
- [[Hermes 3 (LLM)]]