---
type: entity
aliases:
- Hermes 3
- Hermes-3
- Nous Hermes 3
- Hermes-3-Llama-3.1
source_count: 3
sources:
- 2026-06-21_httpsrawgithubusercontentcomnousresearch
- 2026-09-23_NousResearchHermes-3-Llama-31-405B_Huggi
- 2026-09-23_arxiv_240811857_Hermes_3_Technical_Report
status: review
summary: Dòng LLM tổng quát của Nous Research, fine-tune trên Llama 3.1 (8B/70B/405B),
  ít kiểm duyệt.
tags:
- type/entity
updated: '2026-12-06'
---

# Hermes 3 (LLM)

**Hermes 3** là dòng [[Large Language Model|LLM]] tổng quát của [[AI Hermes (Nous Research)]], fine-tune trên **Llama
3.1** (8B/70B/405B); nổi tiếng roleplay + tư duy logic, ít kiểm duyệt.

> [!info] Đã có thế hệ mới
> **[[AI Hermes (Nous Research)|Hermes]] 4** (8/2025) là thế hệ MỚI HƠN: thêm hybrid reasoning (`<think>`), bản 4.3 train qua
> mạng phi tập trung Psyche. Hermes 3 vẫn dùng được nhưng không còn là bản mạnh nhất.

Xem hệ sinh thái: [[Hermes Agent]] · [[OpenHermes (Dataset)]].

## Liên quan
- [[OpenHermes-2.5 Dataset và Cấu trúc Dữ liệu Tổng quan]]
- [[Hermes 3 (LLM) — Bảng số liệu (nguồn)]]
- [[Cài đặt và Triển khai Hermes Agent]]
- [[Phân tích Bài toán và Dữ liệu Định lượng trong OpenHermes-2.5]]
- [[OpenClaw Migration]]
- [[Hermes Agent Commands]]
- [[Llama 3.1 8B]]
- [[Two-Vault Model (LLM Wiki)]]
- [[LLM Wiki App (lucasastorian)]]

## Cập nhật [2026-12-06]

**Hermes 3 (LLM)** là một dòng [[Large Language Model]] (LLM) mã nguồn mở tiên tiến, được thiết kế như một mô hình hướng dẫn (instruction-following) và sử dụng công cụ với độ trung lập cao, kết hợp khả năng suy luận mạnh mẽ và tính sáng tạo vượt trội.

## Tổng quan và Kiến trúc
Hermes 3 (LLM) được phát triển bởi [[AI Hermes (Nous Research)]] thông qua quá trình fine-tune từ các mô hình nền tảng thuộc dòng Llama 3.1, bao gồm [[Llama 3.1 8B]], 70B và 405B. Mô hình tận dụng toàn diện cửa sổ ngữ cảnh (context window) lên đến $128K$ token được cung cấp bởi kiến trúc Llama 3.1, cho phép xử lý các tài liệu dài và duy trì hội thoại phức tạp.

Hệ thống được tối ưu hóa để đạt hiệu suất cao nhất trong phân khúc các mô hình trọng số mở (open-weight models). Đặc biệt, phiên bản lớn nhất là [[Hermes 3 405B]] đã thiết lập các tiêu chuẩn mới khi đạt hiệu suất tốt nhất trên nhiều bộ chuẩn (benchmarks) công khai so với các đối thủ cùng loại.

## Các biến thể và Thông số kỹ thuật
Dòng mô hình này được phát hành với ba quy mô chính nhằm đáp ứng các nhu cầu triển khai khác nhau:

| Biến thể | Mô hình nền tảng | Cửa sổ ngữ cảnh | Đặc tính hiệu suất |
| :--- | :--- | :--- | :--- |
| [[Hermes 3 8B]] | [[Llama 3.1 8B]] | $128,000$ tokens | Linh hoạt, phù hợp cho ứng dụng biên và cá nhân. |
| [[Hermes 3 70B]] | Llama 3.1 70B | $128,000$ tokens | Cân bằng tối ưu giữa khả năng suy luận và chi phí vận hành. |
| [[Hermes 3 405B]] | Llama 3.1 405B | $128,000$ tokens | Đỉnh cao về hiệu suất trong số các mô hình trọng số mở. |

Chi tiết về các kết quả đo lường có thể tham khảo tại [[Hermes 3 (LLM) — Bảng số liệu (nguồn)]].

## Khả năng nâng cao và Quy trình suy luận
Hermes 3 (LLM) tích hợp một loạt các kỹ năng bổ trợ giúp tăng cường tính minh bạch và cấu trúc của dữ liệu đầu ra:
- **Cấu trúc hóa đầu ra**: Sử dụng các thẻ XML để định dạng kết quả, hỗ trợ tạo biểu đồ Mermaid và lập kế hoạch có nhãn bước (step-labeled planning).
- **Cơ chế tư duy**: Tích hợp scratchpads (nháp), monologue nội bộ (internal monologue) và các mô hình thưởng (reward models) để đánh giá chất lượng phản hồi.
- **Trích dẫn nguồn**: Trong các tác vụ [[Information retrieval|truy xuất thông tin]], mô hình được huấn luyện đặc biệt để trích dẫn nguồn thông qua thẻ `<co>`, giúp giảm thiểu [[Hallucination (LLM)]].

## Hệ thống Token đặc biệt
Để điều khiển quy trình suy luận và thực thi tác vụ một cách chính xác, Hermes 3 (LLM) sử dụng một tập hợp các token đặc biệt được nhúng sâu vào quá trình [[Huấn luyện và Quy trình Đào tạo Hermes 3]]:

- `<SCRATCHPAD>`: Không gian nháp để xử lý logic trung gian.
- `<REASONING>`: Kích hoạt luồng suy luận logic.
- `<INNER_MONOLOGUE>`: Ghi lại quá trình tự đối thoại nội bộ của mô hình.
- `<PLAN>`: Xây dựng lộ trình giải quyết vấn đề.
- `<EXECUTION>`: Thực thi các bước trong kế hoạch hoặc gọi công cụ.
- `<REFLECTION>`: Tự đánh giá và điều chỉnh hướng giải quyết.
- `<THINKING>`: Biểu thị trạng thái đang xử lý tư duy sâu.
- `<SOLUTION>`: Đưa ra kết quả cuối cùng cho bài toán.
- `<EXPLANATION>`: Cung cấp diễn giải chi tiết cho câu trả lời.
- `<UNIT_TEST>`: Kiểm tra tính đúng đắn của mã nguồn hoặc logic đã tạo.

Sự kết hợp giữa các token này và khả năng [[Hermes Function Calling]] biến Hermes 3 thành một [[AI Agent]] mạnh mẽ, có khả năng tự vận hành trong các hệ thống phức tạp.