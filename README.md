# Second Brain — LLM-Wiki

> 🟢 **Người mới / không rành kỹ thuật?** Cài 1 lần: double-click **`CAI-DAT.bat`** → wizard tự cài + kết nối **Obsidian** (bản đồ kiến thức) & **Claude Desktop** (chat với bộ não). Hằng ngày: chat với AI ("trong bộ não có gì về X?") hoặc bấm shortcut **🧠 Bộ Não** mở bản đồ kiến thức trong Obsidian. KHÔNG cần terminal. Chi tiết: [**Hướng dẫn dễ hiểu nhất**](docs/huong-dan-don-gian.md) (5 phút).
> · 📎 **Lưu bài web 1 phím** vào bộ não bằng [Obsidian Web Clipper](https://microsoftedge.microsoft.com/addons/detail/obsidian-web-clipper/eigdjhmgnaaeaonimdklocfekkaanfme): [**cách cài + template**](docs/web-clipper.md).
> · 🤖 Dùng trên **nhiều AI** (Antigravity/Claude/Claude Code/Cursor…): [**Cách dùng đa-client**](docs/cach-su-dung-da-client.md).
> · 🖥️ **Giao diện web cục bộ** (Next.js): [`web/`](web/) — `cd web && npm install && npm run dev` → localhost:8765. Tab **Trò chuyện** có trí nhớ 3 tầng + 4 chế độ (Trò chuyện/Học/Nghiên cứu/Kế hoạch) + 2 toggle nâng cao **🔎 Đa bước** (multihop) & **🎯 Chính xác cao** (rerank); tạo note 7 loại + thêm nguồn + duyệt + graph + radar.
> · 🔧 Hiểu sâu [**luồng chi tiết từng pipeline**](docs/luong-chi-tiet.md) (sơ đồ + code).
> · ⚠️ Biết trước [**điểm yếu & giới hạn**](docs/diem-yeu-va-gioi-han.md) (trung thực, không tô hồng).

Một **Obsidian Vault** + lớp **wiki do LLM tự bảo trì**. Thay vì RAG tra-cứu-lại tài liệu trên
mỗi câu hỏi, LLM **biên dịch kiến thức MỘT LẦN** vào wiki markdown liên kết chéo (`vault/_Wiki/`)
rồi giữ luôn cập nhật — cross-reference có sẵn, mâu thuẫn đã gắn cờ, synthesis phản ánh mọi nguồn.

> Pattern: [Karpathy "LLM Wiki"](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) ·
> tinh thần Vannevar Bush "Memex" (1945). **Bạn** lo tìm nguồn + hỏi câu đúng;
> **LLM** lo tóm tắt, liên kết chéo, ghi sổ.

---

## Kiến trúc — 3 lớp, 3 thư mục

```
vault/
├── 00_Inbox/     ← RAW: thả MỌI nguồn vào đây (bất biến, LLM chỉ đọc)
├── _Wiki/        ← WIKI: bộ não LLM sở hữu (tổ chức bằng [[link]], không bằng folder)
│   ├── *.md         # trang concept/entity KIẾN THỨC (synthesis liên kết chéo)
│   └── _meta/       # file HỆ THỐNG (tách riêng, lọc khỏi graph view)
│       ├── _SCHEMA.md   # hợp đồng bảo trì wiki
│       ├── _Persona.md  # hồ sơ chủ nhân → "AI của [Tên]"
│       ├── index.md     # catalog mọi trang (đọc đầu tiên khi query)
│       └── log.md       # nhật ký: ## [date] ingest|query|lint|save | ...
└── _Templates/   ← scaffold (tùy chọn)
```

| Lớp | Ai sửa |
|---|---|
| **Raw sources** (`00_Inbox/`) | người curate; **LLM chỉ đọc** |
| **Wiki** (`_Wiki/`) | **LLM sở hữu hoàn toàn** |
| **Schema** (`_Wiki/_meta/_SCHEMA.md` + `CLAUDE.md`) | người + LLM co-evolve |

**0 Neo4j, 0 vector DB** — ở quy mô vừa, `index.md` + hybrid search (BM25 + cosine local) là đủ.

---

## Cài đặt

```bash
uv run sb setup                    # WIZARD 1 lệnh: chọn AI + dán key → .env, tải model, MCP config, mở Obsidian
```
Hoặc từng bước:
```bash
# 1. Tooling (Python 3.11+ qua uv)
uv sync --extra ai                 # base + litellm (ingest) + fastembed (search/link)

# 2. Model embedding cho search/auto-link (local, chạy 1 lần)
uv run python scripts/fetch_embed_model.py

# 3. Tạo cấu trúc vault
uv run sb init --create            # 00_Inbox + _Wiki + _Templates

# 4. Mở thư mục vault/ bằng Obsidian (xem docs/plugin-setup.md để cài plugin)
```

### Chọn "bộ não" LLM (chỉ cần cho `ingest` — tổng hợp nguồn)
```bash
cp .env.example .env               # rồi sửa SB_LLM_MODEL:
```
| Lựa chọn | Chi phí | Ghi chú |
|---|---|---|
| `ollama/qwen3` | **miễn phí**, offline | cần cài [Ollama](https://ollama.com) + `ollama serve` |
| `gemini/gemini-3.5-flash` | rẻ (cần `GEMINI_API_KEY`) | nhanh, đủ tốt cho synthesis |
| `antigravity` | 0đ thêm | khi chạy trong Antigravity IDE qua MCP |

> Search / lint / index / link / capture **không cần LLM** — chạy được ngay, $0.

---

## Cách dùng — vòng capture → ingest → query → lint

```bash
# 1. CAPTURE nguồn raw → 00_Inbox (bất biến)
uv run sb capture url https://...            # web article → markdown
#   hoặc bấm Obsidian Web Clipper trên trình duyệt (template: docs/web-clipper/second-brain.json
#   → 00_Inbox/; template gốc → Clippings/ cũng được nạp) — xem docs/web-clipper.md

# 2. INGEST: LLM tổng hợp nguồn → trang wiki + index + log  (cần LLM)
uv run sb wiki ingest --folder 00_Inbox      # batch (bỏ qua nguồn chưa đổi → tiết kiệm token)
uv run sb wiki ingest vault/00_Inbox/x.md    # một nguồn
uv run sb wiki ingest x.md --verify          # WiCER: kiểm chứng fact không bị mất khi tổng hợp (opt-in, tốn thêm token)

# 3. QUERY: hỏi dựa trên wiki (hybrid search xếp hạng + index.md bù trang sót, 0 LLM ở khâu tìm)
uv run sb wiki query "câu hỏi của bạn"       # trả về trang liên quan
uv run sb wiki ask "câu hỏi của bạn"         # LLM tổng hợp câu trả lời + trích nguồn (cần LLM)
uv run sb wiki search "từ khoá"              # BM25 + cosine thuần
echo "<nội dung>" | uv run sb wiki save "Tên trang"   # lưu câu trả lời thành trang wiki

# 4. LINT: kiểm tra sức khoẻ wiki định kỳ (0 LLM)
uv run sb wiki lint     # mâu thuẫn · orphan · broken link · thiếu cross-ref · nên tạo trang
uv run sb wiki gate     # CỔNG pre-commit: YAML hỏng · [[link]] gãy · link chéo vault gãy · trùng hoa/thường
uv run sb wiki repair   # TỰ DỌN (0 LLM, job đêm chạy sẵn): alias, khối Type/Summary cũ, stub radar — DRY-RUN, --apply để ghi
uv run sb wiki repair --aliases   # (LLM) đề xuất tên khác cho trang chưa có alias — duyệt rồi --apply
uv run sb wiki dedupe   # trang trùng nghĩa → `sb wiki merge` / `sb wiki rename` (DRY-RUN mặc định)
```

> **Cách đơn giản nhất:** không cần gõ lệnh — chỉ cần **nói chuyện với AI agent** (Claude Code /
> Antigravity): *"tổng hợp bài này vào não"*, *"tra trong não xem có gì về X"*. Agent tự đọc/viết
> `_Wiki/`, bạn mở Obsidian xem graph + đọc trang.

**MCP tools (15):** `read_brain` · `reflect_to_brain` · `save_learning` · `list_notes` ·
`wiki_ingest` · `wiki_query` · `wiki_ask` · `wiki_read` · `wiki_save` · `wiki_update` ·
`wiki_supersede` · `wiki_lint` · `wiki_dream` · `conjecture_brief` · `conjecture_save` · `radar_focus` · `radar_focus_feedback` · `capture_from_url` · `capture_file`.

---

## Hiệu quả & chi phí

- **Truy hồi trên câu hỏi KHÔNG tự-sinh** (`sb eval raw`, 40 câu cắt từ chữ của chính note thô, gold = trang trích nguồn đó): dán NGUYÊN VĂN câu trong nguồn → **top-1 100%**; hỏi kiểu **nhớ mang máng** (bỏ ~35% số từ) → **top-1 60,0% · top-5 80,0%**. Thước khắt khe hơn golden bên dưới, dựng riêng để lộ mức lạc quan của self-test ([raw-probe-report.md](docs/eval/raw-probe-report.md)).
- **Truy hồi** (`sb eval qa`, đường production `query_context`, 40 câu golden gồm 18 câu khó hỏi bằng bản dịch/viết tắt/tên ngắn): trang đúng đứng **top-1 95.0% · top-3 100%** (MRR 0.971, trước đợt tối ưu 80.0%) — [report.md](docs/eval/report.md), [bench-name-bonus.md](docs/eval/bench-name-bonus.md).
- **Câu trả lời** (`sb eval ragas`, RAGAS native, 20 câu): answer_rate **1.0** · faithfulness **0.982** · answer relevancy **0.817** (= 88% trần đo được 0.929 của embedding) · context precision **0.856** · context recall **1.000** ([ragas-report.md](docs/eval/ragas-report.md)). Đo SAU khi cắt ngữ cảnh theo ngân sách: context tốt lên (precision 0.813→0.856, recall 0.933→1.000) trong khi trả lời giữ chất.
- **Wiki vs naive RAG** (đo 2026-07, code baseline đã gỡ — xem git history): compiled wiki **95.7%** vs naive RAG **34.8%** recall@8, kể cả khi naive dùng hybrid + reranker → gap là *paradigm*. Bench công khai HotpotQA/XQuAD/JSQuAD ở [eval/](docs/eval/).
- **Token:** chỉ `ingest` tốn LLM; ledger bỏ qua nguồn không đổi; embedding local $0.
- Chi tiết: `sb wiki measure --report` · `uv run python scripts/bench_wiki_scale.py`.

## Tài liệu
- 👉 **[docs/huong-dan-tong-quan.md](docs/huong-dan-tong-quan.md)** — **bắt đầu từ đây** nếu bạn mới: giải thích toàn bộ ứng dụng từ số 0 (làm gì, phương pháp, thiết kế hệ thống, cách dùng, thuật ngữ).
- 📘 **[docs/GIAI-THICH-TOAN-BO-DU-AN.md](docs/GIAI-THICH-TOAN-BO-DU-AN.md)** — **bản đồ TOÀN BỘ dự án từng phần** (engine + web + MCP + cài đặt + kiểm chứng + test) kèm **nguồn ý tưởng** cho từng kỹ thuật.
- **[CLAUDE.md](CLAUDE.md)** — schema cho AI agent (kiến trúc, lệnh, quy ước, guardrails).
- **[vault/_Wiki/_meta/_SCHEMA.md](vault/_Wiki/_meta/_SCHEMA.md)** — hợp đồng bảo trì wiki. Đọc trước khi sửa `_Wiki/`.
- [docs/mcp-setup.md](docs/mcp-setup.md) — **cài MCP cho Claude Code / Antigravity / Cursor / Claude Desktop / Windsurf**.
- [docs/BAN-DO-CODE-VA-LENH.md](docs/BAN-DO-CODE-VA-LENH.md) — mô tả chi tiết từng module + mọi lệnh `sb` kèm số đo ·
- [docs/cong-cu-ngoai-da-can-nhac.md](docs/cong-cu-ngoai-da-can-nhac.md) — công cụ ngoài đã xét (ponytail, agent-skills, graphify, OmniRoute, headroom) + nơi token thật sự đi ·
- [docs/KIEN-TRUC-PHUONG-PHAP.md](docs/KIEN-TRUC-PHUONG-PHAP.md) — từng luồng/phương pháp đến bản chất · [docs/luong-chi-tiet.md](docs/luong-chi-tiet.md) — luồng chi tiết (mermaid + tên hàm) · [docs/plugin-setup.md](docs/plugin-setup.md) — cài plugin · [docs/SECURITY_POLICY.md](docs/SECURITY_POLICY.md) — privacy.
- **Báo cáo:** [measurement-report.md](docs/measurement-report.md) (hiệu quả) · [noise-verification.md](docs/noise-verification.md) (kiểm chứng "dư thừa → kém", −14.5đ recall).

## Phát triển
```bash
uv run pytest && uv run ruff check .    # 442 test xanh
git config core.hooksPath .githooks    # bật cổng pre-commit `sb wiki gate` (wizard tự làm)
```
Code: `tools/secondbrain/` — `wiki/` (lõi LLM-Wiki, 14 module) · `radar/` (tin công nghệ) · `eval.py` +
`ragas_eval.py` (đo) · `cli.py` / `mcp_server.py` / `web_bridge.py` (3 mặt tiền). Bối cảnh cho AI agent: [AGENTS.md](AGENTS.md).
Stack: Python 3.11 · uv · Typer/Rich · python-frontmatter · litellm · fastembed · pytest/ruff.
