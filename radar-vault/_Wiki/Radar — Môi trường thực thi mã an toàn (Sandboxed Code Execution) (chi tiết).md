---
source_count: 2
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-09-11
---

# Môi trường thực thi mã an toàn (Sandboxed Code Execution) — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Môi trường thực thi mã an toàn (Sandboxed Code Execution)]] · 2 nguồn · 🗓 2026-09-11

## Tổng hợp đầy đủ

Dưới đây là bản cập nhật thông tin đã được tích hợp đầy đủ và tối ưu theo yêu cầu:

*   **Mục tiêu và vai trò của [[Radar — Môi trường thực thi mã an toàn (Sandboxed Code Execution)|MXC]] ([[Radar — Môi trường thực thi mã an toàn (Sandboxed Code Execution)|Microsoft eXecution Container]])**: 
    *   Giải quyết bài toán thực thi an toàn các đoạn mã do AI tạo ra hoặc các công cụ/plugin của bên thứ ba mà không gây nguy hại cho hệ thống máy chủ hoặc máy khách.
    *   Đây là một giải pháp bảo mật quan trọng trong kỷ nguyên AI Agent, khi các tác nhân AI thường xuyên phải tự động viết và thực thi mã nguồn trực tiếp. 
    *   MXC cung cấp một lớp trừu tượng hóa nhất quán trên cả Windows, Linux và macOS.
*   **Cơ chế hoạt động và các backend cô lập hỗ trợ**: 
    *   MXC sẽ tự động lựa chọn backend cô lập phù hợp nhất với hệ điều hành hiện tại để cô lập hoàn toàn tiến trình thực thi mã của AI, ngăn chặn các hành vi phá hoại hệ thống.
    *   Hệ thống tích hợp nhiều giải pháp cô lập tùy thuộc vào nền tảng, bao gồm: ProcessContainer, Windows Sandbox, LXC, Bubblewrap (trên Linux), Seatbelt (macOS), MicroVM (NanVix - cho các môi trường ảo hóa siêu nhẹ), Hyperlight, IsolationSession và WSLC.
*   **Quản lý bằng chính sách (Policy-driven)**: Nhà phát triển có thể định nghĩa các tham số thực thi và chính sách bảo mật (như quyền truy cập hệ thống tệp/file chỉ đọc hoặc đọc-ghi, giới hạn kết nối mạng) thông qua một lược đồ (schema) JSON có phiên bản.
*   **Lưu ý về bảo mật**: Microsoft cảnh báo dự án hiện đang ở giai đoạn xem trước sớm (early preview/Early Preview). Các chính sách do MXC SDK tạo ra hiện tại có thể vẫn còn quá lỏng lẻo và chưa được khuyến cáo dùng làm ranh giới bảo mật tuyệt đối. Hãng đang tiếp tục hoàn thiện trước khi phát hành rộng rãi.

## Nguồn (2)
- [[2026-09-10_radar_microsoftmxc|microsoft/mxc]] · [link](https://github.com/microsoft/mxc)
- [[2026-08-02_radar_microsoftmxc|microsoft/mxc]] · [link](https://github.com/microsoft/mxc)