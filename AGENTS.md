<!-- gitnexus:start -->
# GitNexus — Code Intelligence

This project is indexed by GitNexus as **tech-radar-brain** (48689 symbols, 53095 relationships, 477 execution flows).

> Index stale? Run `node .gitnexus/run.cjs analyze --index-only` from the project root — it auto-selects an available runner. No `.gitnexus/run.cjs` yet? Bootstrap with `npx`, `bunx`, or `pnpm dlx` — e.g. `bunx gitnexus@latest analyze` (npm 11 npx crash; #1939).

## Always Do

- **MUST run impact before editing.** Use `impact({target: "symbolName", direction: "upstream"})` or `node .gitnexus/run.cjs impact "symbolName" --direction upstream --repo .`; report callers, processes, and risk. Never substitute grep for graph analysis.
- **MUST analyze graph changes before committing.** Use `detect_changes({scope: "all"})` (MCP) or `node .gitnexus/run.cjs detect-changes --scope all --repo .` (CLI fallback). `partial: true` or `truncated: true` is not a clean check — a zero means unseen, not unaffected; re-run it. For regression review: `detect_changes({scope: "compare", base_ref: "main"})` or `node .gitnexus/run.cjs detect-changes --scope compare --base-ref "main" --repo .`.
- MUST warn on HIGH/CRITICAL `risk` pre-edit; never use `riskSharedAxes` to waive a HIGH/CRITICAL `risk` warning. Compare File/symbol: MCP File omits axes; Graph-RAG expands File.
- **MUST treat `risk: UNKNOWN` as unresolved, not as low.** An empty caller set is not evidence the symbol is unused — it can also mean the callers are not resolvable by the index (plain-object property access, dynamic dispatch, cross-language calls). `impact` pairs `UNKNOWN` with a `riskNote` saying so. Confirm with a text search before treating the symbol as safe to change or delete; do not proceed on the strength of a zero.
- **MUST use `query({search_query: "concept"})` for concepts/flows, `context({name: "symbolName"})` for a named symbol, or `impact` for blast radius, on read-only callers, dependencies, imports, or execution flow.** Graph first; text search only for empty/`UNKNOWN`/literals.
- For security review, `explain({target: "fileOrSymbol"})` lists taint findings (source→sink flows; needs `analyze --pdg`).

## Never Do

- NEVER edit a function, class, or method before MCP/CLI impact analysis.
- NEVER ignore HIGH or CRITICAL risk warnings from impact analysis, and never read `UNKNOWN` as an all-clear — it means the walk could not answer, which is the one verdict that requires confirming by other means.
- NEVER rename symbols with find-and-replace — use `rename` which understands the call graph.
- NEVER commit before MCP/CLI graph change analysis.

## Resources

| Resource | Use for |
| --- | --- |
| `gitnexus://repo/tech-radar-brain/context` | Codebase overview, check index freshness |
| `gitnexus://repo/tech-radar-brain/clusters` | All functional areas |
| `gitnexus://repo/tech-radar-brain/processes` | All execution flows |
| `gitnexus://repo/tech-radar-brain/process/{name}` | Step-by-step execution trace |

## CLI

| Task | Read this skill file |
| --- | --- |
| Understand architecture / "How does X work?" | `.claude/skills/gitnexus-exploring/SKILL.md` |
| Blast radius / "What breaks if I change X?" | `.claude/skills/gitnexus-impact-analysis/SKILL.md` |
| Trace bugs / "Why is X failing?" | `.claude/skills/gitnexus-debugging/SKILL.md` |
| Rename / extract / split / refactor | `.claude/skills/gitnexus-refactoring/SKILL.md` |
| Tools, resources, schema reference | `.claude/skills/gitnexus-guide/SKILL.md` |
| Index, status, clean, wiki CLI commands | `.claude/skills/gitnexus-cli/SKILL.md` |

<!-- gitnexus:end -->

# Second Brain — bối cảnh chung cho MỌI agent (LLM-Wiki)

> **Nguồn sự thật chung** cho Claude Code, Antigravity/Gemini, Cursor, Windsurf, Codex. Phần GitNexus ở trên do
> GitNexus quản lý — đừng sửa. `CLAUDE.md` = bản chi tiết (lệnh đầy đủ, số đo). Claude Desktop không đọc repo →
> lấy bối cảnh qua MCP: `wiki_read(["Hướng dẫn — Lệnh & MCP tools"])`, `wiki_read(["index"])`.

## 1. Dự án trong 30 giây
"Bộ não thứ hai" theo pattern **LLM-Wiki** (Karpathy): LLM **biên dịch kiến thức MỘT LẦN** thành wiki markdown
liên kết chéo rồi giữ nó cập nhật — thay vì RAG tra lại từ đầu mỗi câu hỏi. 0 vector DB, 0 Neo4j.

| Lớp | Vị trí | Ai ghi |
|---|---|---|
| Nguồn thô (bất biến) | `vault/00_Inbox/` (+ `Daily/`, `Notes/` của người dùng) | người dùng — agent CHỈ ĐỌC |
| Wiki (tích luỹ) | `vault/_Wiki/*.md` (phẳng) + `_meta/` (index, log, persona, schema) | LLM/agent |
| Hợp đồng | `vault/_Wiki/_meta/_SCHEMA.md` — **đọc trước khi đụng `_Wiki/`** | người + LLM |

Hai vault, 1 MCP server/vault: `vault/` = kiến thức cá nhân (server **secondbrain**) · `radar-vault/` = tin
AI/IT gom mỗi đêm (server **tech-radar**, job `.github/workflows/nightly.yml`).

## 2. Bản đồ code (`tools/secondbrain/`, import `secondbrain`)
> Mô tả CHI TIẾT từng module + mọi lệnh `sb` kèm số đo/bẫy: [`docs/BAN-DO-CODE-VA-LENH.md`](docs/BAN-DO-CODE-VA-LENH.md).
| Module | Vai trò |
|---|---|
| `config.py` `llm.py` | Settings `SB_*` · MỌI LLM qua `llm.complete(prompt, task=compile\|cheap\|privacy)` + fallback chain; `llm.parse_json` bóc JSON từ output LLM |
| `vault_io.py` `embeddings.py` | Đọc/ghi note (`patch_frontmatter` sửa tại chỗ) · embed EmbeddingGemma-300M ONNX + cache theo hash |
| `wiki/` ★ | Lõi, package 14 module (`wiki.X` như cũ — `__init__` re-export): `text` tách từ + BM25 · `privacy` · `templates` mẫu báo cáo · `base` đường dẫn/log · `pages` ghi trang an toàn + index + alias · `ledger` provenance · `retrieval` `search`/`query_context` (đường truy hồi PRODUCTION) · `persona` · `memory` add/update/merge/supersede · `ingestion` ingest + vòng WiCER · `consolidation` · `maintenance` lint/gate/dream/measure · `answering` `answer` · `multihop` `answer_multihop` |
| `wikilink.py` `linking.py` | Auto-wikilink cascade T0 Aho-Corasick → T1 cổng ngữ nghĩa · gợi ý note liên quan |
| `radar/` `concepts.py` | Tech-radar, package: `feeds` crawl → `notes` chủ đề 2 lớp (tóm tắt ↔ chi tiết) → `trends` · `links` relink/alias → `topics` khớp/dedupe/merge → `pipeline` `synthesize_notes` · tự xây trang khái niệm |
| `facts.py` `errorbook.py` | Trích fact 2 pha cho ingest · sổ lỗi 7 loại → luật nhét vào prompt ingest |
| `eval.py` `ragas_eval.py` | Recall@k của đường production `query_context` (0 LLM) · A/B multihop · bench công khai · **RAGAS native** chấm câu trả lời (+ trần relevancy) |
| `repair.py` | `sb wiki repair` — vault tự sạch (0 LLM, idempotent, nightly `--apply`): alias từ thân, khối Type/Summary di sản, stub radar + MOC khái niệm · opt-in LLM `--summaries` / `--aliases` |
| `conjecture.py` `relations.py` `focus.py` `deep.py` | Giả thuyết ý tưởng (kể cả ghép theo loại lỗi) + chọn bộ nên thử (ACORN) · tiêu điểm radar · đọc sâu note thô kiểu RLM-lite |
| `cli.py` `mcp_server.py` | CLI `sb` (54 lệnh) · MCP 23 tool |

## 3. Lệnh hay dùng
```bash
uv sync --all-extras && uv run pytest && uv run ruff check .      # (--all-extras: chỉ --extra ai sẽ GỠ pytest/ruff/pypdf) PHẢI xanh trước khi báo "xong"
uv run sb wiki query|ask "<câu hỏi>"                             # truy hồi (ask cần LLM)
uv run sb wiki lint · sb wiki gate · sb wiki repair [--apply]    # sức khoẻ vault (0 LLM, repair DRY-RUN)
uv run sb wiki dedupe → sb wiki merge "<GIỮ>" "<GỘP>" [--apply]  # gộp trùng (DRY-RUN mặc định)
uv run sb wiki rename "<CŨ>" "<MỚI>" [--apply]                    # đổi tên trang sai nghĩa + redirect link
uv run sb eval qa · sb eval raw · sb eval ragas [--n N] · sb eval longctx  # đo retrieval (raw = câu hỏi lấy từ NGUỒN THÔ) · câu trả lời (LLM) · wiki vs nguồn thô
$env:SB_VAULT_PATH="radar-vault"; uv run sb radar dedupe         # lệnh radar chạy trên radar-vault
```

## 4. Quy tắc với vault (BẮT BUỘC)
- **Đọc kiến thức → MCP TRƯỚC**: `read_brain` / `wiki_query` (không `ls`/`cat`/`grep` vault, không web-search trước). Chọn server: tin công nghệ/AI/"gần đây có gì mới" → **tech-radar**; kiến thức cá nhân/concept/dự án → **secondbrain**. Trả lời từ vault → ghi "(Từ wiki: <tên trang>)" + trích `[[nguồn]]`.
- **Ngân sách ngữ cảnh**: truy hồi trả thân trang theo ngân sách (12k ký tự). Trang có `body_omitted` chỉ kèm `outline` (mục) + `links`; `body_trimmed` = chỉ mục khớp nhất + dòng `✂️ Mục chưa hiện`. Thiếu dữ kiện → `wiki_read([tên trang])` (full, đọc được cả `00_Inbox/...`), KHÔNG suy diễn từ thẻ.
- **Báo cáo theo MẪU**: tổng hợp/bản tin/đào sâu/so sánh/khuyến nghị/báo cáo ngày → `wiki_ask(question, mode)` lấy `report_template` + `pages`, điền giữ `##` và BẢNG, trích `[[nguồn]]` từng ô, thiếu → "chưa rõ". mode = auto|qa|news|deepdive|daily|compare|decision.
- **Ghi**: kiến thức mới đáng tra lại → hỏi "Lưu vào vault không?" → `save_learning`/`wiki_ingest`. Đã có trang → `wiki_update` (bổ sung); claim cũ SAI → `wiki_supersede` (cũ vào lịch sử); rồi rà `review_neighbors`.
- **Thêm NGUỒN (URL / paper / file) = capture + ingest TRONG 1 LƯỢT**: người dùng nói "thêm/add/lưu … vào vault/wiki/não" → `capture_from_url`/`capture_file` (mặc định `ingest=true` trả luôn hướng dẫn ingest) → viết trang NGAY, KHÔNG dừng ở `00_Inbox`, KHÔNG hỏi lại. Chỉ `ingest=false` khi người dùng nói rõ "chỉ lưu / đọc sau". arXiv tự lấy TOÀN VĂN; trang publisher (ACL/NeurIPS/ACM…) tự đi HTML → PDF → bản mở (Semantic Scholar/arXiv theo DOI/tiêu đề). Vẫn `fulltext: false` (trả phí thật) → kết quả có `verify_required`: web search bản MỞ (arXiv/OpenReview/trang tác giả) → `capture_from_url` lại; không có → kiểm chứng từng claim bằng ≥1 nguồn độc lập, claim chưa kiểm chứng để trong `> [!warning] Chưa kiểm chứng (nguồn trả phí)`. Note cũ chỉ có tóm tắt: `sb capture upgrade --apply` (nightly) — kết quả `upgraded` kèm `pages` → `wiki_read` rồi `wiki_update` từng trang.
- **Người dùng DÁN nội dung** (tài liệu, bản thảo, đặc tả) → `capture_text(content=<nguyên văn>)` TRƯỚC — lưu nguồn thô bất biến (chống trùng theo hash). KHÔNG `wiki_save` thẳng nội dung dán: không có nguồn thì `source_coverage` không đo được trang tách đã BỎ SÓT gì → agent hoặc bỏ sót, hoặc dồn hết vào 1 trang cho chắc (đúng ca ERCF 2026-10-03).
- **Tách không trùng:** mỗi ý ở ĐÚNG MỘT trang; trang khác `[[link]]` tới. Server từ chối trang > 25.000 ký tự, trang chép ≥3 câu nguyên văn của trang khác, alias trùng tên trang đã có, ≥5 số đo không có nguồn thô (số nội bộ → callout `> [!note] Kết quả nội bộ`), tên trang = nguyên tiêu đề paper, trang thứ hai cho cùng một paper, trang vỏ <10 từ văn xuôi dù có nguồn, và trang thứ hai cùng tên lõi + chung nguồn (`X` vs `X (MRL)`). **Không xoá/đổi tên file trang bằng filesystem** — dùng `sb wiki merge|rename|archive`; lint `vanished_pages` bắt trang biến mất ngoài tool.
- **Trang viết từ nguồn** (`wiki_save`): `title` = TÊN KHÁI NIỆM (viết HOA nguyên tiêu đề paper → bị TỪ CHỐI) + `type` concept|entity + `summary` 1 dòng + `sources=[note thô]` (URL cũng được — server tự capture rồi trả `next_step` bắt đọc nguồn và viết lại) + `aliases`; CHỈ điều nguồn nói (kiến thức nền → ghi rõ hoặc bỏ); giữ nguyên số liệu/công thức/bảng; paper đủ vấn đề → phương pháp → thí nghiệm → hạn chế; `## Liên quan` chỉ trang THẬT SỰ liên quan. Xong → báo danh sách trang + điều nguồn chưa có.
- **WIKI CHỈ LINK WIKI**: `[[...]]` chỉ cho trang `_Wiki/`. Trích nguồn thô = link URL gốc `[Nhãn](https://…)`; `sources:` = slug trơn. `write_page`/`repair` tự chuyển link `[[00_Inbox/...]]` → URL, nên đừng "sửa lại" thành wikilink. Note radar miễn luật này.
- LLM CHỈ ghi `_Wiki/`. KHÔNG sửa/xoá nguồn raw khi chưa hỏi. Note nhạy cảm không gửi cloud LLM.
- Gộp/xoá/archive trang: luôn DRY-RUN trước, người duyệt rồi mới `--apply`.

## 5. Quy ước code
- Diễn giải tiếng Việt; định danh code + thuật ngữ giữ tiếng Anh. Type hints, ruff (line 100), import nặng lười trong hàm.
- Test **monkeypatch thuộc tính module** (`llm.complete`, `embeddings.embed`, `wiki.search`…) → code phải gọi qua module (`llm.complete(...)`), ĐỪNG `from .llm import complete` ở chỗ bị patch (test vẫn xanh nhưng gọi model thật).
- Trong package `wiki/`: 5 hàm SEAM (`search`, `load_persona`, `_page_vectors`, `_judge_answerable`, `_frontier_vectors`) LUÔN gọi qua package `_w.X` (`from .. import wiki as _w`), kể cả trong cùng module — test patch `wiki.X`. Thêm hàm mới bị test patch từ trong wiki → thêm vào nhóm SEAM. Module mới: đặt đúng tầng (text/privacy/templates → base → pages → ledger → retrieval → persona → memory → ingestion → consolidation → maintenance → answering → multihop), không import ngược tầng.
- Sửa vài field frontmatter: `vault_io.patch_frontmatter` (tại chỗ, thay cả khối list kể cả `- x` sát lề). Ghi cả note: `save_note` (giữ thứ tự field, `type:` dòng đầu — đã bỏ sort key 2026-09-19).
- Gộp/đổi tên trang: `sb wiki merge` (tên cũ + alias thành alias trang giữ) / `sb wiki rename` (tên cũ SAI nghĩa → KHÔNG giữ alias). Cả hai redirect mọi cách viết link (`:`↔`-`, hoa/thường). Thử trên BẢN SAO vault trước.
- In tiêu đề trang qua Rich: `cli._wl(title)` / `rich.markup.escape` — không thì `[[qmd]]` in ra `[]`.
- Eval phải đo **đường production** (`query_context`/`answer`), không chỉ `search`; chạy trên bản sao vault (đường đọc có ghi log/refine).
- Commit: `feat/fix/docs/refactor/chore:` + mô tả "tại sao". Không commit `.env`. Hook `.githooks/pre-commit` chạy `sb wiki gate`.

## 6. Môi trường & bẫy đã biết
- Windows; repo CRLF trên đĩa (`core.autocrlf`) — diff git vẫn sạch.
- **`git worktree` hỏng** ở repo này: tên file `radar-vault/` vượt MAX_PATH → đừng dùng agent `isolation: worktree`.
- GitNexus: index dựng lại 2026-09-18 (`node .gitnexus/run.cjs analyze --force`, 48.8k node) → `impact`/`context` chạy; full-text (FTS) build lỗi `File.file_fts` kể cả `--repair-fts` → `query` theo từ khoá yếu. GitNexus KHÔNG thấy lời gọi qua thuộc tính package (`wiki.X(...)` từ cli/mcp_server/web_bridge/eval) → caller đó bị thiếu / `risk: UNKNOWN`: luôn xác nhận thêm bằng `grep -rn "wiki\.<tên>("`.
- `is_sensitive_note` khớp chuỗi `_sensitive`/`secret` trong **tên THƯ MỤC của đường dẫn tuyệt đối** (không xét tên file — tiêu đề tin kiểu "Secret Service" không oan) → vault đặt dưới thư mục tên như vậy sẽ bị coi là nhạy cảm toàn bộ (test: đừng đặt tmp dir/tên test chứa `sensitive`). Quét nội dung BỎ giá trị mẫu README (`your-api-key`, `YOUR_X_KEY`, `xxxx`, tên biến env, token bịa dãy `abcdef`/`123456`) — radar từng bị loại oan 28 tin vì vậy.
- Python heredoc qua Git Bash làm hỏng `\n` trong chuỗi — sửa code bằng tool Edit/Write, không qua heredoc.

## 7. Trạng thái & việc còn mở (cập nhật 2026-09-19, đợt 4 "vault dễ query nhất")
**Số đo hiện tại:** `sb eval qa` (40 câu = 22 cũ + 18 câu KHÓ `probe`) recall 87.5% @1 · 100% @3/@5/@8; `sb eval raw` (40 câu lấy từ CHỮ NGUỒN THÔ — không thiên vị self-test) nguyên văn hit@1 100% · nhớ mang máng 60,0% @1 / 80,0% @5; hạng
trang-gold đầu tiên @1 95.0% · MRR 0.971 (trước đợt 4: 80.0% · 0.870 — docs/eval/bench-name-bonus.md) ·
`sb eval ragas` (2026-09-20, 20 câu, ĐÃ đo trên payload có ngân sách) answer_rate 1.00 · faithfulness 0.982 ·
answer_relevancy 0.817 (= 88% trần 0.929) · context_precision 0.856 · context_recall 1.000 — cắt ngữ cảnh làm
context tốt LÊN (precision 0.813→0.856, recall 0.933→1.000), chất lượng trả lời giữ nguyên. Gate: 1866 trang,
0 link gãy/YAML hỏng/deep-link gãy. 442 test xanh. Vault cá nhân: 0 link thân→`00_Inbox`, 0 `sources` dạng wikilink (§quy ước wiki-chỉ-link-wiki). Lint cả 2 vault: 0 orphan · 0 link gãy · 0 thiếu aliases/summary · 0 note nhạy cảm oan. `sb wiki
repair` cả 2 vault = 0 việc. Còn (cần NGƯỜI): 6 trang khái niệm tự sinh 0 nguồn (liệt kê ở `Bản đồ — Khái niệm tự
xây từ radar`) + 6 trang write-back `draft` ở vault cá nhân.

**Truy hồi (đợt 4):** văn bản search của trang = TÊN (tiêu đề + aliases) + summary + thân; embed = tên + summary +
đầu thân (bỏ H1). `retrieval._name_bonus`: query nhắc ĐỦ tên/alias 1 trang → sàn `_MENTION`=0.5 (longest-match;
A/B HotpotQA +1pp hit@1, VI/JA không đổi, 1.0 thì tụt) — `sb eval bench` dùng CHUNG hàm. Vì vậy **alias/summary
đúng = truy hồi đúng**: thêm alias bản dịch/viết tắt thật khi viết trang; alias sai gây kéo nhầm → blocklist.
Viết tắt chỉ resolve theo TÊN/alias thật (`AliasMap.names`, `_acro_lookup`) — trước đó `[[CoQA dataset]]` bị coi là
link tới trang có chữ cái đầu khớp. `sb wiki fix-links` redirect link gãy khi đích rõ duy nhất, còn lại gỡ.

**Nguồn vào:** capture arXiv lấy TOÀN VĂN + chống trùng theo nguồn (bản chỉ-abstract được nâng cấp tại chỗ);
`capture_from_url`/`capture_file` MCP mặc định ingest cùng lượt; `wiki_save` nhận `type`/`summary`, chuẩn hoá
`sources` về `[[slug|nhãn]]`, ghi đè thân có guard (thân mới < 40% cũ → từ chối). Note radar (tag `type/radar`)
không bị repair đòi summary/alias (pipeline radar viết lại mỗi đêm).

**Vault TỰ SẠCH (không cần dọn tay):** job đêm (`.github/workflows/nightly.yml`) chạy
`sb wiki repair --apply` (0 LLM, idempotent — lần 2 luôn "0 việc") cho cả 2 vault rồi `sb wiki gate`. Repair lo:
source_count · alias trong dòng `Aliases:` của thân → frontmatter (GỘP, qua bộ lọc + `_meta/_data/blocklist.txt`
— alias đã gỡ vì chung chung ghi vào đây để KHÔNG quay lại) · khối `Type/Summary/Aliases` di sản (mọi hoa/thường,
dạng `- **Type:**`; chỉ khi CẢ khối là key di sản; `Summary` giữ thành đoạn văn; link chỉ nằm trong dòng bị gỡ →
chuyển xuống `## Liên quan`) · stub radar (summary/alias an toàn từ trang đầy đủ, deep-link tới trang đã gộp → chủ
mới) · `Bản đồ — Khái niệm nền` (MOC mọi stub, chỉ ghi khi danh mục đổi). `merge`/`rename` tự sửa deep-link
`obsidian://` ở vault anh em; gate chặn deep-link gãy. `write_page` ghi đè thân GIỮ summary/review_by/alias cũ.
`sb wiki repair --aliases` (opt-in LLM): đề xuất tên khác cho concept/entity CHƯA rà (key `aliases` vắng) → lọc
(`_alias_ok`: không tên trang khác/blocklist, viết tắt ≤3 ký tự phải có trong trang, duy nhất, cosine ≥ 0.60) →
DUYỆT danh sách trước khi `--apply` (đợt 2026-09-19: 78/194 trang có alias, bỏ tay 12 alias sai/chung chung).
`aliases: []` = ĐÃ RÀ, không có tên khác thật → lint thôi báo; trang archived không bị báo thiếu meta.

**Radar crawl:** dedup theo `source:` của tin trong 00_Inbox (+ `.radar_seen.json` chỉ là cache, KHÔNG version,
CI thôi `git add -f`) · `capture._unique_path` coi tên chỉ khác hoa/thường là trùng (CI Linux từng đẻ cặp
`…_Without_AI`/`…_without_AI` → Windows chồng file). Merge nightly có xung đột trang radar: nhận bản nightly rồi
PHÁT LẠI `sb radar merge` (union dedup theo dòng) thay vì sửa tay từng hunk.

**Obsidian Web Clipper:** template `docs/web-clipper/second-brain.json` (→ `00_Inbox/`, đủ schema, tên có ngày) —
hướng dẫn `docs/web-clipper.md`. Clip bằng template GỐC (`Clippings/`, không status/confidence) vẫn hợp lệ:
`vault_io.INBOX_DIRS`/`inbox_files` (sync, ingest) + `validate` chỉ đòi
`created`+`source` cho clip.

**Đã xong:** RAGAS native (chỉ wiki; naive-RAG đã gỡ) + trần relevancy · sửa `query_context` index-first (recall
@5 50%→100%) · tách `wiki.py`/`radar.py` thành package + gỡ trùng (BM25, vòng WiCER, prompt trả lời, resolver
tiêu đề) · vault: summary đủ, aliases đủ (từ thân + LLM có duyệt), 14 gộp vault + 25 gộp radar, 2 trang đổi tên
đúng nghĩa (`CLAUDE.md (tệp quy tắc agent)`, `HM-RAG (…)`) — chi tiết `docs/vault-review.md`. Privacy precision:
bỏ chữ mẫu README + số thẻ kiểm độ dài theo mạng (SĐT mẫu 13 số đầu 55 từng bị coi là Mastercard).

**Đợt NeurIPS 2026 (2026-12-02) — số đo đáng nhớ:**
- Golden sinh từ CHỮ WIKI thiên vị wiki: hit@1 97.5%. Golden sinh từ NGUỒN THÔ (`sb eval golden --from-raw` → `docs/eval/golden_raw.jsonl`, 40 câu nháp, vài câu hỏi nội dung ngoài lề cần duyệt): hit@1 40.0% · @3 72.5% · @5 75.0%. Trang ERCF hay chen top câu không liên quan — cần điều tra.
- `sb eval longctx` (wiki vs đọc thẳng nguồn thô của trang gold): golden-wiki 1.000 vs 0.643; golden-thô 0.500 vs 0.900 (wiki trả lời 55%). Lý do chính: trang cũ biên dịch MỘT lời gọi chỉ phủ 28–48% fact.
- Biên dịch ĐỆ QUY (RLM, nguồn ≥40 fact): độ phủ fact 34.7% → 69.6% TB trên 3 paper, số liệu giữ 52% → 81%; đổi lại ~13 lời gọi tuần tự (chậm 4–18×). Trang cũ chưa được recompile.
- Chọn trang bổ trợ (xMemory): radar-vault 9 → 0 trang gần trùng trong phần thân/10 câu; vault cá nhân không đổi (gold có thân 44/46).
- Luật học (MemSkill, `sb wiki errorbook --evolve`): 1 luật đạt (+0.056 độ phủ trên 3 bộ fact, chạy bằng model dự phòng vì hết quota) đã bật; `--disable-rule <id>` để rollback.

**Cập nhật = SỬA TẠI CHỖ (OKF, 2026-12-03):** thông tin mới về trang đã có được LLM viết lại VÀO ĐÚNG MỤC
(`wiki.integrate_page` / `merge_page(integrate=True)`), không nối `## Cập nhật [ngày]`; lịch sử nằm ở log.md
(`**Update**`). Mọi bản viết lại qua `rewrite_guard` 0-LLM (cấm co ngắn <85%, rơi số liệu cũ, bịa số, mất
[[link]], rơi >25% từ khoá); bị chặn / LLM lỗi → lùi về nối thêm (không mất tin). Trang sẽ vượt 25k ký tự →
ý mới thành TRANG CON `<trang> — <heading>` link 2 chiều. MCP `wiki_update` dưới IDE agent trả
`integrate_required` (agent viết lại rồi `wiki_save`); `wiki_save` ghi đè trả `rewrite_warning` nếu rơi số/link.
`sb wiki recompile --integrate` (đổi tên từ `--append`), `sb wiki fold-updates [--apply]` gộp mục 'Cập nhật' cũ:
37/54 trang đã gộp; 17 trang còn lại bị cổng chặn đúng (LLM làm rơi số liệu / mất [[link]]) → giữ nguyên,
nightly thử lại 10 trang/đêm. Radar 2026-12-03: `dedupe --judge --apply` gộp 33 cặp chủ đề trùng (−66 file,
0 link gãy); cổng chặn gộp nếu trang sau gộp vượt 25k ký tự. Nightly mới chạy `radar dedupe --judge`,
`wiki dedupe --judge`, `wiki fold-updates`. Model: `.env` = Gemini 3.8-flash (compile) + Groq gpt-oss (cheap +
dự phòng xen kẽ Gemini) — nightly KHÔNG còn ép model cũ. Radar: `sb radar dedupe --judge
[--apply]` — LLM phán từng cặp cosine (cosine nhầm: cặp 0.956 'Trình duyệt…' ↔ 'Công cụ lập trình' là 2 chủ đề).
Test: conftest chặn `llm.complete` thật (test nào cần LLM tự monkeypatch).

**Còn mở (theo thứ tự ưu tiên):**
1. Golden set 22 câu toàn `draft` (chỉ 3 multi-hop) → mở rộng + duyệt để số eval có sức nặng (`sb eval golden`).
2. ✅ 2026-10-04: 15 trang khái niệm tự sinh đều đã có nguồn (Wikipedia/arXiv/bài gốc), `grow_concepts` nay chỉ viết
   TỪ bài nguồn đúng chủ đề, `sb radar reground` (nightly) gắn nguồn cho trang cũ; 6 bản nháp write-back (Blockchain,
   Cryptocurrency, DeFi, Memcached, Orca (ADE), Sakana Fugu → tách 3 trang) viết lại từ nguồn, đối chiếu từng số.
3. `cli.py` (~1.4k dòng) còn lặp boilerplate Typer; `lint()` ~120 dòng nên tách thành danh sách rule.
