---
source_count: 5
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-09-11
---

# Khung phát triển & Môi trường thực thi AI Agent — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Khung phát triển & Môi trường thực thi AI Agent]] · 5 nguồn · 🗓 2026-09-11

## Tổng hợp đầy đủ

- **Prime Agent**: Được thiết kế xung quanh hai khái niệm cốt lõi: RLM (coi prompt như biến số và các sub-agent như các hàm gọi trong REPL Python) và Continual [[Radar — Agent tự cải thiện — tiến hoá harness và thiết kế agent tự động|Harness]] (lưu trữ prompt bổ sung, bộ nhớ, mô tả kỹ năng dưới dạng trạng thái bền vững). Tác nhân có thể tự tối ưu hóa thông qua lệnh `/refine` dựa trên lịch sử chạy thực tế.
- **PI-Desktop**: Một ứng dụng desktop local-first cho phép người dùng mang theo mô hình AI của riêng mình (OpenAI, Anthropic, hoặc mô hình cục bộ qua API tương thích). Ứng dụng cung cấp một lớp phân quyền bảo mật, yêu cầu người dùng phê duyệt các hành động nhạy cảm của tác nhân như đọc/ghi file hoặc chạy lệnh terminal.
- **DeerFlow 2.0 (ByteDance)**: Được viết lại hoàn toàn từ đầu so với phiên bản 1.0. Đây là một khung điều phối tác nhân có khả năng xử lý các tác vụ phức tạp kéo dài từ vài phút đến vài giờ nhờ sự kết hợp chặt chẽ giữa môi trường sandbox an toàn, bộ nhớ dài hạn, các kỹ năng mở rộng và cổng tin nhắn (message gateway). Khuyên dùng kèm mô hình Doubao-Seed-2.0-Code.
- **vLLM [[Radar — Khung phát triển & Môi trường thực thi AI Agent|Agentic API]]**: Giải quyết điểm nghẽn của các ứng dụng agent hiện nay khi toàn bộ logic phức tạp (vòng lặp gọi công cụ, quản lý trạng thái hội thoại nhiều lượt) đều phải xử lý ở phía client. Cổng kết nối viết bằng Rust này sẽ đứng trước vLLM, tự động xử lý việc lưu trữ trạng thái (qua SQLite), thực thi công cụ phía máy chủ và truyền dữ liệu (streaming) về client qua một cuộc gọi API duy nhất tương thích với OpenAI Responses API.
- **Learn Claude Code**: Dự án giáo dục chứng minh triết lý "Năng lực của tác nhân đến từ việc huấn luyện mô hình, còn Harness (khung điều phối) chỉ là phương tiện". Dự án hướng dẫn từng bước xây dựng một harness siêu nhỏ bằng Bash để tương tác với môi trường, giúp người học hiểu sâu về kỹ nghệ xây dựng hệ thống bổ trợ cho AI.

---

## Nguồn (5)
- [[2026-09-11_radar_PrimeIntellect-aiprime-agent|PrimeIntellect-ai/prime-agent]] · [link](https://github.com/PrimeIntellect-ai/prime-agent)
- [[2026-09-11_radar_vastsaPI-Desktop|vastsa/PI-Desktop]] · [link](https://github.com/vastsa/PI-Desktop)
- [[2026-09-10_radar_shareAI-lablearn-claude-code|shareAI-lab/learn-claude-code]] · [link](https://github.com/shareAI-lab/learn-claude-code)
- [[2026-09-09_radar_vllm-projectagentic-api|vllm-project/agentic-api]] · [link](https://github.com/vllm-project/agentic-api)
- [[2026-09-09_radar_bytedancedeer-flow|bytedance/deer-flow]] · [link](https://github.com/bytedance/deer-flow)