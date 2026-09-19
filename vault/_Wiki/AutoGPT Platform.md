---
source_count: 1
sources:
- '[[2026-06-20_GitHub_-_Significant-GravitasAutoGPT_Aut|2026-06-20 GitHub - Significant-GravitasAutoGPT
  Aut]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-26'
summary: "Nền tảng low-code hỗ trợ xây dựng, quản lý và vận hành các AI agent tự trị thông qua hệ thống Forge và các khối hành động."
aliases: ["Nền tảng AutoGPT"]
---

# AutoGPT Platform

Nền tảng xây dựng và quản lý các agent tự trị thông qua giao diện low-code, [[Forge]], và các tiêu chuẩn tương thích [[AI Agent]].

AutoGPT Platform là hệ thống cốt lõi cung cấp môi trường phát triển và thực thi cho các [[AI Agent]], tích hợp chặt chẽ với [[Forge]] và [[AutoGPT System Requirements]].

## Kiến trúc và Giao diện Xây dựng Agent

AutoGPT Platform cung cấp **Agent Builder**, một giao diện low-code cho phép người dùng thiết kế và cấu hình [[AI Agent]] một cách trực quan. Trong hệ thống **Workflow Management**, người dùng xây dựng các agent bằng cách kết nối các khối (blocks), trong đó mỗi khối thực hiện một hành động đơn lẻ (single action). 

Để duy trì hoạt động liên tục, **[[AutoGPT]] Server** cho phép các agent được kích hoạt tự động bởi các nguồn bên ngoài (external sources) và vận hành xuyên suốt. Các ví dụ điển hình về ứng dụng agent bao gồm:
- Agent tự động nhận diện các chủ đề đang thịnh hành trên Reddit để tạo ra các video ngắn.
- Agent tự động phiên mã các video YouTube nhằm xác định những câu trích dẫn có sức ảnh hưởng lớn và xuất bản chúng lên mạng xã hội.

## Tiêu chuẩn Tương thích và Đánh giá Hiệu suất

Để đảm bảo tính tương thích liền mạch giữa các hệ sinh thái [[AI Agent]], [[AutoGPT]] áp dụng tiêu chuẩn **Agent Protocol** được thiết lập bởi AI Engineer Foundation. Ngoài ra, công cụ **agbenchmark** được tích hợp sẵn trên PyPI nhằm thực hiện các đánh giá hiệu suất khách quan (objective performance evaluations) cho các agent được tạo ra.

## Bản quyền và Phân phối Mã nguồn

Mã nguồn của [[AutoGPT]] phân bố dưới các hình thức pháp lý khác nhau:
- Toàn bộ mã nguồn và nội dung nằm trong thư mục `autogpt_platform` tuân theo giấy phép **Polyform Shield License**.
- Các phần còn lại của kho lưu trữ [[AutoGPT]] ngoài thư mục `autogpt_platform` được cấp phép theo **MIT License**.
- Thư viện **GravitasML**, được phát triển riêng cho AutoGPT Platform, cũng được phát hành dưới **MIT License**.

---

## Liên quan
- [[Antigravity]]
- [[Sakana Fugu]]
- [[Orca (ADE)]]
- [[Claude Code]]
- [[LLM Agents & Frameworks]]
- [[AutoGPT (GitHub Stats and Installation)]]