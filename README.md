# Second Brain — LLM-Wiki

> 🟢 **Người mới / không rành kỹ thuật?** Cài 1 lần: double-click **`CAI-DAT.bat`** → wizard tự cài + kết nối **Obsidian** (bản đồ kiến thức) & **Claude Desktop** (chat với bộ não). Hằng ngày: chat với AI ("trong bộ não có gì về X?") hoặc bấm shortcut **🧠 Bộ Não** mở bản đồ kiến thức trong Obsidian. KHÔNG cần terminal. Chi tiết: [**Hướng dẫn dễ hiểu nhất**](docs/huong-dan-don-gian.md) (5 phút).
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
#   (hoặc kéo thả file / dùng Obsidian Web Clipper vào 00_Inbox/)

# 2. INGEST: LLM tổng hợp nguồn → trang wiki + index + log  (cần LLM)
uv run sb wiki ingest --folder 00_Inbox      # batch (bỏ qua nguồn chưa đổi → tiết kiệm token)
uv run sb wiki ingest vault/00_Inbox/x.md    # một nguồn
uv run sb wiki ingest x.md --verify          # WiCER: kiểm chứng fact không bị mất khi tổng hợp (opt-in, tốn thêm token)

# 3. QUERY: hỏi dựa trên wiki (index-first, 0 LLM ở khâu tìm)
uv run sb wiki query "câu hỏi của bạn"       # trả về trang liên quan
uv run sb wiki ask "câu hỏi của bạn"         # LLM tổng hợp câu trả lời + trích nguồn (cần LLM)
uv run sb wiki search "từ khoá"              # BM25 + cosine thuần
echo "<nội dung>" | uv run sb wiki save "Tên trang"   # lưu câu trả lời thành trang wiki

# 4. LINT: kiểm tra sức khoẻ wiki định kỳ (0 LLM)
uv run sb wiki lint     # mâu thuẫn · orphan · broken link · thiếu cross-ref · nên tạo trang
```

> **Cách đơn giản nhất:** không cần gõ lệnh — chỉ cần **nói chuyện với AI agent** (Claude Code /
> Antigravity): *"tổng hợp bài này vào não"*, *"tra trong não xem có gì về X"*. Agent tự đọc/viết
> `_Wiki/`, bạn mở Obsidian xem graph + đọc trang.

**MCP tools (15):** `read_brain` · `reflect_to_brain` · `save_learning` · `list_notes` ·
`wiki_ingest` · `wiki_query` · `wiki_ask` · `wiki_read` · `wiki_save` · `wiki_update` ·
`wiki_supersede` · `wiki_lint` · `wiki_dream` · `capture_from_url` · `capture_file`.

---

## Hiệu quả & chi phí

- **Search:** vault thật ~89 trang → recall@5 **100%** self-test (lạc quan), latency **~172ms**; **golden 23 câu → A2 recall@8 95.7%** (multi-hop 100%).
- **Eval A/B:** compiled wiki **95.7%** vs naive RAG **34.8%** @k=8 — naive + hybrid + reranker vẫn ≤34.8% → gap là *paradigm* (bench công khai HotpotQA/XQuAD/JSQuAD ở [eval/](docs/eval/); [report.md](docs/eval/report.md)).
- **Token:** chỉ `ingest` tốn LLM; ledger bỏ qua nguồn không đổi; embedding local $0.
- Chi tiết: `sb wiki measure --report` · `uv run python scripts/bench_wiki_scale.py`.

## Tài liệu
- 👉 **[docs/huong-dan-tong-quan.md](docs/huong-dan-tong-quan.md)** — **bắt đầu từ đây** nếu bạn mới: giải thích toàn bộ ứng dụng từ số 0 (làm gì, phương pháp, thiết kế hệ thống, cách dùng, thuật ngữ).
- 📘 **[docs/GIAI-THICH-TOAN-BO-DU-AN.md](docs/GIAI-THICH-TOAN-BO-DU-AN.md)** — **bản đồ TOÀN BỘ dự án từng phần** (engine + web + MCP + cài đặt + kiểm chứng + test) kèm **nguồn ý tưởng** cho từng kỹ thuật.
- **[CLAUDE.md](CLAUDE.md)** — schema cho AI agent (kiến trúc, lệnh, quy ước, guardrails).
- **[vault/_Wiki/_meta/_SCHEMA.md](vault/_Wiki/_meta/_SCHEMA.md)** — hợp đồng bảo trì wiki. Đọc trước khi sửa `_Wiki/`.
- [docs/mcp-setup.md](docs/mcp-setup.md) — **cài MCP cho Claude Code / Antigravity / Cursor / Claude Desktop / Windsurf**.
- [docs/KIEN-TRUC-PHUONG-PHAP.md](docs/KIEN-TRUC-PHUONG-PHAP.md) — từng luồng/phương pháp đến bản chất · [docs/luong-chi-tiet.md](docs/luong-chi-tiet.md) — luồng chi tiết (mermaid + tên hàm) · [docs/plugin-setup.md](docs/plugin-setup.md) — cài plugin · [docs/SECURITY_POLICY.md](docs/SECURITY_POLICY.md) — privacy.
- **Báo cáo:** [measurement-report.md](docs/measurement-report.md) (hiệu quả) · [noise-verification.md](docs/noise-verification.md) (kiểm chứng "dư thừa → kém", −14.5đ recall).

## Phát triển
```bash
uv run pytest && uv run ruff check .    # 302 test xanh
```
Stack: Python 3.11 · uv · Typer/Rich · python-frontmatter · litellm · fastembed · pytest/ruff.
