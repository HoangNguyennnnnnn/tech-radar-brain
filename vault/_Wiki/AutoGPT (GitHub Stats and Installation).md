---
source_count: 1
sources:
- '[[2026-06-20_GitHub_-_Significant-GravitasAutoGPT_Aut|2026-06-20 GitHub - Significant-GravitasAutoGPT
  Aut]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
summary: "Phân tích thống kê kho lưu trữ GitHub, phân bố ngôn ngữ và hướng dẫn cài đặt cho dự án mã nguồn mở AutoGPT."
aliases: []
---

# AutoGPT (GitHub Stats and Installation)

Thống kê kho lưu trữ GitHub, phân bố ngôn ngữ lập trình, tập lệnh cài đặt và công cụ dòng lệnh CLI của [[AutoGPT]].

Kho lưu trữ mã nguồn mở [[AutoGPT]] trên GitHub (phát triển bởi Significant-Gravitas) đạt được mức độ quan tâm lớn từ cộng đồng lập trình viên toàn cầu.

## Thống kê Kho lưu trữ GitHub

Các số liệu thống kê ghi nhận từ mã nguồn của [[AutoGPT]] bao gồm:
- **Stars**: 185.000 lượt sao trên GitHub.
- **Forks**: 46.100 lượt rẽ nhánh.
- **Commits**: 8.719 lần cam kết mã nguồn.
- **Watchers**: 1.500 người theo dõi.
- **Releases**: Tổng cộng 108 bản phát hành. Bản phát hành gần nhất là `autogpt-platform-beta-v0.6.64` được công bố vào ngày 18 tháng 6 năm 2026.

## Phân bố Ngôn ngữ Lập trình

Mã nguồn trong kho lưu trữ được chia theo các ngôn ngữ chủ đạo:
- **Python**: Chiếm **68.9%** tổng mã nguồn, là ngôn ngữ thống trị kho lưu trữ.
- **TypeScript**: Chiếm **29.5%** tổng mã nguồn của dự án.

## Tập lệnh Cài đặt và Công cụ CLI

Việc thiết lập môi trường cho [[AutoGPT]] trên các hệ điều hành được thực hiện thông qua các tập lệnh tự động hóa:
- **macOS / Linux**: Sử dụng lệnh cài đặt:
  \[ \text{curl -fsSL https://setup.agpt.co/install.sh -o install.sh \&\& bash install.sh} \]
- **Windows**: Sử dụng lệnh PowerShell:
  \[ \text{powershell -c 'iwr https://setup.agpt.co/install.bat -o install.bat; ./install.bat'} \]

Tại thư mục gốc của kho lưu trữ, một công cụ dòng lệnh (**CLI**) được tích hợp sẵn và có thể được thực thi thông qua lệnh `./run`. [[Forge]] cũng được cung cấp như một bộ công cụ hỗ trợ xử lý mã nguồn khung (boilerplate code), giúp đơn giản hóa quá trình kiến tạo các ứng dụng agent.

## Liên quan
- [[Orca (ADE)]]
- [[LLM Wiki App (lucasastorian)]]
- [[Open-Source LLM Wiki Implementations and Guides]]
- [[Git Version Control for Wikis]]
- [[AutoGPT Platform]]
- [[AutoGPT System Requirements]]