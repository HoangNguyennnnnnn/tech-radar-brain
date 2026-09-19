---
aliases:
- affaan-m/ECC
- Agent Harness Performance Optimization System
- ECC v2.0.0
source_count: 1
sources:
- '[[2026-06-20_GitHub_-_affaan-mECC_The_agent_harness_p|2026-06-20 GitHub - affaan-mECC
  The agent harness p]]'
status: draft
summary: Hệ điều hành khai thác và tối ưu hóa tác nhân mã hóa đa nền tảng, cung cấp
  kỹ năng, hook và quy tắc tích hợp cho Claude Code, Cursor, Codex và GitHub Copilot.
tags:
- type/concept
type: concept
updated: '2026-07-24'
---

# ECC (Agent Harness Performance Optimization System)

Hệ điều hành khai thác và tối ưu hóa tác nhân mã hóa đa nền tảng (affaan-m/ECC), cung cấp hàng trăm kỹ năng, hook, quy tắc và cơ chế tích hợp cho [[Claude Code]], Cursor, Codex, OpenCode và GitHub Copilot.

## Tổng quan và Chỉ số Dự án
Được phát triển qua hơn 10 tháng sử dụng kỹ thuật hàng ngày cường độ cao bởi hơn 230 cộng tác viên trải dài trên hơn 12 hệ sinh thái ngôn ngữ, mã nguồn mở `affaan-m/ECC` (phát hành theo giấy phép MIT) đã đạt được hơn 211.9K (hoặc 219k) sao, 1.1k người theo dõi (watchers), hơn 32.5K (hoặc 33.5k) lượt fork và 2,180 commit. Dự án duy trì nhịp độ cập nhật hàng tuần qua 7 agent harness với sự đóng góp từ 30 cộng tác viên trên 6 ngôn ngữ. Về phân bố mã nguồn chính, dự án bao gồm 63.5% JavaScript, 27.1% Rust, 5.4% Python, 2.8% Shell và 1.0% TypeScript. Tài trợ mã nguồn mở cho ECC bắt đầu từ $5 mỗi tháng, trong khi phiên bản ECC Pro dành cho private repository được cung cấp dưới dạng GitHub App được host với giá $19 mỗi seat mỗi tháng. ECC công bố các nhà tài trợ thương mại gồm CodeRabbit, Greptile và Atlas Cloud. Các định danh công khai của hệ thống bao gồm `affaan-m/ECC` trên GitHub, `ecc@ecc` trên Claude marketplace và `ecc-universal` trên npm (với các gói npm chính thức gồm `ecc-universal` và `ecc-agentshield`).

## Tiến trình Phiên bản và Các Cột mốc Phát triển
Hệ thống ECC trải qua nhiều phiên bản cải tiến liên tục:
- **v2.0.0 (Tháng 6/2026):** Phát hành ngày 10/06/2026 như một Agent Harness Operating System, tích hợp câu chuyện vận hành [[AI Hermes (Nous Research)|Hermes]] công khai trên lớp framework tái sử dụng, cung cấp 261 (hoặc 67 agents, 271 skills, 92 legacy command shims tuỳ phân vùng công bố) kỹ năng và ra mắt cộng đồng ECC Discord.
- **v2.0.0-rc.1 (Tháng 4/2026):** Đồng bộ hóa bề mặt công khai với 66 agents, 268 skills và 84 legacy command shims. Bản alpha của ECC 2.0 còn tích hợp một Rust control-plane prototype nằm trong thư mục `ecc2/` có khả năng build cục bộ và lộ ra 7 lệnh vận hành cốt lõi.
- **v1.9.0 (Tháng 3/2026):** Bổ sung 6 agents mới, mở rộng vùng phủ ngôn ngữ lên 10 ngôn ngữ trên 12 hệ sinh thái. Bộ test CI đạt trạng thái xanh sau khi giải quyết 19 lỗi test.
- **v1.8.0 (Tháng 3/2026):** Ra mắt như một Harness Performance System với 997 internal test vượt qua.
- **v1.7.0 (Tháng 2/2026):** Giới thiệu 5 kỹ năng kinh doanh/nội dung tổng quát mới và vượt qua 992 internal test.
- **v1.6.0:** Tích hợp [[AgentShield]] với 1,282 test và 102 quy tắc.
- **v1.4.1 (Tháng 2/2026):** Bản sửa lỗi vá các vấn đề #148 và #161, khắc phục lỗi hàm `parse_instinct_file()` làm rơi rớt nội dung sau frontmatter trong lệnh `/instinct-import`.
- **v1.4.0 (Tháng 2/2026):** Giới thiệu quy tắc đa ngôn ngữ, trình hướng dẫn cài đặt (installation wizard) với tính năng phát hiện merge và overwrite qua kỹ năng `configure-ecc`, cùng điều phối PM2 với 6 lệnh mới gồm `/pm2`, `/multi-plan`, `/multi-execute`, `/multi-backend`, `/multi-frontend` và `/multi-workflow`. Cấu trúc quy tắc được chia thành các thư mục `common/`, `typescript/`, `python/` và `golang/`, kèm theo bản dịch tiếng Trung (zh-CN) hoàn chỉnh cho hơn 80 file.
- **v1.3.0 (Tháng 2/2026):** Hỗ trợ plugin OpenCode bao gồm 12 agents, 24 commands, 16 skills và hỗ trợ hook trên 20+ loại sự kiện.
- **v1.2.0 (Tháng 2/2026):** Thống nhất lệnh/kỹ năng, bổ sung các mẫu bảo mật, TDD và kiểm thử cho Python/Django cùng Java Spring Boot.

