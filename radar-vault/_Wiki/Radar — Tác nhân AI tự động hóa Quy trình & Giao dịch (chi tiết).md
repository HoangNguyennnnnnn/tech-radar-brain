---
source_count: 7
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
type: note
updated: 2026-09-13
---

# Tác nhân AI tự động hóa Quy trình & Giao dịch — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Tác nhân AI tự động hóa Quy trình & Giao dịch]] · 7 nguồn · 🗓 2026-09-13

## Tổng hợp đầy đủ

- **Tác nhân giao dịch tự động**: 
  - `CloddsBot` là thiết bị đầu cuối giao dịch AI cá nhân chạy trên máy của người dùng, tích hợp Claude để giao dịch trên hơn 10 thị trường dự đoán ([[Radar — Agent Giao dịch Tài chính & Thị trường Dự đoán|Polymarket]], Kalshi) và 7 sàn giao dịch tương lai, hỗ trợ đầy đủ các chuỗi Solana và [[Radar — Hạ tầng Blockchain và Giao thức Cầu nối Web3|EVM]].
  - `TradingAgents` (phiên bản v0.4.0) là khung giao dịch tài chính đa tác nhân sử dụng LLM (như [[Radar — Kiểm toán độc lập cơ chế truy vấn web trên API của các LLM lớn|GPT-5.6]], GLM-5.3), sửa lỗi dữ liệu look-ahead và tích hợp các nguồn phân tích tâm lý xã hội.
- **Tác nhân lập trình tự cải thiện**: `Prime Agent` sử dụng khái niệm "prompt-as-a-variable" và gọi các tác nhân phụ đệ quy như các hàm lập trình. Nó duy trì một môi trường REPL Python liên tục và cho phép tinh chỉnh các kỹ năng thông qua lệnh `/refine` dựa trên bằng chứng thực tế của phiên làm việc.
- **Không gian làm việc chuyên dụng**: 
  - `PI-Desktop` giải quyết vấn đề các tác nhân lập trình thường bị bó hẹp trong terminal hoặc extension của một editor cụ thể. Nó cung cấp một không gian riêng để quản lý dự án, mô hình, quyền thực thi lệnh và duyệt các thay đổi mã nguồn.
  - `herdr-reviewr` là một bảng giao diện duyệt mã và xem tệp tin chạy trong terminal, cho phép người dùng nhận xét trực tiếp trên từng dòng code của tác nhân AI tạo ra và gửi ngược lại để tác nhân sửa đổi.
  - `git-ai` là một phần mở rộng của Git giúp gắn thẻ mọi dòng mã do AI tạo ra với thông tin về tác nhân, mô hình và prompt cụ thể, giúp lập trình viên không bị mất ngữ cảnh thiết kế.
- **Học tập và phát triển**: Dự án `learn-claude-code` nhấn mạnh rằng năng lực của tác nhân (agency) đến từ quá trình huấn luyện mô hình chứ không phải từ mã điều phối bên ngoài. Dự án hướng dẫn xây dựng một "[[Radar — Agent tự cải thiện — tiến hoá harness và thiết kế agent tự động|harness]]" (phương tiện điều khiển) siêu nhỏ bằng Bash từ 0 đến 1 để chứng minh nguyên lý này.

## Nguồn (7)
- [[2026-09-13_radar_git-ai-projectgit-ai|git-ai-project/git-ai]] · [link](https://github.com/git-ai-project/git-ai)
- [[2026-09-12_radar_persiyanovherdr-reviewr|persiyanov/herdr-reviewr]] · [link](https://github.com/persiyanov/herdr-reviewr)
- [[2026-09-12_radar_alsk1992CloddsBot|alsk1992/CloddsBot]] · [link](https://github.com/alsk1992/CloddsBot)
- [[2026-09-11_radar_vastsaPI-Desktop|vastsa/PI-Desktop]] · [link](https://github.com/vastsa/PI-Desktop)
- [[2026-09-11_radar_PrimeIntellect-aiprime-agent|PrimeIntellect-ai/prime-agent]] · [link](https://github.com/PrimeIntellect-ai/prime-agent)
- [[2026-09-10_radar_shareAI-lablearn-claude-code|shareAI-lab/learn-claude-code]] · [link](https://github.com/shareAI-lab/learn-claude-code)
- [[2026-09-10_radar_TauricResearchTradingAgents|TauricResearch/TradingAgents]] · [link](https://github.com/TauricResearch/TradingAgents)