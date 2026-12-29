---
source_count: 16
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-12-03
---

# Công cụ Hỗ trợ Lập trình AI & Terminal Thế hệ mới — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Công cụ Hỗ trợ Lập trình AI & Terminal Thế hệ mới]] · 16 nguồn · 🗓 2026-12-03

## Tổng hợp đầy đủ

Dưới đây là bản cập nhật tổng hợp tin công nghệ, đã tích hợp toàn bộ thông tin mới vào bản cũ theo đúng các nguyên tắc yêu cầu:
- **[[Radar — Công cụ Hỗ trợ Lập trình AI & Terminal Thế hệ mới|CodeGraph]]**: Nền tảng đồ thị tri thức mã nguồn chạy cục bộ 100% với nhân xử lý bằng Rust. Công cụ tự động đồng bộ hóa khi mã nguồn thay đổi, cung cấp ngữ cảnh liên tệp (cross-file) chính xác cho các [[AI Agent]] (Claude Code, Cursor, GitHub Copilot, Gemini) giúp giảm số lượng token và số lần gọi công cụ (tool calls) dư thừa.
- **Kaku**: Terminal dành cho macOS được thiết kế thân thiện với AI, phát triển dựa trên WezTerm. Kaku được cấu hình sẵn phông chữ JetBrains Mono, tự động chuyển đổi chủ đề sáng/tối, hỗ trợ chia màn hình (tabs/panes), menu chuột phải tích hợp chat AI, khả năng khôi phục trạng thái làm việc khi khởi động lại và hỗ trợ các phím tắt Mac quen thuộc.
- **terminal-browser**: Trình duyệt web thực tế chạy trực tiếp bên trong terminal. Công cụ này cho phép các [[Radar — Công cụ lập trình AI, Tiện ích mở rộng & Chợ Plugin|AI coding agent]] tương tác với web, thực hiện các yêu cầu mạng qua SSH để xem trước trang web chạy trên máy chủ từ xa, hoặc tự động mở các bản phác thảo HTML trong một khung màn hình chia đôi bên cạnh agent.
- **ccgui (Desktop CC GUI)**: Ứng dụng máy tính mã nguồn mở xây dựng bằng Tauri 2, React 18 và Rust. ccgui đóng vai trò là giao diện đồ họa hợp nhất cho các công cụ lập trình AI dòng lệnh bao gồm Claude Code, Codex CLI, Kimi CLI, Grok CLI, DeepSeek Harness, Antigravity, và OpenCode. Ứng dụng hiển thị trực quan luồng suy nghĩ (thinking traces), kết quả gọi công cụ và thống kê token theo thời gian thực.
- **OpenRig**: Công cụ điều phối (harness) chạy trên nền tmux, cho phép kết hợp Claude Code và Codex hoạt động cùng nhau trong một hệ thống duy nhất. Người dùng định nghĩa đội ngũ agent chuyên biệt thông qua tệp cấu hình YAML và khởi chạy bằng một câu lệnh duy nhất để giải quyết các tác vụ phức tạp trong kho lưu trữ mã nguồn.
- **Step Code**: [[Radar — Công cụ lập trình AI & Đại lý tự động (AI Coding & Agents)|Công cụ lập trình AI]] chạy trong terminal của Stepfun. Step Code nổi bật với hiệu suất sử dụng token cao, khả năng phân chia các tác vụ dài hạn cho các subagent chạy trong các ngữ cảnh cô lập, hỗ trợ ủy quyền tác vụ tự trị qua lệnh `/goal` và tích hợp plugin `steppage` để xuất bản thư mục cục bộ thành trang web tĩnh chỉ với một câu lệnh.
- **navi**: Công cụ bảng tra cứu (cheatsheet) tương tác cho dòng lệnh, giúp người dùng không cần ghi nhớ các câu lệnh CLI phức tạp. Công cụ sử dụng `fzf` hoặc `skim` bên dưới, có thể chạy như một lệnh thông thường, một widget của shell (như Ctrl-R) hoặc widget của Tmux.
- **dust**: Công cụ phân tích dung lượng đĩa cứng viết bằng Rust, hoạt động tương tự lệnh `du` nhưng trực quan hơn. `dust` hiển thị dung lượng thư mục dưới dạng biểu đồ thanh phần trăm và sơ đồ phân cấp thư mục trực tiếp trong terminal.
- **Humanizer-zh**: Một kỹ năng (Skill) dành cho Claude Code, hướng dẫn AI chỉnh sửa và nhuận sắc các bài viết, tài liệu tiếng Trung nhằm loại bỏ các từ ngữ sáo rỗng, lặp đi lặp lại mang tính khuôn mẫu của AI, đồng thời giữ nguyên các sự thật khách quan, mức độ chắc chắn và giọng văn của tác giả.
- **Claude Code Usage Monitor**: Widget mã nguồn mở chạy trên khay hệ thống Windows (hỗ trợ Windows 10/11) giúp người dùng theo dõi giới hạn sử dụng và thời gian reset của các tài khoản Claude Code, Codex, Cursor, Grok Build, và Google Antigravity mà không thu thập bất kỳ dữ liệu chẩn đoán nào.
- **Prompt Optimizer**: Công cụ tối ưu hóa prompt mạnh mẽ, hỗ trợ chuyển đổi các prompt vai trò tối giản thành các cấu trúc đánh giá chi tiết, đồng thời cho phép quản lý các biến số cho các kịch bản hội thoại khác nhau.
- **pi-gui**: Lớp giao diện Electron trực quan cho `pi-coding-agent`, cho phép lập trình viên chạy song song nhiều tác vụ trên các git worktree riêng biệt, theo dõi thay đổi qua tab Review và kiểm thử trực tiếp trong terminal tích hợp.
- **SQLFluff**: Công cụ linter và tự động sửa lỗi định dạng SQL hàng đầu, hỗ trợ một danh sách dài các phương ngữ từ ANSI, [[Radar — Công cụ dữ liệu — Postgres serverless, DuckDB tăng tốc GPU, chuỗi thời gian|Postgres]], BigQuery cho đến các công cụ hiện đại như [[Radar — Công cụ dữ liệu — Postgres serverless, DuckDB tăng tốc GPU, chuỗi thời gian|DuckDB]] và dbt.
Dưới đây là bản tổng hợp tin công nghệ đã được cập nhật và tích hợp đầy đủ:
# TỔNG HỢP CÔNG CỤ LẬP TRÌNH AI VÀ MÔI TRƯỜNG DÒNG LỆNH (CLI)
Sự phát triển của các [[Radar — Công cụ lập trình AI & Đại lý tự động (AI Coding & Agents)|công cụ lập trình AI]] dạng dòng lệnh (CLI) như Claude Code đã thúc đẩy việc ra đời các giao diện và tiện ích chuyên dụng để tối ưu hóa trải nghiệm của nhà phát triển.
### Terminal và Giao diện chuyên dụng
- **Kaku**: Terminal dành riêng cho macOS được xây dựng trên nền WezTerm, tích hợp sẵn phông chữ JetBrains Mono, các phím tắt Mac quen thuộc và khả năng tương thích cao với các công cụ AI coding. Bản cập nhật mới bổ sung tính năng tự động chuyển đổi giao diện sáng/tối, hỗ trợ chia nhỏ không gian làm việc (tabs/panes) và tích hợp menu chuột phải để mở nhanh chat AI.
- **ccgui (Desktop CC GUI)**: Giải pháp đồ họa xây dựng bằng Tauri 2 và React 18, đóng vai trò là bộ chuyển đổi giao thức (protocol adapter) trong backend Rust. Công cụ giúp hiển thị trực quan luồng suy nghĩ (thinking traces), kết quả streaming và các cuộc gọi công cụ của nhiều engine AI như Claude Code, Codex, Gemini, DeepSeek Harness, và Grok CLI.
- **pi-gui**: Giao diện desktop viết bằng Electron cho runtime `@earendil-works/pi-coding-agent`, cho phép chạy song song các agent trên các nhánh git worktree riêng biệt và tích hợp sẵn terminal, trình duyệt file.
### Tác nhân AI (AI Agents) và Quản lý quy trình
- **terminal-browser**: Cho phép chạy một trình duyệt thực thụ ngay trong terminal, cung cấp plugin cho Claude Code để các tác nhân AI có thể duyệt web, xem trước các kế hoạch HTML ở chế độ chia màn hình (split pane) hoặc thực hiện yêu cầu mạng thông qua [[Radar — Ứng dụng quản lý và điều khiển máy tính Orbit cho iOS|SSH]] [[AI Agent]].
- **[[Radar — Công cụ Hỗ trợ Lập trình AI & Terminal Thế hệ mới|Step-Code]] (từ StepFun)**: Mang đến khả năng thực thi tác vụ tự động trong terminal, tối ưu hóa hiệu quả sử dụng token và tích hợp sẵn tính năng xuất bản thư mục cục bộ thành một URL trang tĩnh (steppage) chỉ bằng một câu lệnh duy nhất.
- **Agency Agents**: Ứng dụng native (giấy phép MIT, không thu thập dữ liệu) giúp duyệt, cài đặt và theo dõi các nhân vật agent chuyên biệt trên nhiều [[Radar — Hệ sinh thái công cụ và ứng dụng AI|công cụ lập trình]] khác nhau (Claude Code, Cursor, [[Radar — Nền tảng và Công cụ Phát triển AI Agent|Gemini]] CLI, v.v.).
- **[[Radar — Khung phát triển (Framework) & Nền tảng Quản lý AI Agent|pstack-claude]]**: Bản port của bộ kỹ năng [[Radar — Công cụ hỗ trợ AI Coding & Agent Skills|pstack]] (từ Cursor) dành cho Claude Code, Codex, Pi và các [[Radar — Agent tự cải thiện — tiến hoá harness và thiết kế agent tự động|harness]] khác, hỗ trợ quản lý quy trình làm việc nghiêm ngặt và kiểm thử mô hình [[Radar — Công cụ lập trình mới — ty 1.0, TLA+ trên GPU, ZAR, font và GUI Rust|TLA+]]/Lean.
### Phân tích ngữ cảnh và Tối ưu hóa
- **CodeGraph**: Nền tảng phân tích mã nguồn cục bộ chạy bằng nhân Rust. Công cụ tự động đồng bộ hóa khi mã nguồn thay đổi, tạo ra đồ thị tri thức ngữ nghĩa giúp các [[AI Agent]] hiểu sâu cấu trúc dự án (bao gồm cả định tuyến framework và cầu nối React Native/iOS) mà không tốn nhiều token.
- **Obsidian Mind**: Kho lưu trữ Obsidian tự sắp xếp giúp cung cấp ngữ cảnh nhất quán cho Claude Code, Codex và Gemini CLI qua mỗi phiên làm việc.
- **Prompt Optimizer**: Công cụ hỗ trợ viết prompt tốt hơn thông qua các tính năng tối ưu hóa, kiểm thử, đánh giá và lưu trữ prompt dưới dạng tài sản có thể tái sử dụng.
- **[[Radar — Công cụ Hỗ trợ Lập trình AI & Terminal Thế hệ mới|pi-gui]]**: Ứng dụng desktop [[Radar — Tối ưu hóa kiến trúc ứng dụng OpenCode với ngôn ngữ Rust|Electron]] dành cho pi coding agent runtime (`@earendil-works/pi-coding-agent`). Cho phép chạy các agent song song trên các luồng riêng biệt (mỗi luồng có thể nằm trên một git worktree riêng), hỗ trợ xem lại thay đổi, chạy test trong terminal thực tế mà không cần rời cửa sổ.
- **[[Radar — Công cụ Hỗ trợ Lập trình AI & Terminal Thế hệ mới|Obsidian Mind]]**: Một vault [[Radar — Kỹ năng và Công cụ Tích hợp cho AI Agent|Obsidian]] tự tổ chức giúp cung cấp bộ nhớ dài hạn, nhất quán cho các [[Radar — Công cụ lập trình AI, Tiện ích mở rộng & Chợ Plugin|AI coding agent]] như Claude Code, Codex CLI, và [[Radar — Nền tảng và Công cụ Phát triển AI Agent|Gemini]] CLI. Giải quyết vấn đề AI quên ngữ cảnh sau mỗi phiên làm việc bằng cách lưu trữ ghi chú, liên kết, chỉ mục và theo dõi hiệu suất.
- **CodeGraph**: Đồ thị tri thức mã nguồn được lập chỉ mục trước, tự động đồng bộ khi mã nguồn thay đổi, hoạt động 100% cục bộ (local). Giúp các [[AI Agent]] (Claude Code, Cursor, Copilot, v.v.) sử dụng ít token hơn và giảm số lượng gọi công cụ (tool calls).
- **Kaku**: Terminal macOS xây dựng trên WezTerm, được cấu hình sẵn font JetBrains Mono, giao diện sáng/tối tự động, phím tắt Mac và tích hợp AI coding.
- **terminal-browser**: Trình duyệt web chạy trực tiếp bên trong terminal, cho phép [[Radar — Công cụ lập trình AI, Tiện ích mở rộng & Chợ Plugin|AI coding agent]] truy cập và tương tác đầy đủ với web, hoặc mở các bản thiết kế HTML ngay trong một khung chia đôi bên cạnh agent.
- **[[Radar — Công cụ Hỗ trợ Lập trình AI & Terminal Thế hệ mới|desktop-cc-gui]]**: Khách hàng desktop đa công cụ (Tauri 2 + React + Rust) đưa các AI coding CLI (Claude Code, Codex, Kimi, Grok, Pi, [[Radar — Hệ sinh thái AI Agent và Công cụ hỗ trợ lập trình|DeepSeek Harness]], v.v.) vào một giao diện đồ họa duy nhất, hiển thị trực quan luồng suy nghĩ (thinking traces) và lượng token tiêu thụ.

## Nguồn (16)
- [[2026-10-07_radar_linshenkxprompt-optimizer|linshenkx/prompt-optimizer]] · [link](https://github.com/linshenkx/prompt-optimizer)
- [[2026-10-06_radar_michael-denyerpstack-claude|michael-denyer/pstack-claude]] · [link](https://github.com/michael-denyer/pstack-claude)
- [[2026-10-05_radar_sqlfluffsqlfluff|sqlfluff/sqlfluff]] · [link](https://github.com/sqlfluff/sqlfluff)
- [[2026-10-05_radar_minghinmatthewlampi-gui|minghinmatthewlam/pi-gui]] · [link](https://github.com/minghinmatthewlam/pi-gui)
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
- [[2026-10-08_radar_msitarzewskiagency-agents-app|msitarzewski/agency-agents-app]] · [link](https://github.com/msitarzewski/agency-agents-app)
- [[2026-10-05_radar_breferrariobsidian-mind|breferrari/obsidian-mind]] · [link](https://github.com/breferrari/obsidian-mind)