## Kiến trúc Tích hợp Đa nền tảng và Cấu hình Môi trường
ECC cung cấp khả năng tương thích với nhiều IDE và công cụ dòng lệnh hàng đầu thông qua các bộ chuyển đổi và cấu hình chuyên biệt:

| Nền tảng / Harness | Agents | Commands / Instructions | Skills | Hook Events / Types |
| :--- | :--- | :--- | :--- | :--- |
| **[[Claude Code]]** | 67 | 92 commands | 271 | 8 |
| **OpenCode** | 12 | 35 commands | 37 | 11 (plugin: 20+) |
| **Cursor IDE** | 48 (`ecc-*.md`) | 34 rules (9 common, 25 language) | - | 15 (16 hook scripts) |
| **Codex CLI** | - | Ref config v2.0.0 | 10 native skills | 7 auto-merged MCP servers |
| **GitHub Copilot** | - | 5 instruction prompts | 1 always-on rule (`copilot-instructions.md`) | - |

- **[[Claude Code]] Integration:** Yêu cầu tối thiểu CLI phiên bản v2.1.0 hoặc cao hơn. Phiên bản v2.1+ tự động nạp file `hooks/hooks.json` của mọi plugin được cài đặt. Bộ cài đặt ECC ghi các hook đã giải quyết vào `~/.claude/hooks/hooks.json` trong khi để nguyên `~/.claude/settings.json`. Thêm trường `hooks` vào `.claude-plugin/plugin.json` sẽ gây ra lỗi thực thi hook trùng lặp. Việc thêm marketplace thực hiện qua lệnh `/plugin marketplace add https://github.com/affaan-m/ECC`.
- **Cursor Adaptation:** Cung cấp 15 sự kiện hook (như `sessionStart`, `beforeShellExecution`, `afterFileEdit`, `beforeMCPExecution`, `beforeSubmitPrompt`), 16 script Node.js mỏng trỏ tới `scripts/hooks/`, và 34 quy tắc YAML frontmatter chứa `description`, `globs`, và `alwaysApply`.
- **Codex & OpenCode:** Codex hỗ trợ cả ứng dụng macOS và CLI với adapter drift guards và cơ chế fallback `SessionStart` trong PR #257 (lệnh nạp kỹ năng cục bộ không đáng tin cậy theo upstream issue `openai/codex#26037`, bật đa tác nhân qua `features.multi_agent = true` trong `.codex/config.toml`). OpenCode tự động phát hiện cấu hình từ `.opencode/opencode.json` (cài đặt qua `npm install -g opencode`), hỗ trợ lệnh `/prune` để xóa các pending instinct hết hạn với thời gian sống (TTL) 30 ngày.

## Quản lý Bộ nhớ, Hook Bảo mật và Tối ưu hóa Token
- **Học tập liên tục v2 (Continuous Learning v2):** Giới thiệu học tập dựa trên bản năng (instinct-based learning) với điểm số tin cậy (confidence scoring), nhập/xuất và tiến hóa. Các bản năng mặc định lưu tại `~/.local/share/ecc-homunculus` định nghĩa bởi biến môi trường `CLV2_HOMUNCULUS_DIR`, đi kèm đường dẫn cũ v1 Stop-hook pattern extraction.
- **Giới hạn Ngữ cảnh & Biến Môi trường:** Giới hạn context mặc định `ECC_SESSION_START_MAX_CHARS` cho `SessionStart` là 8000 ký tự (có thể hạ xuống 4000 ký tự). Cửa sổ lưu giữ `session-tmp` xác định bởi `ECC_SESSION_RETENTION_DAYS` là 30 ngày. Thư mục gốc lưu trữ dữ liệu tác nhân `ECC_AGENT_DATA_HOME` mặc định là `~/.claude`. Biến `ECC_DISABLED_MCPS` khi đặt thành `"chrome-devtools"` sẽ bỏ qua hoặc loại bỏ các server đi kèm.
- **Bảo mật qua Hook:**
  - `beforeShellExecution`: Chặn các server phát triển chạy ngoài `tmux` với mã thoát 2.
  - `beforeSubmitPrompt`: Phát hiện mẫu khóa bí mật (`sk-`, `ghp_`, `AKIA`) trong prompt.
  - `beforeTabFileRead`: Chặn Tab đọc các file `.env`, `.key`, và `.pem` với mã thoát 2.
  - GateGuard: Lọc và kiểm soát các lệnh shell mang tính hủy diệt như `rm` và lệnh force `git checkout` trước khi thực thi.

## Liên quan
- [[Claude Code]]
- [[AutoGPT Platform]]
- [[LLM Agents & Frameworks]]