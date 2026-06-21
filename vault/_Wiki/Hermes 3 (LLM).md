---
source_count: 2
sources:
- https://arxiv.org/abs/hermes3
- https://nousresearch.com/hermes3
status: unverified
tags:
- type/note
type: note
updated: '2026-06-20'
---

# Hermes 3 (LLM)

> [!warning] Chưa kiểm chứng (D1 hygiene 2026-06-21)
> Nguồn ngoài KHÔNG có bản capture (vd `hermes-agent.org`, `arxiv.org/abs/hermes3` — URL bịa). Đã xác minh qua web 2026-06-21: Hermes 4 (8/2025) & Hermes Agent (2/2026) là THẬT (xem capture mới trong 00_Inbox), nhưng chi tiết script cài / '40 tools' CHƯA kiểm chứng.


**Hermes 3** là dòng mô hình ngôn ngữ lớn (LLM) tổng quát được phát triển bởi [[AI Hermes (Nous Research)]]. Nó được xây dựng bằng cách tinh chỉnh (fine-tune) dựa trên kiến trúc nền tảng Llama 3.1 của Meta, với các phiên bản kích thước 8B, 70B và 405B tham số.

## Điểm mạnh cốt lõi
Khác với các mô hình "an toàn và máy móc" của các tập đoàn lớn, Hermes 3 được thiết kế để trở thành một mô hình linh hoạt, đậm chất con người:
- **Roleplaying (Đóng vai):** Khả năng nhập vai xuất sắc, có thể mô phỏng tính cách, giọng điệu của bất kỳ nhân vật nào một cách tự nhiên.
- **Function-Calling (Gọi hàm):** Rất giỏi trong việc sử dụng công cụ (Tools), biến nó thành bộ não hoàn hảo để nhúng vào các hệ thống Agent.
- **Dữ liệu tổng hợp:** Tương tự như [[OpenHermes (Dataset)]], mô hình này được huấn luyện chủ yếu bằng dữ liệu tổng hợp (Synthetic data) chất lượng siêu cao.
- **Ngữ cảnh dài hạn:** Khả năng ghi nhớ và lập luận vượt trội so với các thế hệ trước.

Hermes 3 đóng vai trò là "bộ não" (backend engine) cung cấp sức mạnh tư duy cho dự án AI tự trị [[Hermes Agent]].