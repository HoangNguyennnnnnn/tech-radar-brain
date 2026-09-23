# Công cụ ngoài đã cân nhắc (và lý do dùng / không dùng)

> Ghi lại để không phải tra lại. Bối cảnh cố định của dự án: **Windows 11**, Claude Code + Antigravity
> (Gemini) + Cursor cùng đọc/ghi 1 vault qua MCP; đã có **GitNexus** làm code-graph; ưu tiên **không mất
> fact** (WiCER, guard union zero-loss) hơn là nén cho nhỏ.

| Công cụ | Nó làm gì | Quyết định |
|---|---|---|
| [ponytail](https://github.com/DietrichGebert/ponytail) ⭐142k, MIT | Bộ quy tắc "lười thông minh" cho agent (YAGNI → tái dùng → stdlib → ít code nhất) | **DÙNG, kiểu chỉ-quy-tắc**: rút gọn 6 dòng vào `CLAUDE.md` §5 (~150 token). Không cài plugin/hook/statusline (thêm runtime Node, không cần) |
| [agent-skills](https://github.com/addyosmani/agent-skills) ⭐97k, MIT | 25 skill quy trình cho agent (thân nạp khi cần) | **DÙNG 1 skill**: copy `context-engineering` vào `.claude/skills/` (thư mục này **gitignore** → bản copy chỉ ở máy, không vendor code MIT vào repo; cài lại: `/plugin marketplace add addyosmani/agent-skills` hoặc copy từ bản clone ở `../ai-tools/agent-skills`). Cài cả 25 tốn ~1,4k token/phiên cho phần mô tả và trùng `/code-review`, `/simplify`, `gitnexus-*` |
| [graphify](https://github.com/Graphify-Labs/graphify) ⭐120k, Apache-2.0 | Codebase → knowledge graph, MCP, tree-sitter cục bộ, 0 LLM | **KHÔNG** (trùng GitNexus đang chạy: 48.689 symbol, `impact`/`detect-changes`). Chỉ xét nếu muốn THAY GitNexus vì FTS của nó lỗi (`File.file_fts`, AGENTS §6) |
| [OmniRoute](https://github.com/diegosouzapw/OmniRoute) ⭐68k, MIT | Gateway 352 provider + pool token free + nén RTK/Caveman | **KHÔNG**: toàn bộ API key đi qua proxy ~9k commit chưa audit, có "TLS stealth" + pool free → rủi ro rò key và vi phạm điều khoản. Cần routing/fallback thì `litellm` (đã là dep) đủ |
| [headroom](https://github.com/headroomlabs-ai/headroom) MIT, `headroom-ai` 0.37 | Nén tool output / log / RAG chunk / history TRƯỚC khi gửi LLM. Thư viện · proxy · `headroom wrap claude` · MCP. Công bố: coding agent −20%, JSON −60–95%; nén cục bộ, p50 0,21 ms | **KHÔNG cho pipeline vault**; xem ghi chú dưới |

## headroom — vì sao không (2026-09-20)

Có wheel Windows (`headroom_ai-0.37.0-cp310-abi3-win_amd64.whl`) nên **cài được**, nhưng:

- **Chỗ nó mạnh nhất lại là chỗ ta không được nén**: ingest/radar phải giữ NGUYÊN số liệu, công thức,
  bảng benchmark (cả kiến trúc WiCER + guard zero-loss sinh ra để chống mất fact). Nén văn bản nguồn
  trước khi biên dịch là đi ngược mục tiêu.
- **Chỗ ta thật sự tốn — payload truy hồi — đã sửa rẻ hơn và đo được**: ngân sách thân trang +
  thẻ `outline` giảm **58%** (15.406 → 6.543 token/câu) với **0 câu mất đáp án** trên golden 40 câu, vì
  nó biết cấu trúc trang (`##`) và thứ hạng truy hồi — thông tin mà bộ nén tổng quát không có.
- **Mode duy nhất có thể giúp (`headroom wrap claude`, nén output bash/pytest/grep) đòi đưa Claude Code
  qua proxy cục bộ** → nằm trong đường xác thực (subscription OAuth), rủi ro auth + vùng xám điều khoản.
  Nếu vẫn muốn thử: thử trên setup dùng API key riêng, KHÔNG phải subscription, và tắt beacon
  (`HEADROOM_BEACON=off` hoặc `DO_NOT_TRACK=1` — mặc định nó gửi ratio/model/OS).
- Runtime còn tải model Kompress-v2 từ HuggingFace + ONNX Runtime từ `cdn.pyke.io` → thêm phụ thuộc mạng.

**Xem lại nếu**: (a) log/tool-output trong phiên Claude Code trở thành nguồn tốn token lớn nhất (đo bằng
`/cost` hoặc thống kê phiên), hoặc (b) họ ra mode nén CHỈ tool-output mà không cần proxy đường xác thực.

## Nơi tiền token thật sự đi (đo 2026-09-20)

| Nguồn | Trước | Sau | Cách sửa |
|---|---:|---:|---|
| `CLAUDE.md` nạp mỗi phiên | 10.545 tok | 4.547 tok | Chuyển chi tiết sang `docs/BAN-DO-CODE-VA-LENH.md`, giữ quy tắc |
| Payload 1 câu hỏi (`wiki_ask`/`answer`) | 15.406 tok | 6.543 tok | Ngân sách thân trang + thẻ `outline`/`links` (`query_context`) |
| `wiki_query` (tra nhanh) | — | 1.596 tok | Chỉ snippet; `index_matches` cắt còn 20 tên |
| Note thô trong nhánh fallback | không giới hạn (paper 50 KB × 5) | ≤8.000 ký tự/note | `_RAW_LIMIT` + nới ngân sách wiki trước khi đào raw |
