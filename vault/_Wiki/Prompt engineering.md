---
aliases:
- Kỹ thuật prompt
- Context engineering
source_count: 3
sources:
- '[[Prompt_engineering|Wikipedia: Prompt engineering]]'
- 00_Inbox\Prompt_engineering.md
- '[[Prompt_engineering|Prompt engineering]]'
status: review
tags:
- type/concept
type: concept
updated: '2026-07-24'
summary: "Lĩnh vực thiết kế câu lệnh và quản lý hệ thống ngữ cảnh bao gồm system instructions, metadata, API tools để tối ưu hóa hiệu năng LLM."
---

# Prompt engineering

Context engineering mở rộng từ Prompt engineering để quản lý toàn bộ hệ thống ngữ cảnh, bao gồm system instructions, metadata, API tools và token nhằm tối ưu hóa hiệu năng của [[Large Language Model]].

## Kiến trúc Quản lý Ngữ cảnh
Trong hệ sinh thái phát triển ứng dụng thông minh hiện đại, Prompt engineering cung cấp phương pháp thiết kế câu lệnh đầu vào, trong khi **Context engineering** đảm nhiệm vai trò quản lý toàn bộ hạ tầng thông tin xung quanh. 

Cụ thể, context engineering quản lý các thành phần trọng yếu sau:
- **System instructions**: Các chỉ dẫn hệ thống định hình hành vi và tính cách của mô hình ([[Hồ sơ chủ nhân (persona)]]).
- **Metadata**: Các thông tin bổ trợ cấu trúc tri thức cho hệ thống [[Retrieval Augmented Generation]].
- **API tools**: Các công cụ ngoại vi tích hợp cho tác vụ gọi hàm và tự động hóa.
- **Tokens**: Quản lý hạn mức phân bổ token nhằm tránh hiện tượng tràn bộ đệm hoặc lãng phí chi phí tính toán trong [[Long-Context Language Model Inference]].

## Liên quan
- [[Thông số Thực nghiệm và Môi trường Huấn luyện Latent Context Compilation]]
- [[LLM Agents & Frameworks]]
- [[LLM Agent and Tool Integration in LCLM]]
- [[Hệ sinh thái Công cụ Quản lý Tri thức và Hỗ trợ Lập trình LLM]]
- [[LLM Wiki Context Window & Budget Control]]
- [[Hệ thống Ngữ cảnh, Truy vấn và Tiện ích Mở rộng trong LLM Wiki]]