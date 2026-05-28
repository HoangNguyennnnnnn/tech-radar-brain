# 📚 SECOND BRAIN — Hướng dẫn sử dụng chi tiết

> Hệ thống quản lý kiến thức cá nhân (PKM) với AI tự động tổ chức + Knowledge Graph

---

## 📋 Mục lục

1. [Yêu cầu hệ thống](#yêu-cầu-hệ-thống)
2. [Cài đặt](#cài-đặt)
3. [Cấu hình](#cấu-hình)
4. [Sử dụng](#sử-dụng)
5. [Workflow hàng ngày](#workflow-hàng-ngày)
6. [Troubleshooting](#troubleshooting)

---

## 🔧 Yêu cầu hệ thống

### Bắt buộc:
- **Windows/Mac/Linux** (OS gì cũng được)
- **Python 3.11+** — check: `python --version`
- **Git** — check: `git --version`

### Tùy chọn:
- **Docker** (nếu muốn dùng Knowledge Graph — khuyến dùng)
- **API key** từ Gemini / Claude / OpenAI (tùy chọn, có fallback Ollama)
- **Ollama** (local LLM backup — khuyến dùng)

---

## ⚙️ Cài đặt

### **Bước 1: Cài `uv` (package manager)**

```bash
pip install uv
uv --version  # Kiểm tra
```

### **Bước 2: Vào thư mục dự án**

```bash
cd /path/to/Second_Brain

# Kiểm tra có CLAUDE.md, pyproject.toml
ls
```

### **Bước 3: Install dependencies**

```bash
# Base (Phase 0–1)
uv sync

# + AI features (Phase 2)
uv sync --extra ai

# + Graph features (Phase 3)
uv sync --extra ai --extra graph
```

**Kiểm tra:**
```bash
uv run python -c "import secondbrain; print('✅ OK')"
```

### **Bước 4: Cài Docker (để dùng Neo4j)**

Vào https://www.docker.com/products/docker-desktop → tải + cài

Kiểm tra:
```bash
docker --version
docker compose --version
```

### **Bước 5: Cài Ollama (optional nhưng khuyến dùng)**

Vào https://ollama.ai → tải + cài

```bash
ollama --version

# Pull model
ollama pull mistral   # Hoặc llama2
```

---

## 🔐 Cấu hình

### **Bước 1: Copy `.env.example` → `.env`**

```bash
cp .env.example .env
```

### **Bước 2: Mở `.env` và điền thông tin**

#### **Chọn LLM provider (1 trong 3):**

**Option A — Gemini (FREE, khuyến dùng)**
```env
SB_LLM_MODEL=gemini/gemini-2.0-flash-exp
GOOGLE_API_KEY=your_gemini_api_key_here
```
- Cách lấy key: https://ai.google.dev/ → Get API key

**Option B — Claude**
```env
SB_LLM_MODEL=claude-3-5-sonnet-20241022
ANTHROPIC_API_KEY=your_claude_api_key_here
```

**Option C — OpenAI GPT**
```env
SB_LLM_MODEL=gpt-4o-mini
OPENAI_API_KEY=your_openai_api_key_here
```

#### **Thêm Ollama fallback (khuyến dùng)**
```env
SB_LLM_FALLBACK=ollama/mistral,ollama/llama2
```

#### **Neo4j config (nếu dùng Graph)**
```env
SB_NEO4J_URI=bolt://localhost:7687
SB_NEO4J_USERNAME=neo4j
SB_NEO4J_PASSWORD=secondbrain
```

### **Bước 3: Kiểm tra `.env`**

```bash
cat .env | grep -E "SB_LLM|GOOGLE_API"
# Nên thấy các thông tin bạn điền
```

---

## 🚀 Sử dụng

### **Bước 1: Khởi tạo Vault**

```bash
# Tạo cấu trúc thư mục PARA
uv run sb init --create

# Output: "Đã tạo 8 thư mục"
```

**Kết quả:**
```
vault/
├── 00_Inbox/           # Inbox (capture nhanh)
├── 01_Projects/        # Dự án có deadline
├── 02_Areas/          # Lĩnh vực trách nhiệm
├── 03_Resources/      # Tài liệu tham khảo
├── 04_Archives/       # Đã xong
├── _Atomic/           # Khái niệm đơn lẻ (evergreen)
├── _Templates/        # Template Templater
└── _Meta/             # Dashboard + MOC
```

### **Bước 2: Kiểm tra schema**

```bash
uv run sb validate

# Output: "✓ 17 note hợp lệ" (seed notes mẫu)
```

### **Bước 3: Start Neo4j (nếu muốn dùng Graph)**

```bash
docker compose up -d neo4j

# Chờ ~30 giây
# Truy cập: http://localhost:7474
# Login: neo4j / secondbrain
```

### **Bước 4: Start Ollama (tùy chọn)**

```bash
ollama serve
# Output: Server started at http://localhost:11434
```

---

## 📝 Workflow hàng ngày

### **Sáng — Capture (viết note)**

**Trong Obsidian:**
1. Mở Obsidian
2. Vào `vault/00_Inbox/`
3. Tạo note mới (hotkey: Ctrl+N)
4. Viết nội dung tự do (không cần format lúc này)

**Template mẫu:**
```yaml
---
created: 2026-05-28
tags: [type/test]
status: draft
confidence: low
---

# Tiêu đề

Nội dung note...
```

**Lưu:** Ctrl+S

---

### **Trưa — Organize (tự động gợi ý)**

#### **1. Auto-tag (gợi ý tag dựa trên nội dung)**

```bash
# Gợi ý tag cho mọi note trong Inbox
uv run sb tag --inbox

# Output: hiển thị tag gợi ý + lý do
```

**Xem gợi ý và chọn:**
```
┌─────────────────────────────────────┐
│ Tag gợi ý      │ Lý do              │
├─────────────────────────────────────┤
│ domain/ai      │ Nội dung nói về AI │
│ type/concept   │ Giải thích khái niệm│
└─────────────────────────────────────┘

Apply? (y/n): y
✓ Đã cập nhật frontmatter
```

**Hoặc gợi ý tag cho 1 note:**
```bash
uv run sb tag path/to/note.md
uv run sb tag --apply  # Tự động apply ngay
```

#### **2. Auto-link (liên kết notes liên quan)**

```bash
# Tìm note liên quan
uv run sb link vault/00_Inbox/note.md

# Output:
# ┌──────────────────────────────────┐
# │ Strength  │ Note                 │
# ├───────────┼──────────────────────┤
# │ strong    │ AI_Orchestration     │
# │ weak      │ Multi_Agent_Systems  │
# └──────────────────────────────────┘
```

**Cách dùng:**
- Copy tên note từ output
- Thêm vào `[[note_name]]` trong body của note

#### **3. Weekly digest (tóm tắt Inbox)**

```bash
# Tóm tắt tất cả note trong Inbox
uv run sb digest

# Output:
# Đang tóm tắt 5 note trong Inbox (2026-W22)...
# ✓ Đã lưu: vault/03_Resources/Weekly_Digest_2026_W22.md
```

**Kết quả:** Note `Weekly_Digest_...` được tạo trong `03_Resources/`

---

### **Chiều — Build Knowledge Graph**

#### **Trích semantic triple + upsert vào Neo4j**

```bash
# Build graph cho toàn vault
uv run sb graph build --all

# Output:
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# Building graph... [████████████] 100%
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# ✓ 18 note, 42 triples → Neo4j
```

**Điều gì xảy ra:**
- LLM trích semantic triple từ mỗi note
  - Ví dụ: `(AI_Orchestration) —[RELATES_TO]→ (Multi_Agent_Systems)`
- Upsert vào Neo4j (idempotent — chạy lại không nhân đôi)
- Tự động xoá orphan nodes (note cũ không còn trong vault)
- Detect communities (Leiden algorithm)

**Kiểm tra Neo4j:**
- Vào http://localhost:7474
- Chạy query: `MATCH (n) RETURN count(n) as nodes`
- Output: ~50 nodes

---

### **Tối — Query + Reflect**

#### **1. Hỏi-đáp (GraphRAG)**

```bash
# Đặt câu hỏi bất kỳ
uv run sb ask "AI orchestration có những pattern nào?"

# Output:
# ┌──────────────────────────────────────────────────┐
# │ AI orchestration có các pattern như:              │
# │ 1. Sequential orchestration                       │
# │ 2. Parallel orchestration                         │
# │ ...                                               │
# │                                                  │
# │ Nguồn: AI_Orchestration, Pattern_Design         │
# └──────────────────────────────────────────────────┘
```

**Cách hoạt động:**
- Local entity search (tìm node matching question)
- 1-hop neighborhood (note liên quan)
- Community summaries (tổng hợp từ Leiden)
- LLM synthesis + cite sources

#### **2. Ôn tập (Spaced Repetition)**

```bash
# Liệt kê note quá hạn ôn
uv run sb review

# Output:
# ┌──────────────────────────────┐
# │ Note               │ Quá hạn  │
# ├──────────────────────────────┤
# │ AI_Orchestration   │ 15 ngày  │
# │ Multi_Agent        │ 8 ngày   │
# └──────────────────────────────┘
# 2 note đến hạn.
```

**Đánh dấu đã ôn tập:**
```bash
uv run sb review --apply

# ✓ Cập nhật last_reviewed cho 2 note
```

**Cách tính:**
- Interval mặc định: low=7 ngày, medium=21 ngày, high=60 ngày
- Due = today - last_reviewed ≥ interval
- Override: `SB_REVIEW_INTERVALS=low:7,medium:21,high:60`

#### **3. Tìm mâu thuẫn**

```bash
# Liệt kê mâu thuẫn đã biết
uv run sb contradictions

# Output:
# ┌──────────────────────────────────────┐
# │ Source         → Target              │ Lý do
# ├──────────────────────────────────────┤
# │ Sync_Agents    → Async_Agents        │ "Conflict..."
# └──────────────────────────────────────┘

# Dò mâu thuẫn mới (tốn LLM call)
uv run sb contradictions --detect

# ✓ Phát hiện 1 cặp mâu thuẫn mới
# (LLM phân tích mỗi note vs top-related)
```

#### **4. Weekly insight (tóm tắt tuần)**

```bash
# Sinh insight narrative
uv run sb insight

# Output:
# ━━━━━━━━━━━━━━━━━━━━━━━━
# LLM đang sinh insight...
# ━━━━━━━━━━━━━━━━━━━━━━━━
#
# Tuần này focus 5 note mới về AI agents.
# Community "Architecture" có 4 concept.
# 2 note quá hạn ôn tập.
# ...

# Lưu vào vault
uv run sb insight --save

# ✓ Đã lưu: vault/_Meta/Insight_2026_W22.md
```

---

### **Cuối tuần — Đo lường**

#### **1. Chỉ số cấu trúc (nhanh, deterministic)**

```bash
uv run sb measure

# Output:
# ┌────────────────────────────────────┐
# │ Chỉ số              │ Giá trị │ ✓  │
# ├────────────────────────────────────┤
# │ Tỷ lệ tái sử dụng   │ 88.2%   │ ✅ │
# │ Tốc độ tìm kiếm     │ 150 ms  │ ✅ │
# │ Tag accuracy        │ 95.0%   │ ✅ │
# │ PKG Coverage        │ 100.0%  │ ✅ │
# │ Retrieval precision │ 70.0%   │ ✅ │
# └────────────────────────────────────┘
#
# Báo cáo: docs/measurement-report.md
```

#### **2. Chỉ số chất lượng (tốn LLM call)**

```bash
# Đo chất lượng tag + GraphRAG end-to-end
uv run sb measure --semantic

# Output:
# ┌────────────────────────────────────┐
# │ Cấu trúc (proxy)                   │
# ├────────────────────────────────────┤
# │ PKG Coverage        │ 100.0% │ ✅  │
# │ Tag accuracy        │ 95.0%  │ ✅  │
# ├────────────────────────────────────┤
# │ Ngữ nghĩa (LLM judge)              │
# ├────────────────────────────────────┤
# │ Tag quality         │ 0.85   │ ✅  │
# │ Blind QA            │ 0.72   │ ✅  │
# └────────────────────────────────────┘
```

**Giải thích:**
- **Cấu trúc**: Đo format, coverage, latency (proxy metrics)
- **Ngữ nghĩa**: LLM chấm điểm chất lượng thực sự (0-1)

---

## 📊 Ví dụ thực tế

### **Scenario: Học về AI Agents (1 tuần)**

**Thứ 2 — Capture (30 phút)**
```
Viết 5 note vào Inbox:
  - 2026-05-28_What_are_Agents.md
  - 2026-05-28_Multi_Agent_Systems.md
  - 2026-05-28_Orchestration_Patterns.md
  - 2026-05-29_Tool_Calling.md
  - 2026-05-29_Agent_Reflection.md
```

**Thứ 3 — Organize (15 phút)**
```bash
# Auto-tag
$ uv run sb tag --inbox --apply
→ Tự động thêm: domain/ai, type/concept, project/thesis

# Auto-link
$ uv run sb link vault/00_Inbox/What_are_Agents.md
→ Gợi ý: Multi_Agent_Systems (strong), Orchestration_Patterns (weak)
→ Thêm [[Multi_Agent_Systems]] vào body

# Digest
$ uv run sb digest
→ Tóm tắt 5 note → Weekly_Digest_2026_W22.md
```

**Thứ 4 — Build Graph (10 phút)**
```bash
$ uv run sb graph build --all
→ Trích triple:
  (Agents) —[RELATES_TO]→ (Multi_Agent_Systems)
  (Orchestration_Patterns) —[SUPPORTS]→ (Agents)
→ Detect 2 communities: "Concepts" và "Architecture"
```

**Thứ 5 — Query (5 phút)**
```bash
# Hỏi
$ uv run sb ask "Làm sao orchestrate multiple agents?"
→ Output: "Dùng orchestration pattern... (từ Orchestration_Patterns.md)"

# Review
$ uv run sb review
→ Agents_Definition (low confidence) quá hạn 7 ngày
$ uv run sb review --apply
→ Mark last_reviewed=2026-05-29

# Insight
$ uv run sb insight --save
→ Narrative: "Tuần này AI agents (5 note). 2 concept quá hạn..."
```

**Thứ 7 — Measure (5 phút)**
```bash
$ uv run sb measure --semantic
→ Tag quality: 0.85/1.0 ✅
→ Blind QA: 0.72/1.0 ✅
→ PKG Coverage: 100% ✅
```

---

## 🎯 Cấu trúc note tốt

### **Frontmatter (YAML) — Bắt buộc**

```yaml
---
created: 2026-05-28                              # Ngày tạo (bắt buộc)
tags: [domain/ai, type/concept, project/thesis] # Tag namespace (bắt buộc)
status: draft                                    # draft|review|evergreen (bắt buộc)
confidence: medium                               # low|medium|high (bắt buộc)
last_reviewed: 2026-05-28                        # Lần cuối ôn (tùy chọn)
related: ["[[Multi_Agent_Systems]]"]            # Note liên quan (tùy chọn)
---
```

### **Body (Markdown)**

```markdown
# Tiêu đề (H1)

Giới thiệu ngắn gọn.

## Khái niệm cốt lõi

Giải thích chi tiết.

- Điểm 1
- Điểm 2
- Có thể mention [[Other_Note]]

## Ví dụ

```python
# code example
```

## Liên hệ

Liên hệ với concept [[AI_Orchestration]].
```

### **Tag namespace**

```
project/  — công việc cụ thể (project/thesis, project/startup)
area/     — lĩnh vực trách nhiệm (area/learning, area/health)
domain/   — chủ đề (domain/ai, domain/web3)
type/     — loại note (type/concept, type/tool, type/meeting)
```

---

## 🔄 LLM Fallback Chain

### **Vấn đề**

API key cloud có rate limit:
- Gemini free: 15 req/phút
- Claude free: 5 req/phút
- OpenAI: 3 req/phút

**Khi hết quota:**
```
Error: 429 Too Many Requests (Rate Limit Exceeded)
```

### **Giải pháp: Fallback tự động**

```env
# .env
SB_LLM_MODEL=gemini/gemini-2.0-flash-exp        # Primary (cloud)
GOOGLE_API_KEY=your_key

SB_LLM_FALLBACK=ollama/mistral,ollama/llama2    # Fallback (local)
```

**Cách hoạt động:**
1. Thử Gemini → nếu OK, dùng
2. Nếu Gemini fail (429/401/network) → thử Ollama mistral
3. Nếu mistral fail → thử llama2
4. Nếu tất cả fail → raise error

**Setup Ollama:**

```bash
# 1. Cài Ollama: https://ollama.ai

# 2. Pull model
ollama pull mistral

# 3. Start server
ollama serve
# Output: Server started at http://localhost:11434

# 4. Test
curl http://localhost:11434/api/tags
# Nên thấy: {"models":[{"name":"mistral:latest",...}]}

# 5. Dùng Second Brain (sẽ tự fallback khi cần)
uv run sb tag --inbox
```

---

## 🚨 Troubleshooting

### **Lỗi: API key không đúng**

```
Error: 401 Invalid authentication credentials
```

**Fix:**
```bash
# 1. Kiểm tra .env
cat .env | grep GOOGLE_API_KEY

# 2. Lấy key mới từ https://ai.google.dev/

# 3. Update .env
GOOGLE_API_KEY=new_key_here

# 4. Test
uv run python -c "from secondbrain.llm import complete; print(complete('test'))"
```

### **Lỗi: Neo4j không kết nối**

```
Error: Service unavailable (Connection refused)
```

**Fix:**
```bash
# 1. Kiểm tra container
docker ps | grep neo4j

# 2. Nếu không chạy, start
docker compose up -d neo4j

# 3. Chờ ~30 giây
sleep 30

# 4. Test
curl http://localhost:7474
```

### **Lỗi: Port 11434 (Ollama) bị dùng**

```
Error: bind: Only one usage of each socket address
```

**Fix:**
```bash
# 1. Kill process cũ
pkill -f "ollama serve"

# 2. Hoặc check nếu đã running
curl http://localhost:11434/api/tags
# Nếu có output → OK, không cần start lại

# 3. Nếu persistent, restart máy
```

### **Lỗi: fastembed model không tải**

```
Error: Failed to download model
```

**Fix:**
```bash
# 1. Check network
ping google.com

# 2. fastembed tự tải lần 1, chờ ~5 phút

# 3. Hoặc pre-download
uv run python -c "from fastembed import SparseTextEmbedding; SparseTextEmbedding()"
```

### **Lỗi: Vault không tìm thấy**

```
Error: Vault không tìm thấy tại /path/to/vault
```

**Fix:**
```bash
# 1. Kiểm tra đường dẫn trong config
cat .env | grep VAULT_PATH

# 2. Nếu config đúng, khởi tạo vault
uv run sb init --create

# 3. Kiểm tra
ls vault/
# Nên thấy: 00_Inbox, 01_Projects, ...
```

### **Lỗi: Test fail**

```
FAILED tests/test_measure.py::test_pkg_coverage
```

**Fix:**
```bash
# 1. Chạy test với verbose
uv run pytest -v

# 2. Nếu fail liên quan Neo4j → start Neo4j
docker compose up -d neo4j

# 3. Chạy lại
uv run pytest
```

---

## 📖 Tham khảo thêm

- **CLAUDE.md** — Hướng dẫn dev + architecture
- **README.md** — Overview dự án
- **docs/measurement-report.md** — Báo cáo đo lường
- **vault/_Meta** — Dashboard Dataview

---

## 💡 Tips & Tricks

### **Tối ưu tốc độ**

```bash
# Dùng model Ollama nhanh hơn
ollama pull mistral  # nhanh + tốt
# thay vì
ollama pull llama2:13b  # chậm

# Hoặc dùng LLM rẻ hơn trên cloud
SB_LLM_MODEL=gpt-4o-mini  # $0.00015/1K token
```

### **Tiết kiệm API quota**

```bash
# Chỉ dùng --semantic khi cần (tốn 2 LLM call/note)
uv run sb measure              # Nhanh, không dùng LLM
uv run sb measure --semantic   # Tốn LLM call

# Tắt feature nặng khi offline
# (fallback tự động sang Ollama)
```

### **Privacy**

```bash
# Note nhạy cảm không gửi cloud
# → Tách vault riêng hoặc dùng Ollama local

# Hoặc encrypt folder sensitive
# vault/04_Personal_Secrets/ (encrypted)
```

---

## ✨ Tóm lắp

| Phase | Tính năng | Lệnh | Cần gì |
|-------|----------|------|--------|
| **Capture** | Viết note vào Inbox | `sb init` | Editor |
| **Organize** | Auto-tag, link, digest | `sb tag`, `sb link`, `sb digest` | LLM key |
| **Graph** | Build Knowledge Graph | `sb graph build --all` | Neo4j + LLM |
| **Query** | Hỏi-đáp | `sb ask` | Neo4j + LLM |
| **Reflect** | Review, contradiction, insight | `sb review`, `sb contradictions`, `sb insight` | LLM (tùy) |
| **Measure** | Đo lường | `sb measure [--semantic]` | LLM (--semantic) |

---

**Chúc bạn sử dụng Second Brain vui vẻ! 🧠✨**

Nếu có câu hỏi, báo ở đâu trong hướng dẫn này không rõ nhé.
