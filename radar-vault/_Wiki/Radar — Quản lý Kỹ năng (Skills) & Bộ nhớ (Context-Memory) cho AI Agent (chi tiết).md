---
source_count: 9
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-09-19
---

# Quản lý Kỹ năng (Skills) & Bộ nhớ (Context-Memory) cho AI Agent — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Quản lý Kỹ năng (Skills) & Bộ nhớ (Context-Memory) cho AI Agent]] · 9 nguồn · 🗓 2026-09-19

## Tổng hợp đầy đủ

- **[[Radar — Quản lý Kỹ năng (Skills) & Bộ nhớ (Context-Memory) cho AI Agent|OpenViking]] (Volcengine)**: Cơ sở dữ liệu ngữ cảnh mã nguồn mở dành cho [[AI Agent]]. Thay vì truy vấn một kho lưu trữ vector dạng "hộp đen", OpenViking lưu trữ ký ức, tài nguyên và kỹ năng dưới dạng một hệ thống tệp ảo duy nhất thông qua giao thức `viking://`. Agent có thể duyệt ngữ cảnh bằng các lệnh quen thuộc như `ls`, `tree`, và `find`. Dữ liệu được xử lý thành 3 tầng (L0 tóm tắt, L1 tổng quan, L2 chi tiết) để tải theo nhu cầu nhằm tiết kiệm token.
- **[[Radar — Quản lý Kỹ năng (Skills) & Bộ nhớ (Context-Memory) cho AI Agent|OpenSpace]]**: Lớp quản lý kỹ năng độc lập cho các [[AI Agent]] (Claude Code, Codex, [[Radar — Trợ lý AI Cá nhân & Giao diện Web cho Agent|OpenClaw]], Hermes...). [[Radar — Quản lý Kỹ năng (Skills) & Bộ nhớ (Context-Memory) cho AI Agent|OpenSpace]] giúp quản lý toàn bộ vòng đời của kỹ năng bao gồm: Truy xuất (tìm kỹ năng phù hợp), Đánh giá (xác định hiệu quả dựa trên kết quả thực tế), Chia sẻ (chia sẻ quy trình làm việc thành công trong nhóm) và Tiến hóa (cải thiện kỹ năng sau mỗi lần chạy).
- **AAS Core (Agentic Awesome Skills)**: Lớp điều khiển cục bộ, hướng tới agent để khám phá danh mục, xác thực ngăn xếp và lập kế hoạch với hơn 1.987 kỹ năng có sẵn. AAS Core không tự xếp hạng hay đề xuất kỹ năng; thay vào đó, các agent như Codex hoặc Claude sẽ tự quét dự án và chọn ID kỹ năng chính xác, sau đó công cụ `compose_stack` sẽ xác thực lựa chọn này trong bộ nhớ.
- **AG Kit**: Bộ công cụ kỹ thuật agent hỗ trợ chính cho runtime Google Antigravity. Bộ công cụ thiết lập một không gian làm việc `.agents/` hoàn chỉnh bao gồm các quy tắc, kỹ năng, định tuyến chuyên gia (20 định nghĩa vai trò), nén ngữ cảnh bộ nhớ, cấu hình MCP và một cổng an toàn gốc (`PreToolUse`) để ngăn chặn các lệnh phá hoại như xóa hệ thống tệp gốc hoặc ghi đè đĩa thô.
- **Cangjie Skill**: Dự án sử dụng đường ống RIA-TV++ gồm 7 giai đoạn để trích xuất các phương pháp luận có thể chuyển giao và kiểm chứng từ sách, video dài, podcast, tài liệu thành các bộ công cụ kỹ năng AI (AI [[Radar — Tùy chỉnh và Mở rộng Khả năng AI|skills]]) có cấu trúc, giúp [[AI Agent]] có thể gọi trực tiếp trong các tình huống thực tế.
- **[[Radar — Quản lý Kỹ năng (Skills) & Bộ nhớ (Context-Memory) cho AI Agent|last30days-skill]]**: Một kỹ năng tìm kiếm do AI dẫn dắt, chấm điểm thông tin dựa trên lượt upvote (Reddit), lượt thích (X), lượt tương tác (YouTube, TikTok) và tỷ lệ cược bằng tiền thật (Polymarket). [[AI Agent]] đóng vai trò là trọng tài để tổng hợp các nguồn dữ liệu này thành một bản tóm tắt có căn cứ.
---
- **OpenViking (Volcengine)**: Cơ sở dữ liệu ngữ cảnh mã nguồn mở cho AI agent. Thay vì truy vấn một vector store dạng hộp đen, agent duyệt ngữ cảnh của chính nó bằng các lệnh quen thuộc như `ls`, `tree`, `find` thông qua giao thức `viking://`. Dữ liệu được chia làm 3 tầng: L0 (tóm tắt), L1 (tổng quan), L2 (chi tiết) để tải theo nhu cầu, giúp cắt giảm chi phí token.
- **OpenMetadata**: Nền tảng quản lý siêu dữ liệu và catalog dữ liệu, kết nối các tín hiệu chất lượng dữ liệu, lineage (nguồn gốc dữ liệu), quyền sở hữu, chính sách và hợp đồng dữ liệu thành một đồ thị tri thức siêu dữ liệu thống nhất. Cung cấp MCP server để [[AI Agent]] có được ngữ cảnh quản trị cần thiết.
- **LightRAG (HKUDS)**: Đề xuất giải pháp Retrieval-Augmented Generation đơn giản và nhanh chóng. Các tính năng mới (cập nhật đến giữa 2026) bao gồm nhận diện tiêu đề thông minh cho tài liệu Word, tích hợp RagAnything để trích xuất nội dung đa phương thức (qua MinerU/Docling), hỗ trợ 4 chiến lược chia nhỏ văn bản (Fix, Recursive, Vector, Paragraph) và cấu hình LLM theo vai trò cụ thể.

## Nguồn (9)
- [[2026-07-31_radar_kangarookingcangjie-skill|kangarooking/cangjie-skill]] · [link](https://github.com/kangarooking/cangjie-skill)
- [[2026-07-30_radar_volcengineOpenViking|volcengine/OpenViking]] · [link](https://github.com/volcengine/OpenViking)
- [[2026-07-30_radar_HKUDSOpenSpace|HKUDS/OpenSpace]] · [link](https://github.com/HKUDS/OpenSpace)
- [[2026-07-29_radar_sickn33agentic-awesome-skills|sickn33/agentic-awesome-skills]] · [link](https://github.com/sickn33/agentic-awesome-skills)
- [[2026-07-29_radar_vudovnag-kit|vudovn/ag-kit]] · [link](https://github.com/vudovn/ag-kit)
- [[2026-07-29_radar_mvanhornlast30days-skill|mvanhorn/last30days-skill]] · [link](https://github.com/mvanhorn/last30days-skill)
- [[2026-08-22_radar_open-metadataOpenMetadata|open-metadata/OpenMetadata]] · [link](https://github.com/open-metadata/OpenMetadata)
- [[2026-08-22_radar_volcengineOpenViking|volcengine/OpenViking]] · [link](https://github.com/volcengine/OpenViking)
- [[2026-08-21_radar_HKUDSLightRAG|HKUDS/LightRAG]] · [link](https://github.com/HKUDS/LightRAG)