# Second Brain — Hướng dẫn tổng quan (cho người mới hoàn toàn)

> Tài liệu này giải thích **toàn bộ ứng dụng** từ số 0: nó làm gì, vì sao, phương pháp ra sao,
> thiết kế hệ thống thế nào, dùng thế nào. Không cần biết trước gì về AI hay lập trình.
> Đọc xong là hiểu cả bức tranh.

---

## Mục lục
1. [Ứng dụng này là gì? (giải thích bằng đời thường)](#1-ứng-dụng-này-là-gì)
2. [Vấn đề nó giải quyết](#2-vấn-đề-nó-giải-quyết)
3. [Phương pháp cốt lõi: "LLM-Wiki"](#3-phương-pháp-cốt-lõi-llm-wiki)
4. [Vì sao không dùng cách phổ biến (RAG)?](#4-vì-sao-không-dùng-rag)
5. [Kiến trúc hệ thống: 3 lớp](#5-kiến-trúc-hệ-thống-3-lớp)
6. [Cấu trúc thư mục](#6-cấu-trúc-thư-mục)
7. [Ba thao tác chính: Ingest · Query · Lint](#7-ba-thao-tác-chính)
8. [Bên trong hoạt động ra sao (kỹ thuật)](#8-bên-trong-hoạt-động-ra-sao)
9. [Một ví dụ xuyên suốt từ A đến Z](#9-ví-dụ-xuyên-suốt)
10. [Ba cách dùng](#10-ba-cách-dùng)
11. [Chi phí & hiệu quả (có số liệu)](#11-chi-phí--hiệu-quả)
12. [Bảo mật & nguyên tắc an toàn](#12-bảo-mật--nguyên-tắc-an-toàn)
13. [Các quyết định thiết kế quan trọng](#13-các-quyết-định-thiết-kế)
14. [Bảng thuật ngữ](#14-bảng-thuật-ngữ)

---

## 1. Ứng dụng này là gì?

Hãy tưởng tượng bạn có một **trợ lý thủ thư riêng**. Mỗi khi bạn đọc được một bài hay (bài báo,
ghi chú họp, commit code, một trang web), bạn đưa cho thủ thư. Thủ thư **không** cất nguyên bài
vào kho rồi để đó. Thay vào đó, anh ta:

- Đọc bài, rút ra ý chính.
- Viết/cập nhật một **trang bách khoa** (wiki) về chủ đề đó.
- Nối trang mới với các trang cũ liên quan bằng các đường dẫn `[[liên kết]]`.
- Nếu bài mới **mâu thuẫn** với điều đã ghi → dán cờ cảnh báo.
- Ghi vào sổ tay: "hôm nay đã xử lý bài X".

Sau nhiều tháng, bạn có một **bộ bách khoa toàn thư của riêng mình** — gọn, liên kết chéo, luôn
cập nhật. Khi cần biết gì, bạn hỏi thủ thư; anh ta tra bách khoa (chứ không đọc lại toàn bộ kho
giấy tờ) và trả lời kèm trích nguồn.

**"Thủ thư" = LLM (mô hình ngôn ngữ như Claude/Gemini). "Bộ bách khoa" = thư mục markdown
trong `vault/_Wiki/`. Đó chính là ứng dụng này.**

Tên chính thức: **Second Brain** ("bộ não thứ hai") — theo ý tưởng *Memex* của Vannevar Bush
(1945) và pattern *LLM-Wiki* của Andrej Karpathy.

---

## 2. Vấn đề nó giải quyết

Khi ta tích luỹ tri thức, có **2 cái bẫy**:

**Bẫy 1 — Thông tin chất đống nhưng không dùng được.** Bạn lưu 500 bài viết vào một thư mục.
Sáu tháng sau cần một thông tin, bạn không nhớ nó ở bài nào, không tìm ra. Kho càng to càng vô dụng.

**Bẫy 2 — Thông tin dư thừa làm hệ thống *kém đi*.** Đây là điểm phản trực giác. Nhiều người
nghĩ "đưa càng nhiều dữ liệu cho AI càng tốt". **Sai.** Khi bạn nhồi thông tin thừa/nhiễu vào,
AI bị nhiễu và trả lời *tệ hơn*. Dự án này đã **kiểm chứng bằng thực nghiệm**:

> Cùng một bộ câu hỏi, khi thêm tài liệu nhiễu vào kho truy hồi, độ chính xác (recall) **giảm
> 14.5 điểm**. Xem `docs/noise-verification.md`. → "Nhiều" không bằng "đúng & tinh gọn".

Ứng dụng này chống cả 2 bẫy: nó **chắt lọc** nguồn thành wiki tinh gọn (chống bẫy 2), và **liên
kết + đánh index** để luôn tìm lại được (chống bẫy 1).

---

## 3. Phương pháp cốt lõi: "LLM-Wiki"

Ý tưởng một câu: **biên dịch kiến thức MỘT LẦN vào wiki, thay vì tra cứu lại mỗi lần hỏi.**

So sánh hai triết lý:

```
┌─────────────────────────────────────────────────────────────────────┐
│  CÁCH THƯỜNG (RAG):                                                  │
│  Mỗi câu hỏi → lục lại toàn bộ kho tài liệu thô → nhồi vào LLM →     │
│  LLM tự tổng hợp LẠI TỪ ĐẦU mỗi lần. Lặp lại mãi mãi.                │
│                                                                      │
│  LLM-WIKI (cách này):                                               │
│  Khi NẠP nguồn → LLM tổng hợp 1 lần vào trang wiki (đã liên kết,    │
│  đã gắn cờ mâu thuẫn). Khi HỎI → chỉ đọc wiki đã chắt sẵn.          │
│  Công sức tổng hợp bỏ ra 1 lần, hưởng mãi.                          │
└─────────────────────────────────────────────────────────────────────┘
```

Ví von: RAG giống mỗi lần nấu ăn lại đi chợ + sơ chế từ đầu. LLM-Wiki giống **chuẩn bị sẵn
nguyên liệu đã sơ chế** trong tủ lạnh — lúc nấu chỉ việc lấy ra.

Vì sao hợp lý? Vì **việc tổng hợp/liên kết chéo là phần tốn công nhất**, và nó **lặp lại y hệt**
mỗi lần hỏi trong RAG. LLM-Wiki làm phần đó một lần rồi lưu lại thành artifact dùng chung.

Trích Karpathy: *"phần mệt mỏi của việc duy trì kho tri thức không phải đọc hay nghĩ — mà là
việc ghi chép/bookkeeping"*. LLM giỏi đúng việc đó (liên kết chéo, kiểm tra nhất quán) — thứ con
người hay bỏ dở.

---

## 4. Vì sao không dùng RAG?

Phiên bản đầu của dự án từng xây cả tầng GraphRAG + Neo4j + vector database (Phase 0–20). Sau đó
**gỡ bỏ toàn bộ** ("pivot" ngày 2026-06-20) vì ở quy mô cá nhân nó **thừa và phức tạp**:

| Tiêu chí | GraphRAG/Neo4j (cũ) | LLM-Wiki (nay) |
|---|---|---|
| Hạ tầng | Cần Neo4j + vector DB chạy nền | **0 hạ tầng** — chỉ file markdown |
| Dòng code | ~5.900 dòng | ~2.000 dòng (gọn 66%) |
| Tra cứu | Tính lại embedding + graph mỗi query | Đọc wiki đã chắt sẵn |
| Người đọc được? | Không (dữ liệu trong DB) | **Có** — mở Obsidian đọc thẳng |
| Khi nào RAG mới đáng? | Khi có **hàng chục nghìn** tài liệu |

Kết luận thiết kế: **ở quy mô vừa (vài trăm trang), `index.md` + tìm kiếm cục bộ là đủ.** Không
cần "dùng dao mổ trâu để giết gà".

---

## 5. Kiến trúc hệ thống: 3 lớp

Hệ thống chia tri thức thành **3 lớp tách bạch**, mỗi lớp có chủ sở hữu rõ ràng:

```
        ┌───────────────────────────────────────────────────┐
        │  LỚP 1 — RAW (nguồn thô)         00_Inbox/         │
        │  Mọi nguồn bạn thả vào: bài web, ghi chú, commit.  │
        │  → Bất biến. Con người curate. LLM CHỈ ĐỌC.        │
        └───────────────────────────────────────────────────┘
                              │  ingest (LLM tổng hợp)
                              ▼
        ┌───────────────────────────────────────────────────┐
        │  LỚP 2 — WIKI (bộ não)           _Wiki/            │
        │  Trang concept/entity + bản đồ MOC, liên kết chéo. │
        │  → LLM SỞ HỮU HOÀN TOÀN: tạo/sửa/nối/gắn cờ.       │
        └───────────────────────────────────────────────────┘
                              │  điều hướng bởi
                              ▼
        ┌───────────────────────────────────────────────────┐
        │  LỚP 3 — META/SCHEMA             _Wiki/_meta/      │
        │  index.md, log.md, _SCHEMA.md, _Persona.md.        │
        │  → Con người + LLM cùng tiến hoá. File hệ thống.   │
        └───────────────────────────────────────────────────┘
```

**Nguyên tắc vàng:** LLM chỉ được ghi vào Lớp 2 & 3. **Tuyệt đối không sửa Lớp 1** — đó là dữ
liệu thật của bạn, là "nguồn sự thật" bất biến để đối chiếu.

Vì sao tách `_meta/` riêng? Để **graph trong Obsidian không bị rác**: index/log/persona là file
hệ thống, không phải tri thức — tách ra để khi xem graph chỉ thấy các trang kiến thức thật.

---

## 6. Cấu trúc thư mục

```
Second_Brain/
├── vault/                      ← "BỘ NÃO" (toàn markdown, mở được bằng Obsidian)
│   ├── 00_Inbox/               ← LỚP 1: nguồn thô bạn thả vào (gitignore — dữ liệu cá nhân)
│   ├── _Wiki/                  ← LỚP 2: trang wiki do LLM viết
│   │   ├── GraphRAG.md             # trang concept
│   │   ├── Bản đồ — RAG ….md       # trang MOC (bản đồ chủ đề)
│   │   └── _meta/              ← LỚP 3: file hệ thống (tách khỏi graph)
│   │       ├── index.md            # mục lục mọi trang (đọc đầu tiên khi hỏi)
│   │       ├── log.md              # nhật ký: ai làm gì, khi nào
│   │       ├── _SCHEMA.md          # "hợp đồng" quy tắc bảo trì wiki
│   │       └── _Persona.md         # hồ sơ chủ nhân → "AI của [Tên bạn]"
│   └── _Templates/             ← khuôn mẫu note (tuỳ chọn)
│
├── tools/secondbrain/          ← MÃ NGUỒN (Python). Import tên là `secondbrain`
│   ├── config.py                   # cấu hình (đọc .env)
│   ├── vault_io.py                 # đọc/ghi file note + parse frontmatter
│   ├── llm.py                      # gọi LLM (qua litellm) + chuỗi fallback
│   ├── embeddings.py               # vector embedding cục bộ (fastembed) + cache
│   ├── linking.py                  # auto-link 2 note giống nhau (cosine, 0 LLM)
│   ├── capture.py                  # hút nguồn web/commit/rss/họp → 00_Inbox
│   ├── wiki.py  ★                  # LÕI: ingest/query/lint/search/index/measure
│   ├── cli.py                      # giao diện dòng lệnh `sb`
│   └── mcp_server.py               # cầu nối cho AI agent (Claude Code/Antigravity)
│
├── web/                        ← Control Panel web cục bộ (Next.js) — localhost:8765
├── docs/                       ← tài liệu (file bạn đang đọc nằm đây)
├── tests/                      ← 302 test tự động
└── .env                        ← token LLM của bạn (KHÔNG commit)
```

---

## 7. Ba thao tác chính

Toàn bộ ứng dụng xoay quanh **3 động từ**. Hiểu 3 cái này là hiểu cách dùng.

### 7.1. INGEST — "nạp nguồn vào não" (cần LLM)

Biến 1 nguồn thô thành tri thức trong wiki.

```
Nguồn thô (00_Inbox/bai-viet.md)
   │
   1. Đọc nguồn (KHÔNG sửa nó)
   2. Lấy trang wiki hiện có cùng chủ đề (nếu có) làm "nội dung cũ"
   3. Gửi LLM: "tổng hợp nguồn này vào trang, TÍCH HỢP với nội dung cũ,
      gắn cờ '⚠️ Mâu thuẫn' nếu trái với điều đã ghi"
   4. LLM trả về body trang wiki mới
   5. Ghi đè trang + cập nhật index.md + ghi log.md
   ▼
Trang wiki (_Wiki/Chủ Đề.md) — đã liên kết chéo
```

Điểm quan trọng: **TÍCH HỢP, không chép đè.** Nếu đã có trang "RAG" và bạn nạp thêm 1 bài về
RAG, nó *bồi đắp* vào trang cũ chứ không xoá. Nguồn mới trái nguồn cũ → dán cờ, không im lặng ghi đè.

**Tiết kiệm token:** mỗi nguồn được ghi "dấu vân tay" (hash). Nạp lại nguồn **chưa đổi** → bỏ
qua, **không gọi LLM** → không tốn tiền.

**Chống mất fact — chế độ `--verify` (WiCER, tuỳ chọn):** khi LLM "tổng hợp" một nguồn dày, nó
có thể **vô tình bỏ sót** chi tiết quan trọng (nghiên cứu đo được 53–60% trường hợp mất fact
nghiêm trọng). Bật `sb wiki ingest x.md --verify` để chạy vòng **tự kiểm tra**:

```
Compile (viết trang)  →  Evaluate (tự hỏi 1 câu probe về fact then chốt)
   ▲                                  │
   │  Refine (ghim fact bị mất,       │ trang trả lời được? ── có ─→ ✅ xong
   └─ viết lại) ◄── không ────────────┘
                          (tối đa 2 vòng)
```

Đánh đổi: tốn thêm vài lần gọi LLM/nguồn → **mặc định TẮT**, chỉ bật cho nguồn quan trọng.
Tham khảo: WiCER (Huerta, arXiv 2605.07068).

### 7.2. QUERY / ASK — "hỏi bộ não"

- **`query`**: tìm các trang liên quan (không tốn LLM).
- **`ask`**: tìm trang + LLM đọc **full trang** rồi viết câu trả lời kèm trích nguồn (cần LLM).

```
Câu hỏi
   │
   1. Đọc index.md TRƯỚC — quét mục lục tìm trang khớp từ khoá (index-first)
   2. Tìm kiếm hybrid (BM25 + cosine) trên nội dung trang
   3. Gộp kết quả, lấy top-K trang
   4. (ask) LLM đọc full các trang đó + tiêm "hồ sơ chủ nhân" → trả lời + [[trích nguồn]]
   ▼
Câu trả lời dựa trên wiki, có nguồn gốc rõ ràng
```

Nếu câu trả lời có giá trị tham khảo lại → **lưu thành trang wiki mới** (đừng để trôi vào chat).
Đây gọi là "compounding": tri thức tích luỹ chứ không bốc hơi.

### 7.3. LINT — "khám sức khoẻ wiki" (không tốn LLM)

Định kỳ rà soát, tìm 7 loại vấn đề:

| Vấn đề | Nghĩa |
|---|---|
| **Orphan** | Trang không có ai trỏ tới → bị cô lập |
| **Broken link** | `[[Trang X]]` mà Trang X không tồn tại |
| **Stale** | Trang quá lâu không cập nhật |
| **Missing frontmatter** | Thiếu metadata bắt buộc |
| **Missing xref** | Trang A nhắc tên trang B nhưng chưa `[[link]]` |
| **Missing pages** | Một khái niệm bị nhắc nhiều mà chưa có trang riêng |
| **Contradictions** | Trang còn cờ "⚠️ Mâu thuẫn" chưa xử lý |
| **Write-back chưa review** | Trang LLM tự viết (`type: note`) còn `draft` → người cần đọc lại trước khi tin (chống "compounding hallucination" làm loãng wiki) |

Lint giúp wiki **không mục ruỗng** khi lớn dần.

---

## 8. Bên trong hoạt động ra sao

Phần này cho người tò mò kỹ thuật. Bỏ qua được nếu chỉ muốn dùng.

### 8.1. Tìm kiếm "hybrid" (BM25 + cosine)

Khi bạn hỏi, hệ thống chấm điểm mỗi trang theo **2 cách rồi trộn 50/50**:

- **BM25** (từ khoá): khớp chính xác chữ — như Google thời đầu. Tốt khi bạn nhớ đúng từ.
- **Cosine** (ngữ nghĩa): mỗi trang được biến thành một **vector** (dãy số) bằng mô hình
  embedding chạy **cục bộ** (thư viện `fastembed`, không gửi lên mạng). Hai văn bản *cùng nghĩa*
  thì vector gần nhau — nên tìm được cả khi bạn dùng từ khác. Ví dụ hỏi "ô tô" vẫn ra trang "xe hơi".

Trộn cả hai → vừa bắt được từ khoá, vừa bắt được ý nghĩa.

### 8.2. Cache embedding (tăng tốc 55 lần)

Tính vector hơi tốn thời gian. Nên hệ thống **lưu cache** vector theo hash nội dung:
trang không đổi → dùng lại vector cũ, khỏi tính lại. Nhờ vậy tìm kiếm từ ~4.300ms xuống **~8–80ms**.
Cache wiki và cache auto-link để **2 file riêng** (`.embcache.json` / `.linkcache.json`) để không
"giẫm chân" xoá vector của nhau.

### 8.3. "Index-first" — đọc mục lục trước

Đúng như con người tra bách khoa: mở **mục lục** (`index.md`) trước, thấy tên trang khớp thì vào
đọc. Hệ thống làm y vậy — quét index.md tìm trang khớp từ khoá *trước*, rồi mới tìm sâu trong nội dung.

### 8.4. Auto-link (gợi ý liên kết, 0 LLM)

Khi lưu một note mới, hệ thống tự tính độ giống (cosine) với các note khác:
- Giống mạnh (≥ 0.85) → đề xuất link "mạnh" (cùng khái niệm).
- Giống vừa (≥ 0.75) → link "yếu" (cùng lĩnh vực).

Nhờ vậy mạng lưới `[[liên kết]]` tự dày lên mà không cần gọi LLM.

### 8.5. MOC — "folder mềm"

Wiki **không tổ chức bằng folder** mà bằng **bản đồ nội dung (MOC)**: một trang `type: moc` gom
link cả cụm chủ đề (vd `Bản đồ — RAG và Truy hồi`). Ưu điểm so với folder: **một trang có thể nằm
trong nhiều bản đồ cùng lúc** — folder cứng thì ép mỗi file một chỗ.

### 8.6. Persona — "AI của [Tên bạn]"

File `_meta/_Persona.md` mô tả chủ nhân (lĩnh vực, cách suy nghĩ, giá trị). Nó được **tiêm vào**
mỗi lần hỏi → câu trả lời mang đúng "chất" của bạn thay vì giọng AI chung chung.

### 8.7. Chuỗi LLM fallback "xịn → đểu"

Cấu hình trong `.env`: thử model chính trước (vd Claude), lỗi (hết quota/mạng) thì tự rớt xuống
model dự phòng (Gemini → OpenAI → Ollama local miễn phí). Nhờ vậy pipeline **không sập** khi một
nhà cung cấp gặp sự cố.

### 8.8. Verify-Refine ingest (WiCER) — chống nén mất fact

Như mục 7.1: khi bật `--verify`, hệ thống tự sinh câu hỏi probe sau khi viết trang, chấm xem trang
có giữ được fact then chốt không, nếu trượt thì **ghim fact bị mất** và viết lại (≤2 vòng). Đây là
"feedback loop ở khâu ingest" — biến biên dịch một-lần thành biên dịch **có kiểm chứng**.

---

## 9. Ví dụ xuyên suốt

Giả sử bạn đang nghiên cứu về Blockchain.

**Bước 1 — Thu thập.** Bạn đọc một bài hay về "Proof of Stake". Hút vào não:
```bash
uv run sb capture url https://vi.wikipedia.org/wiki/Proof_of_Stake
# → tạo file vault/00_Inbox/2026-06-20_Proof_of_Stake.md (nguồn thô, bất biến)
```

**Bước 2 — Nạp vào wiki.** (hoặc chỉ cần nói với AI agent: *"tổng hợp bài này vào não"*)
```bash
uv run sb wiki ingest --folder 00_Inbox
# → LLM đọc, tạo trang vault/_Wiki/Proof of Stake.md, tự nối [[Blockchain]], [[Ethereum]]…
# → cập nhật index.md, ghi log.md
```

**Bước 3 — Hỏi.** Hai tuần sau bạn quên chi tiết:
```bash
uv run sb wiki ask "Proof of Stake khác Proof of Work ở điểm nào về năng lượng?"
# → đọc index → vào trang Proof of Stake + Proof of Work → LLM trả lời kèm [[trích nguồn]]
```

**Bước 4 — Bảo trì.** Cuối tuần:
```bash
uv run sb wiki lint
# → "Trang 'Sharding' bị 3 trang trỏ tới nhưng chưa tồn tại → nên tạo"
```

Sau vài tháng làm vậy, `vault/_Wiki/` trở thành **bộ bách khoa Blockchain của riêng bạn** — mở
Obsidian ra thấy cả mạng lưới khái niệm liên kết chằng chịt.

---

## 10. Ba cách dùng

| Cách | Khi nào | Làm sao |
|---|---|---|
| **① Nói với AI agent** ⭐ | Hằng ngày, dễ nhất | Cấu hình MCP 1 lần → chat tự nhiên: *"tra não về X"*, *"lưu cái này vào vault"*. Agent tự gọi công cụ. |
| **② Dòng lệnh `sb`** | Khi muốn kiểm soát/tự động hoá | `uv run sb wiki ingest/ask/lint…` từ thư mục dự án |
| **③ Obsidian** | Khi muốn đọc/xem graph | Mở thư mục `vault/` → thấy graph + đọc/sửa trang trực tiếp |

Cả 3 cách thao tác trên **cùng một thư mục `vault/`** — chỉ là 3 cánh cửa khác nhau vào cùng bộ não.

**Công cụ MCP cho agent:** `read_brain` (tra não), `wiki_ingest` (nạp nguồn), `wiki_query` (tìm
trang), `wiki_save` (lưu trang mới), `wiki_lint` (khám sức khoẻ), `save_learning` (lưu Q&A),
`capture_from_url` (hút web), `reflect_to_brain` / `list_notes`.

---

## 11. Chi phí & hiệu quả

**Token (tiền) — chỉ `ingest` và `ask` tốn LLM:**

| Thao tác | Tốn token? |
|---|---|
| capture, search, query, lint, measure, auto-link, index | **0 đồng** (chạy cục bộ) |
| ingest, ask | Có (gọi LLM) — nhưng ledger bỏ qua nguồn chưa đổi |
| ingest `--verify` (WiCER) | Nhiều hơn (thêm probe/chấm/recompile) — opt-in, chỉ cho nguồn quan trọng |

→ Phần lớn việc dùng hằng ngày (tìm, duyệt, kiểm tra) **miễn phí hoàn toàn**.

**Hiệu quả (đo thật, tái lập được bằng `scripts/bench_wiki_scale.py`):**

| Chỉ số | Kết quả |
|---|---|
| Recall@5 (hỏi đúng trang) | **100%** trên 146 trang Wikipedia (**dữ liệu sạch**) |
| Độ trễ tìm kiếm | **~8–80 ms** (có cache) |
| Tỷ lệ tái sử dụng (trang có liên kết) | 100% (mục tiêu > 70%) |
| Kiểm chứng "dư thừa làm kém đi" | nhiễu → recall **−14.5 điểm** |

> ⚠️ **Giữ đầu lạnh với con số 100%.** Nó đo trên Wikipedia cực sạch. Trên ghi chú họp lộn xộn,
> transcript đầy từ đệm, code snippet → recall thực có thể rơi xuống **70–80%**. Khi đó: bật
> `ingest --verify` (WiCER) để giữ fact lúc nạp, chạy `lint` để tìm lỗ hổng. Embedder mặc định
> **EmbeddingGemma-300M** đã đa ngữ (Việt/Nhật/Anh) và là encoder tốt nhất đã đo (docs/eval/bench-embeddinggemma.md)
> → không cần đổi; muốn nhanh hơn ~20% thì đặt `SB_EMBEDDING_MODEL` sang mpnet.
> Cache embedding tự nhận diện model → đổi model là tự re-embed, không cần xoá tay.

Tự đo trên máy bạn: `uv run sb wiki measure --report` → sinh `docs/measurement-report.md`.

---

## 12. Bảo mật & nguyên tắc an toàn

- ⛔ **Không commit `.env` / API key** lên git (đã gitignore sẵn).
- ⛔ **LLM chỉ ghi vào `_Wiki/`** — không bao giờ sửa/xoá nguồn thô trong `00_Inbox/` khi chưa hỏi.
- ⛔ **Chống path-traversal**: công cụ ghi note bị chặn không cho thoát ra ngoài thư mục vault.
- ⚠️ **Note nhạy cảm không gửi lên cloud LLM** — nghi ngờ thì hỏi. Có thể chạy hoàn toàn offline
  bằng Ollama (LLM local) + fastembed (embedding local) → 0 byte rời khỏi máy.
- ✅ Nguồn thô trong `00_Inbox/` được gitignore → dữ liệu cá nhân không lên git.

---

## 13. Các quyết định thiết kế

Vì sao hệ thống trông như vậy:

1. **Markdown thuần, 0 database.** Để bạn **đọc được bằng mắt**, mở bằng Obsidian, không khoá vào
   công nghệ nào. Dữ liệu của bạn là file `.md` — tồn tại mãi, không phụ thuộc app.
2. **Gỡ Neo4j/vector DB.** Quy mô cá nhân không cần. Đơn giản = ít hỏng, dễ bảo trì.
3. **Embedding chạy cục bộ.** Riêng tư + miễn phí + không cần mạng cho việc tìm kiếm.
4. **Idempotent.** Chạy lại lệnh nhiều lần ra cùng kết quả, không nhân bản rác (ledger + hash).
5. **Tách system files khỏi graph.** `_meta/` riêng để graph Obsidian sạch.
6. **Tổ chức bằng link (MOC), không bằng folder.** Linh hoạt đa chiều, đúng bản chất wiki.

> Lịch sử: dự án từng có GraphRAG/Neo4j (Phase 0–20), đã gỡ ở pivot 2026-06-20. Xem `git log`
> nếu cần bối cảnh cũ.

---

## 14. Bảng thuật ngữ

| Thuật ngữ | Giải thích đời thường |
|---|---|
| **LLM** | Mô hình ngôn ngữ lớn (Claude, Gemini, GPT…). "Bộ não biết đọc-viết". |
| **Wiki** | Tập trang markdown liên kết chéo — như Wikipedia thu nhỏ của riêng bạn. |
| **Vault** | Thư mục chứa toàn bộ note, mở được bằng Obsidian. |
| **Obsidian** | App ghi chú markdown miễn phí, vẽ được graph liên kết. |
| **Frontmatter** | Khối metadata ở đầu file `.md` (giữa hai dấu `---`): type, tags, ngày… |
| **Markdown** | Định dạng văn bản thuần dùng ký hiệu đơn giản (`#` tiêu đề, `**đậm**`). |
| **`[[wikilink]]`** | Đường dẫn nội bộ tới trang khác — tạo nên mạng lưới. |
| **Embedding** | Biến văn bản thành dãy số (vector) để máy so "độ giống về nghĩa". |
| **Cosine** | Cách đo độ giống giữa 2 vector (0 = khác hẳn, 1 = trùng nghĩa). |
| **BM25** | Thuật toán xếp hạng theo khớp **từ khoá** (như tìm kiếm cổ điển). |
| **RAG** | Retrieval-Augmented Generation: LLM tra tài liệu ngoài trước khi trả lời. |
| **MOC** | Map of Content: trang "bản đồ" gom link cả cụm chủ đề — "folder mềm". |
| **MCP** | Giao thức để AI agent gọi công cụ ngoài (cách agent "chạm" vào bộ não). |
| **Ingest** | Nạp 1 nguồn thô → LLM tổng hợp vào wiki. |
| **Lint** | Rà soát sức khoẻ wiki (orphan, link gãy, mâu thuẫn…). |
| **Idempotent** | Chạy nhiều lần cho cùng kết quả, không sinh rác. |
| **Persona** | Hồ sơ chủ nhân, tiêm vào LLM → "AI của riêng bạn". |
| **Token** | Đơn vị tính tiền khi gọi LLM cloud (đại khái ~ một mẩu chữ). |

---

> **Tóm một câu:** Đây là công cụ biến các nguồn bạn đọc thành một bộ bách khoa cá nhân do LLM tự
> bảo trì — gọn, liên kết chéo, luôn cập nhật, tìm lại được trong mili-giây, và gần như miễn phí
> khi dùng hằng ngày. Bạn lo *đọc gì*; nó lo *ghi chép, sắp xếp, nối dây*.

*Tài liệu liên quan: [README.md](../README.md) · [CLAUDE.md](../CLAUDE.md) (cho AI agent) ·
[_SCHEMA.md](../vault/_Wiki/_meta/_SCHEMA.md) (hợp đồng bảo trì wiki) ·
[luong-chi-tiet.md](luong-chi-tiet.md) · [measurement-report.md](measurement-report.md).*
