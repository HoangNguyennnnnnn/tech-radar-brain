<!-- gitnexus:start -->
# GitNexus — Code Intelligence

This project is indexed by GitNexus as **tech-radar-brain** (8613 symbols, 9773 relationships, 145 execution flows). Use the GitNexus MCP tools to understand code, assess impact, and navigate safely.

> Index stale? Run `node .gitnexus/run.cjs analyze` from the project root — it auto-selects an available runner. No `.gitnexus/run.cjs` yet? `npx gitnexus analyze` (npm 11 crash → `npm i -g gitnexus`; #1939).

## Always Do

- **MUST run impact analysis before editing any symbol.** Before modifying a function, class, or method, run `impact({target: "symbolName", direction: "upstream"})` and report the blast radius (direct callers, affected processes, risk level) to the user.
- **MUST run `detect_changes()` before committing** to verify your changes only affect expected symbols and execution flows. For regression review, compare against the default branch: `detect_changes({scope: "compare", base_ref: "main"})`.
- **MUST warn the user** if impact analysis returns HIGH or CRITICAL risk before proceeding with edits.
- When exploring unfamiliar code, use `query({search_query: "concept"})` to find execution flows instead of grepping. It returns process-grouped results ranked by relevance.
- When you need full context on a specific symbol — callers, callees, which execution flows it participates in — use `context({name: "symbolName"})`.
- For security review, `explain({target: "fileOrSymbol"})` lists taint findings (source→sink flows; needs `analyze --pdg`).

## Never Do

- NEVER edit a function, class, or method without first running `impact` on it.
- NEVER ignore HIGH or CRITICAL risk warnings from impact analysis.
- NEVER rename symbols with find-and-replace — use `rename` which understands the call graph.
- NEVER commit changes without running `detect_changes()` to check affected scope.

## Resources

| Resource | Use for |
|----------|---------|
| `gitnexus://repo/tech-radar-brain/context` | Codebase overview, check index freshness |
| `gitnexus://repo/tech-radar-brain/clusters` | All functional areas |
| `gitnexus://repo/tech-radar-brain/processes` | All execution flows |
| `gitnexus://repo/tech-radar-brain/process/{name}` | Step-by-step execution trace |

## CLI

| Task | Read this skill file |
|------|---------------------|
| Understand architecture / "How does X work?" | `.claude/skills/gitnexus/gitnexus-exploring/SKILL.md` |
| Blast radius / "What breaks if I change X?" | `.claude/skills/gitnexus/gitnexus-impact-analysis/SKILL.md` |
| Trace bugs / "Why is X failing?" | `.claude/skills/gitnexus/gitnexus-debugging/SKILL.md` |
| Rename / extract / split / refactor | `.claude/skills/gitnexus/gitnexus-refactoring/SKILL.md` |
| Tools, resources, schema reference | `.claude/skills/gitnexus/gitnexus-guide/SKILL.md` |
| Index, status, clean, wiki CLI commands | `.claude/skills/gitnexus/gitnexus-cli/SKILL.md` |

<!-- gitnexus:end -->

# Second Brain — quy tắc agent (LLM-Wiki)

> Cho MỌI trợ lý AI đọc file này. Bản đầy đủ: CLAUDE.md §7. (Phần trên do GitNexus quản lý — đừng sửa.)

## Ưu tiên MCP tool (BẮT BUỘC)
- Đọc kiến thức trong vault → gọi MCP tool TRƯỚC TIÊN: `read_brain` / `wiki_query`. KHÔNG `ls`/`cat`/`grep` vault thủ công, KHÔNG web-search trước khi tra vault.
- Chọn đúng server: tin công nghệ/AI/"gần đây có gì mới"/xu hướng → **tech-radar**; kiến thức cá nhân/concept/dự án → **secondbrain**.
- Trả lời từ vault → nói rõ "(Từ wiki: <tên trang>)" + trích `[[nguồn]]`.

## Báo cáo theo MẪU (BẮT BUỘC)
- Muốn tổng hợp / bản tin / đào sâu / so sánh / khuyến nghị / báo cáo ngày → gọi `wiki_ask(question, mode)` lấy `report_template` + `pages`, rồi ĐIỀN theo mẫu: giữ tiêu đề `##` và BẢNG, trích `[[nguồn]]` từng ô, KHÔNG bịa (thiếu → "chưa rõ"). mode = auto|qa|news|deepdive|daily|compare|decision.

## Ghi vault
- Kiến thức mới đáng tra lại → hỏi "Lưu vào vault không?" rồi `save_learning` / `wiki_ingest`.
- LLM CHỈ ghi `_Wiki/`. KHÔNG sửa/xoá nguồn raw (`00_Inbox/`) khi chưa hỏi.

<!-- open-knowledge:begin -->
## Open Knowledge (POC — editor, chưa đăng ký MCP)

- OpenKnowledge (v0.28+, cần Node ≥ 24) làm **EDITOR** WYSIWYG + Graph/Backlinks cho CẢ 2 vault (sidebar hiện 2 thư mục `vault/` + `radar-vault/` — chọn thư mục = switch). Scope: `.ok/config.yml` (`content.dir: .`) + `.okignore` (chỉ hiện 2 vault; giấu `00_Inbox/` raw ~2.5k file + `_Wiki/_meta/`).
- Chạy: `powershell -File scripts/openknowledge.ps1 start` → mở **http://localhost:3001**. Dừng: `... stop`. Server CRDT tự cấp cổng — không cần nhớ.
- **MCP của OpenKnowledge CHƯA đăng ký** — đọc/tra vault vẫn qua MCP `secondbrain`/`tech-radar` như quy tắc §7. SKILL.md nó tự cài (bảo agent dùng MCP chưa có) đã gỡ; muốn bật lại: `open-knowledge init` không kèm `--no-mcp` rồi `repair-skills`.
<!-- open-knowledge:end -->
