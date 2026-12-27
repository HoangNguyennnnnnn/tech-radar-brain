---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-summary]
aliases: ["Bash Tool", "Coding Agents", "Token Efficiency", "Opus 5.6", "Agent Architecture"]
updated: 2026-12-27
status: draft
source_count: 1
---

# Hiệu quả sử dụng lệnh Bash đơn lẻ đối với Agent lập trình

> 🔬 Nghiên cứu · 1 nguồn · 🗓 🆕 Mới 2026-12-27

## Điểm chính

- Thử nghiệm cho thấy agent lập trình sử dụng duy nhất công cụ Bash (không dùng công cụ đọc/ghi/sửa tệp riêng) vẫn hoàn thành 100% bài kiểm tra.
- Việc chỉ dùng Bash giúp giảm từ 20% đến 38% lượng token đầu vào (input tokens) trên tất cả các tác vụ.
- Phân tích 8 tuần lịch sử Claude Code cho thấy mô hình Opus 5.6 tự động ưu tiên dùng Bash thay cho công cụ edit mã có sẵn.
- Các mô hình GPT nhỏ hơn hoàn thành 26/30 tác vụ dù có hay không có các công cụ thao tác tệp bổ sung.
- Tác giả đã loại bỏ các công cụ sửa tệp dư thừa khỏi agent mã nguồn mở ytimesy để tối ưu hiệu năng.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Hiệu quả sử dụng lệnh Bash đơn lẻ đối với Agent lập trình (chi tiết)|Hiệu quả sử dụng lệnh Bash đơn lẻ đối với Agent lập trình — chi tiết]]

## Nguồn (1)
- [[2026-12-27_radar_Bash_is_the_only_tool_a_coding|Bash is the only tool a coding agent needs, testing shows]] · [link](https://digestai.news/story/bash-is-the-only-tool-a-coding-agent-needs-testing-shows?utm_source=rss) · 📅 Sat, 26 Dec 2026 00:25:10 GMT
