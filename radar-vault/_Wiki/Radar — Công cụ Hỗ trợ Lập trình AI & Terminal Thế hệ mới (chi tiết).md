---
source_count: 10
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-10-02
---

# Công cụ Hỗ trợ Lập trình AI & Terminal Thế hệ mới — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Công cụ Hỗ trợ Lập trình AI & Terminal Thế hệ mới]] · 10 nguồn · 🗓 2026-10-02

## Tổng hợp đầy đủ

- **[[Radar — Công cụ Hỗ trợ Lập trình AI & Terminal Thế hệ mới|CodeGraph]]**: Nền tảng đồ thị tri thức mã nguồn chạy cục bộ 100% với nhân xử lý bằng Rust. Công cụ tự động đồng bộ hóa khi mã nguồn thay đổi, cung cấp ngữ cảnh chính xác cho các AI Agent (Claude Code, Cursor, Copilot, Gemini) giúp giảm số lượng token và số lần gọi công cụ (tool calls).
- **Kaku**: Terminal dành cho macOS được thiết kế thân thiện với AI, phát triển dựa trên WezTerm. Kaku được cấu hình sẵn phông chữ JetBrains Mono, tự động chuyển đổi chủ đề sáng/tối, hỗ trợ chia màn hình (tabs/panes), menu chuột phải tích hợp chat AI và khả năng khôi phục trạng thái làm việc khi khởi động lại.
- **terminal-browser**: Trình duyệt web thực tế chạy trực tiếp bên trong terminal. Công cụ này cho phép các [[Radar — Công cụ lập trình AI, Tiện ích mở rộng & Chợ Plugin|AI coding agent]] tương tác với web, thực hiện các yêu cầu mạng qua SSH để xem trước trang web chạy trên máy chủ từ xa, hoặc tự động mở các bản phác thảo HTML trong một khung màn hình chia đôi bên cạnh agent.
- **ccgui (Desktop CC GUI)**: Ứng dụng máy tính mã nguồn mở xây dựng bằng Tauri 2, React 18 và Rust. ccgui đóng vai trò là giao diện đồ họa hợp nhất cho các công cụ lập trình AI dòng lệnh bao gồm Claude Code, Codex CLI, Kimi CLI, Grok CLI, DeepSeek Harness, Antigravity, và OpenCode. Ứng dụng hiển thị trực quan luồng suy nghĩ (thinking traces), kết quả gọi công cụ và thống kê token theo thời gian thực.
- **OpenRig**: Công cụ điều phối (harness) chạy trên nền tmux, cho phép kết hợp Claude Code và Codex hoạt động cùng nhau trong một hệ thống duy nhất. Người dùng định nghĩa đội ngũ agent chuyên biệt thông qua tệp cấu hình YAML và khởi chạy bằng một câu lệnh duy nhất để giải quyết các tác vụ phức tạp trong kho lưu trữ mã nguồn.
- **Step Code**: [[Radar — Công cụ lập trình AI & Đại lý tự động (AI Coding & Agents)|Công cụ lập trình AI]] chạy trong terminal của Stepfun. Step Code nổi bật với hiệu suất sử dụng token cao, khả năng phân chia các tác vụ dài hạn cho các subagent chạy trong các ngữ cảnh cô lập, hỗ trợ ủy quyền tác vụ tự trị qua lệnh `/goal` và tích hợp plugin `steppage` để xuất bản thư mục cục bộ thành trang web tĩnh chỉ với một câu lệnh.
- **navi**: Công cụ bảng tra cứu (cheatsheet) tương tác cho dòng lệnh, giúp người dùng không cần ghi nhớ các câu lệnh CLI phức tạp. Công cụ sử dụng `fzf` hoặc `skim` bên dưới, có thể chạy như một lệnh thông thường, một widget của shell (như Ctrl-R) hoặc widget của Tmux.
- **dust**: Công cụ phân tích dung lượng đĩa cứng viết bằng Rust, hoạt động tương tự lệnh `du` nhưng trực quan hơn. `dust` hiển thị dung lượng thư mục dưới dạng biểu đồ thanh phần trăm và sơ đồ phân cấp thư mục trực tiếp trong terminal.
- **Humanizer-zh**: Một kỹ năng (Skill) dành cho Claude Code, hướng dẫn AI chỉnh sửa và nhuận sắc các bài viết, tài liệu tiếng Trung nhằm loại bỏ các từ ngữ sáo rỗng, lặp đi lặp lại mang tính khuôn mẫu của AI, đồng thời giữ nguyên các sự thật khách quan, mức độ chắc chắn và giọng văn của tác giả.
- **Claude Code Usage Monitor**: Widget mã nguồn mở chạy trên khay hệ thống Windows (hỗ trợ Windows 10/11) giúp người dùng theo dõi giới hạn sử dụng và thời gian reset của các tài khoản Claude Code, Codex, Cursor, Grok Build, và Google Antigravity mà không thu thập bất kỳ dữ liệu chẩn đoán nào.

## Nguồn (10)
- [[2026-10-02_radar_colbymchenrycodegraph|colbymchenry/codegraph]] · [link](https://github.com/colbymchenry/codegraph)
- [[2026-10-01_radar_tw93Kaku|tw93/Kaku]] · [link](https://github.com/tw93/Kaku)
- [[2026-09-29_radar_denisidoronavi|denisidoro/navi]] · [link](https://github.com/denisidoro/navi)
- [[2026-09-28_radar_zenbu-labsterminal-browser|zenbu-labs/terminal-browser]] · [link](https://github.com/zenbu-labs/terminal-browser)
- [[2026-09-27_radar_zhukunpenglinyutongdesktop-cc-|zhukunpenglinyutong/desktop-cc-gui]] · [link](https://github.com/zhukunpenglinyutong/desktop-cc-gui)
- [[2026-09-27_radar_mvschwarzopenrig|mvschwarz/openrig]] · [link](https://github.com/mvschwarz/openrig)
- [[2026-09-27_radar_bootandydust|bootandy/dust]] · [link](https://github.com/bootandy/dust)
- [[2026-09-27_radar_CodeZenoClaude-Code-Usage-Moni|CodeZeno/Claude-Code-Usage-Monitor]] · [link](https://github.com/CodeZeno/Claude-Code-Usage-Monitor)
- [[2026-09-26_radar_op7418Humanizer-zh|op7418/Humanizer-zh]] · [link](https://github.com/op7418/Humanizer-zh)
- [[2026-09-26_radar_stepfun-aiStep-Code|stepfun-ai/Step-Code]] · [link](https://github.com/stepfun-ai/Step-Code)