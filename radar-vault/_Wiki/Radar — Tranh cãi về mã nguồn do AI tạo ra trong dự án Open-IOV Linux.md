---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-summary
aliases: ["Linux Kernel", "Open-IOV", "Nova Driver", "LLM Code", "GPU Virtualization"]
updated: '2026-12-27'
status: draft
source_count: 1
---

# Tranh cãi về mã nguồn do AI tạo ra trong dự án Open-IOV Linux

> ⚠️ Vấn đề · 1 nguồn · 🗓 🆕 Mới 2026-12-27

## Vấn đề

- Việc sử dụng AI tạo mã nguồn tạo ra các bản vá lỗi bị đánh giá là "rác từ ngữ" (word salad), thiếu tính logic và gây nguy cơ lỗi hệ thống nghiêm trọng cho nhân Linux. · 🗓 2026-12-27
- Xung đột gay gắt giữa cộng đồng phát triển mã nguồn mở tự do (muốn mở khóa tính năng chia sẻ GPU GeForce) và các kỹ sư chính thức (muốn bảo vệ kiến trúc chuẩn Nova và doanh thu bản quyền enterprise của hãng). · 🗓 2026-12-27
- Thiếu công cụ kiểm duyệt hiệu quả để ngăn chặn các đóng góp mã nguồn kém chất lượng do AI tạo ra gửi vào các dự án hạ tầng cốt lõi. · 🗓 2026-12-27

## Điểm chính

- Kỹ sư Alexandre Courbot của Nvidia từ chối bản vá Open-IOV cho Linux kernel, gọi mã nguồn này là "nonsensical LLM word salad" (rác từ ngữ vô nghĩa từ LLM).
- Open-IOV là dự án giúp người dùng GeForce chia sẻ ảo hóa GPU miễn phí bằng cách giả lập GSP, qua mặt giấy phép doanh nghiệp đắt đỏ của Nvidia.
- Kỹ sư John Hubbard (Nvidia) gọi dự án là "đống rác do AI kích hoạt", trong khi đại diện Red Hat khẳng định chỉ chấp nhận trình điều khiển Nova.
- Tác giả dự án Arthur Rasmusson bác bỏ các chỉ trích và khẳng định cấu trúc GSP được Nvidia công khai.
- Các giải pháp thay thế chạy ở vùng người dùng (user space) như Caraxes đang được xem xét để tránh việc đưa mã giả lập vào vùng nhân (kernel).

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Tranh cãi về mã nguồn do AI tạo ra trong dự án Open-IOV Linux (chi tiết)|Tranh cãi về mã nguồn do AI tạo ra trong dự án Open-IOV Linux — chi tiết]]

## Nguồn (1)
- [[2026-12-27_radar_Nvidia_engineer_rejects_Open-I|Nvidia engineer rejects Open-IOV kernel proposal, citing "LLM word salad"]] · [link](https://digestai.news/story/nvidia-engineer-rejects-open-iov-kernel-proposal-citing-llm-word-salad?utm_source=rss) · 📅 Sat, 26 Dec 2026 12:15:00 GMT

## Liên quan
- [[Radar — Tranh cãi trong cộng đồng lập trình và Mã nguồn mở]]