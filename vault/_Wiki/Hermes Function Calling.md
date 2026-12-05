---
type: concept
tags:
- type/concept
sources:
- 2026-09-23_arxiv_240811857_Hermes_3_Technical_Report
updated: '2026-12-06'
status: draft
source_count: 1
summary: "Hệ thống định nghĩa cấu trúc thẻ XML để thực hiện gọi hàm và tương tác công cụ trong Hermes 3."
aliases: ["Gọi hàm Hermes"]
---

# Hermes Function Calling

Hệ thống định nghĩa cấu trúc thẻ để thực hiện gọi hàm và tương tác công cụ trong [[Hermes 3 (LLM)]].

## Cấu trúc và Định dạng

[[Hermes 3 (LLM)]] áp dụng chuẩn Hermes Function Calling để quản lý việc tương tác với các công cụ bên ngoài. Quy trình này được chuẩn hóa thông qua việc sử dụng các thẻ XML đặc thù để phân tách vai trò của dữ liệu:

- `<tools>`: Thẻ dùng để chứa các định nghĩa công cụ (tool definitions).
- `<tool_call>`: Thẻ dùng để thực hiện lời gọi công cụ (tool call).
- `<tool_response>`: Thẻ dùng để chứa nội dung đáp ứng từ công cụ (tool response).

## Liên quan
- [[Huấn luyện và Quy trình Đào tạo Hermes 3]]