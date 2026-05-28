## Kế hoạch Update Dự án Second Brain — Phase 12–15

> Dựa trên phân tích gap so với SOTA (MemORAI 2026, PersonaAgent 2026). Mỗi phase độc lập, có thể merge riêng. Quy ước giữ nguyên theo CLAUDE.md.

---

## Phase 12 — Selective Memory Gate (Noise Filter)

**Mục tiêu:** Lọc nhiễu _trước khi_ index vào Neo4j. Đây là bước quan trọng nhất, block trực tiếp chất lượng retrieval.

### 12A — `noise_filter.py` (core module)

```
tools/secondbrain/noise_filter.py   ← module mới
tools/prompts/memory_gate.txt       ← prompt phân loại relevance
tools/prompts/noise_summary.txt     ← prompt tóm tắt nội dung bị lọc
tests/test_noise_filter.py          ← test mới
```

**Data model:**

```python
# tools/secondbrain/noise_filter.py
from dataclasses import dataclass
from enum import Enum
from typing import Optional

class ChunkRelevance(str, Enum):
    PERSONAL_SIGNAL   = "personal_signal"   # facts, decisions, beliefs, preferences → GIỮ
    KNOWLEDGE_REF     = "knowledge_ref"     # tham khảo có giá trị → GIỮ (có điều kiện)
    BOILERPLATE       = "boilerplate"       # template, header, copy-paste web → BỎ
    NOISE             = "noise"             # TODO chưa xử lý, ghi chú rác → BỎ

@dataclass
class ChunkFilterResult:
    chunk_id: str
    relevance: ChunkRelevance
    confidence: float           # 0.0–1.0
    reason: str                 # lý do LLM giải thích
    noise_summary: Optional[str] = None  # tóm tắt chunk bị lọc (preserve context)
```

**Pipeline (2 lớp, giống MemORAI dual-layer):**

```python
def filter_note_chunks(
    note_path: str,
    chunks: list[str],
    *,
    relevance_threshold: float = 0.6,   # SB_NOISE_THRESHOLD trong .env
) -> tuple[list[str], str]:
    """
    Lớp 1: Memory gate — LLM phân loại từng chunk.
    Lớp 2: Noise summary — tóm tắt chunk bị lọc để không mất context.

    Returns:
        filtered_chunks: list chunk đạt ngưỡng (đưa vào extract.py)
        noise_summary:   1 đoạn tóm tắt toàn bộ nội dung bị lọc
    """
    results: list[ChunkFilterResult] = []
    for chunk in chunks:
        result = _classify_chunk(chunk)   # gọi LLM với memory_gate.txt
        results.append(result)

    kept    = [c for c, r in zip(chunks, results)
               if r.confidence >= relevance_threshold
               and r.relevance in (ChunkRelevance.PERSONAL_SIGNAL,
                                   ChunkRelevance.KNOWLEDGE_REF)]
    dropped = [c for c, r in zip(chunks, results) if c not in kept]

    noise_summary = _summarize_dropped(dropped) if dropped else ""
    return kept, noise_summary


def filter_vault(
    folder: Optional[str] = None,
    dry_run: bool = False,
) -> FilterReport:
    """
    Quét toàn vault (hoặc 1 folder), trả về FilterReport.
    Ghi noise_summary vào YAML frontmatter field `noise_summary`.
    """
    ...
```

**Prompt `tools/prompts/memory_gate.txt`:**

```
You are a personal knowledge filter for a Second Brain system.

Classify the following text chunk from a personal note.
Output JSON: {"relevance": "<label>", "confidence": <0.0-1.0>, "reason": "<1 sentence>"}

Labels:
- personal_signal : personal facts, decisions, opinions, beliefs, commitments, preferences, lessons learned
- knowledge_ref   : referenced knowledge with personal annotation or synthesis
- boilerplate     : template text, copy-pasted content without personal annotation, headers
- noise           : raw todos without context, unprocessed scratch, placeholder text

Chunk:
"""
{chunk}
"""
```

**Prompt `tools/prompts/noise_summary.txt`:**

```
Summarize the following dropped content in 1-2 sentences.
Preserve any global context that might be useful for understanding related kept content.
Do NOT include specific details — just the gist.

Dropped chunks:
"""
{dropped_chunks}
"""
```

**Tích hợp vào `extract.py`:**

```python
# Trong extract.py — hàm extract_triples_from_note() hiện tại
# THÊM bước filter trước khi gọi LLM extract

async def extract_triples_from_note(note_path: str, ...) -> list[Triple]:
    chunks = vault_io.extract_chunks(note_path)

    # --- THÊM: noise gate ---
    if config.SB_NOISE_FILTER_ENABLED:
        from secondbrain.noise_filter import filter_note_chunks
        chunks, noise_summary = filter_note_chunks(note_path, chunks)
        if noise_summary:
            vault_io.update_frontmatter(note_path, {"noise_summary": noise_summary})
    # --- END noise gate ---

    triples = []
    for chunk in chunks:
        triples += _call_llm_extract(chunk)   # logic hiện tại
    return triples
```

**Config mới trong `.env.example`:**

```bash
SB_NOISE_FILTER_ENABLED=true
SB_NOISE_THRESHOLD=0.6          # chunk confidence >= này mới giữ
SB_NOISE_KNOWLEDGE_REF=true     # giữ knowledge_ref hay bỏ?
```

**CLI:**

```bash
uv run sb filter                 # filter toàn vault, dry-run
uv run sb filter --apply         # ghi noise_summary vào frontmatter
uv run sb filter --folder 00_Inbox
uv run sb filter --report        # in FilterReport: % giữ / % bỏ / top noise notes
```

**MCP tool mới:**

```python
"filter_note"  →  filter_note_chunks(note_path)  # Antigravity gọi khi reflect_to_brain
```

**Tests (`tests/test_noise_filter.py`):**

```python
def test_classify_personal_signal()    # chunk "Tôi quyết định dùng X vì Y" → personal_signal
def test_classify_boilerplate()        # chunk "## Template Header" → boilerplate
def test_dual_layer_output()           # kept + noise_summary không rỗng
def test_filter_vault_dry_run()        # dry_run=True không ghi file
def test_threshold_boundary()          # confidence=0.59 < threshold → bỏ
def test_idempotent()                  # chạy 2 lần, frontmatter không duplicate
```

**Definition of Done Phase 12:**

- `sb filter --report` in ra được tỷ lệ kept/dropped trên vault thật
- `sb graph build` tự động chạy filter trước extract (khi `SB_NOISE_FILTER_ENABLED=true`)
- `pytest && ruff check .` xanh

---

## Phase 13 — Persona Synthesis Layer

**Mục tiêu:** Từ vault đã lọc, tổng hợp "bản ngã AI" — persona profile phản ánh reasoning style, decision patterns, value system của người dùng cụ thể.

### 13A — `persona.py` (core module)

```
tools/secondbrain/persona.py           ← module mới
tools/prompts/persona_extract.txt      ← trích pattern từ 1 note
tools/prompts/persona_synthesize.txt   ← tổng hợp N pattern → profile
vault/_Meta/Persona_Profile.md         ← output (gitignore nếu nhạy cảm)
tests/test_persona.py
```

**Data model:**

```python
@dataclass
class PersonaSignal:
    """1 tín hiệu persona từ 1 note."""
    source_note: str
    signal_type: Literal[
        "decision",         # "Tôi chọn X vì Y"
        "value",            # "Tôi ưu tiên tốc độ hơn độ chính xác"
        "belief",           # "Tôi tin rằng..."
        "pattern",          # hành vi lặp lại
        "expertise_domain", # lĩnh vực chuyên sâu
        "anti_pattern",     # "Tôi tránh X vì..."
    ]
    content: str
    confidence: float

@dataclass
class PersonaProfile:
    """Persona tổng hợp từ toàn vault."""
    owner_name: str                          # tên người dùng
    expertise_domains: list[str]             # ["AI/ML", "System Design", ...]
    core_values: list[str]                   # ["speed > perfection", ...]
    decision_patterns: list[str]             # ["First principles thinking", ...]
    anti_patterns: list[str]                 # ["Tránh over-engineering", ...]
    reasoning_style: str                     # mô tả free-form
    knowledge_frontiers: list[str]           # areas đang học / còn mờ
    generated_at: str
    source_note_count: int

    def to_system_prompt(self) -> str:
        """Chuyển thành system prompt inject vào mọi query."""
        ...

    def to_markdown(self) -> str:
        """Lưu ra _Meta/Persona_Profile.md."""
        ...
```

**Pipeline:**

```python
def extract_persona_signals(note_path: str) -> list[PersonaSignal]:
    """
    Bước 1: Trích persona signal từ 1 note.
    Dùng prompt persona_extract.txt.
    Chỉ chạy trên note có status: review | evergreen (bỏ qua draft thuần).
    """
    ...

def synthesize_persona(
    signals: list[PersonaSignal],
    owner_name: str = "the user",
) -> PersonaProfile:
    """
    Bước 2: Tổng hợp N signals → PersonaProfile.
    Dùng prompt persona_synthesize.txt.
    Group signals by type trước, rồi gọi LLM 1 lần.
    """
    ...

def build_persona(
    vault_path: Optional[str] = None,
    save: bool = True,
    owner_name: str = "the user",
) -> PersonaProfile:
    """Entry point: quét vault → extract → synthesize → (lưu)."""
    ...

def load_persona() -> Optional[PersonaProfile]:
    """Load PersonaProfile từ _Meta/Persona_Profile.md (cache, tránh rebuild mỗi query)."""
    ...
```

**Prompt `tools/prompts/persona_extract.txt`:**

```
You are analyzing a personal note to extract signals about the note author's thinking style.

Extract up to 5 persona signals from this note. For each signal, output:
{"signal_type": "<type>", "content": "<1-2 sentence description>", "confidence": <0.0-1.0>}

Signal types:
- decision      : explicit choice made with reasoning
- value         : stated or implied priority/trade-off preference
- belief        : assertion the author treats as true
- pattern       : recurring behavior or approach
- expertise_domain : area of demonstrated deep knowledge
- anti_pattern  : explicit thing the author avoids and why

Only extract signals that are clearly personal (not generic references).
If none found, return empty list.

Note content:
"""
{note_content}
"""
```

**Prompt `tools/prompts/persona_synthesize.txt`:**

```
You are building a persona profile for "{owner_name}" based on their personal knowledge vault.

Below are persona signals extracted from {note_count} notes.
Synthesize them into a coherent profile. Be specific, not generic.

Signals:
{signals_json}

Output JSON matching this schema:
{
  "expertise_domains": ["<domain>", ...],          // max 5
  "core_values": ["<value principle>", ...],        // max 5, stated as principles
  "decision_patterns": ["<pattern>", ...],          // max 5
  "anti_patterns": ["<avoid X because Y>", ...],   // max 3
  "reasoning_style": "<2-3 sentence description of how they think>",
  "knowledge_frontiers": ["<area they're actively learning>", ...]  // max 3
}
```

**Tích hợp vào `query.py`:**

```python
# Trong ask() — inject persona vào system prompt
def ask(question: str, ...) -> QueryResult:
    persona = persona_module.load_persona()

    system_prompt = ""
    if persona:
        system_prompt = persona.to_system_prompt()
    # system_prompt inject vào llm.complete() call
    ...
```

**`Persona_Profile.md` output mẫu:**

```markdown
---
created: 2026-05-28
tags: [type/meta, type/persona]
status: evergreen
auto_generated: true
source_note_count: 47
---

# Persona Profile — [Tên người dùng]

> Auto-generated by `sb persona build`. Cập nhật: 2026-05-28

## Expertise Domains

- AI/ML Systems (GraphRAG, LLM orchestration)
- System Design (distributed systems)
- Personal Knowledge Management

## Core Values

- "Local-first & privacy over convenience"
- "Retrieval-driven design: structure follows search"
- "Idempotency as a design principle"

## Decision Patterns

- "First-principles: hỏi 'tại sao cần cái này' trước khi build"
- "Prototype nhỏ → đo → scale, không over-engineer từ đầu"

## Anti-Patterns (Tránh)

- "Tránh vendor lock-in với cloud LLM cho data nhạy cảm"

## Reasoning Style

Tiếp cận từ use case cụ thể, thiết kế ngược từ cách truy xuất.
Ưu tiên hệ thống deterministic và idempotent. Tư duy theo layered architecture.

## Knowledge Frontiers (Đang học)

- HyperGraph reasoning
- FSRS optimization
```

**CLI:**

```bash
uv run sb persona build                    # quét vault, synthesize, in ra stdout
uv run sb persona build --save             # lưu _Meta/Persona_Profile.md
uv run sb persona build --owner "Tên"     # đặt tên chủ vault
uv run sb persona show                     # đọc profile hiện tại
uv run sb persona system-prompt            # in system prompt sẽ inject vào query
```

**MCP tools mới:**

```python
"get_persona_context"   →  load_persona().to_system_prompt()
"rebuild_persona"       →  build_persona(save=True)
```

**Tests (`tests/test_persona.py`):**

```python
def test_extract_signals_decision()        # note có "Tôi quyết định X" → decision signal
def test_extract_signals_empty()           # note boilerplate → empty list
def test_synthesize_profile()              # N signals → PersonaProfile valid
def test_to_system_prompt_format()         # system prompt có đủ fields
def test_to_markdown_roundtrip()           # lưu → load lại → same data
def test_build_persona_skips_draft()       # note status:draft bị bỏ qua
def test_load_persona_cache()              # load từ file (không gọi LLM lần 2)
def test_persona_injected_in_ask()         # ask() dùng persona system prompt
```

**Definition of Done Phase 13:**

- `sb persona build --save` → file `_Meta/Persona_Profile.md` hợp lệ
- `sb ask "..."` tự động inject persona vào system prompt
- Persona profile phản ánh đúng nội dung vault (verify thủ công)

---

## Phase 14 — Query-Adaptive Retrieval (Dynamic Weighted PageRank)

**Mục tiêu:** Thay uniform graph traversal bằng retrieval có trọng số theo query — giảm noise trong kết quả, tăng precision.

### 14A — Upgrade `query.py`

```
tools/secondbrain/query.py     ← sửa _local_search(), _local_search_deep()
tests/test_adaptive_retrieval.py
```

**Cơ chế (3 bước, theo MemORAI):**

```python
# Bước 1: Multi-aspect seed finding
def _find_seed_nodes(
    question: str,
    driver: neo4j.Driver,
    top_k: int = 10,
) -> list[dict]:
    """
    Tìm seed nodes bằng HYBRID: BM25 + vector cosine + entity name match.
    Trả về nodes kèm initial_score.
    """
    q_embedding = embeddings.embed(question)

    # Vector search
    vector_hits = _vector_search_neo4j(q_embedding, top_k)
    # BM25 keyword
    bm25_hits   = _bm25_search(question, top_k)
    # Entity name exact/fuzzy match
    entity_hits = _entity_name_search(question, top_k=5)

    # Merge và deduplicate theo node id, score = weighted sum
    return _merge_hits(vector_hits, bm25_hits, entity_hits)


# Bước 2: Query-focused subgraph assembly
def _build_query_subgraph(
    seed_nodes: list[dict],
    question: str,
    driver: neo4j.Driver,
    max_nodes: int = 50,       # SB_SUBGRAPH_MAX_NODES
    max_hops: int = 2,
) -> nx.DiGraph:
    """
    Từ seed nodes, mở rộng tối đa max_hops.
    Edge weight = cosine(edge_content_embedding, question_embedding).
    Prune edges với weight < SB_EDGE_WEIGHT_THRESHOLD.
    Giới hạn max_nodes để tránh traversal toàn graph (key anti-noise).
    """
    G = nx.DiGraph()

    q_embedding = embeddings.embed(question)

    for seed in seed_nodes:
        neighbors = _get_neighbors_neo4j(seed["id"], max_hops)
        for node, edge_data in neighbors:
            edge_content = edge_data.get("content", edge_data.get("type", ""))
            edge_emb = embeddings.embed(edge_content)
            weight = _cosine(q_embedding, edge_emb)

            if weight >= config.SB_EDGE_WEIGHT_THRESHOLD:   # default 0.3
                G.add_edge(seed["id"], node["id"], weight=weight)

    # Trim to max_nodes by node degree weighted by seed proximity
    return _trim_subgraph(G, max_nodes)


# Bước 3: Dynamic Weighted PageRank
def _dynamic_pagerank(
    subgraph: nx.DiGraph,
    seed_nodes: list[dict],
    personalization: Optional[dict] = None,
) -> dict[str, float]:
    """
    PageRank với:
    - edge weights từ query-cosine (bước 2)
    - personalization vector = seed node initial_scores (normalize)
    Returns: {node_id: pagerank_score}
    """
    personalization_vec = {
        n["id"]: n["initial_score"]
        for n in seed_nodes
        if n["id"] in subgraph.nodes
    }
    # Normalize
    total = sum(personalization_vec.values()) or 1
    personalization_vec = {k: v/total for k, v in personalization_vec.items()}

    return nx.pagerank(
        subgraph,
        weight="weight",
        personalization=personalization_vec,
        alpha=0.85,
        max_iter=100,
    )
```

**Tích hợp vào `ask()` hiện tại:**

```python
def _local_search(question: str, driver, ...) -> list[SearchResult]:
    # REPLACE logic cũ bằng pipeline 3 bước
    seeds    = _find_seed_nodes(question, driver)
    subgraph = _build_query_subgraph(seeds, question, driver)
    scores   = _dynamic_pagerank(subgraph, seeds)

    # Lấy top-k nodes theo PageRank score
    top_nodes = sorted(scores.items(), key=lambda x: x[1], reverse=True)[:10]
    return _nodes_to_search_results(top_nodes, driver)
```

**Config mới:**

```bash
SB_SUBGRAPH_MAX_NODES=50
SB_EDGE_WEIGHT_THRESHOLD=0.3
SB_PAGERANK_ALPHA=0.85
```

**Provenance enrichment (thêm vào SearchResult):**

```python
@dataclass
class SearchResult:
    # Fields hiện tại...
    node_id:     str
    content:     str
    score:       float
    source_note: str

    # THÊM:
    pagerank_score:  float          # score từ Dynamic PageRank
    seed_distance:   int            # số hop từ seed node gần nhất
    provenance_path: list[str]      # [note_title → entity → relation → answer]
    edge_weights:    list[float]    # trọng số các edge trong path
```

**Tests (`tests/test_adaptive_retrieval.py`):**

```python
def test_find_seed_nodes_hybrid()           # merge vector + BM25 + entity hits
def test_build_subgraph_prunes_low_weight() # edge < threshold bị bỏ
def test_subgraph_respects_max_nodes()      # không vượt quá 50 nodes
def test_pagerank_personalized()            # seed nodes có score cao hơn
def test_provenance_path_populated()        # SearchResult có provenance_path
def test_query_adaptive_vs_uniform()        # adaptive precision >= uniform (mock graph)
```

**Definition of Done Phase 14:**

- `sb ask "..."` sử dụng Dynamic Weighted PageRank
- Kết quả trả về kèm `provenance_path` (có thể trace từ answer → source)
- Latency trung bình vẫn < 30 000 ms (benchmark với vault thật)

---

## Phase 15 — Real Benchmark & Evaluation

**Mục tiêu:** Thay thế unit test mock bằng evaluation thực đo được chất lượng end-to-end. Đây là điều kiện để biết Phase 12–14 có thực sự cải thiện hay không.

### 15A — `benchmark.py` (core module)

```
tools/secondbrain/benchmark.py         ← module mới
tools/prompts/qa_generate_persona.txt  ← sinh Q&A từ vault + persona context
tools/prompts/qa_judge_faithfulness.txt← LLM-as-judge đánh giá answer
docs/benchmark-report.md              ← output
tests/test_benchmark.py
```

**Data model:**

```python
@dataclass
class BenchmarkQA:
    question:          str
    ground_truth:      str           # answer đúng từ note gốc
    source_note:       str
    question_type:     Literal[
        "factual",      # "X là gì?"
        "reasoning",    # "Tại sao tôi chọn X?"  ← test persona
        "multi_hop",    # "Liên hệ giữa X và Y?"
        "temporal",     # "Gần đây tôi nghĩ gì về X?"
    ]

@dataclass
class BenchmarkResult:
    qa:                BenchmarkQA
    system_answer:     str           # output từ sb ask
    recall_at_k:       float         # source note có trong top-k?
    faithfulness:      float         # 0.0–1.0 (LLM judge)
    answer_relevance:  float         # 0.0–1.0 (LLM judge)
    latency_ms:        float

@dataclass
class BenchmarkReport:
    total_questions:     int
    by_type:             dict[str, dict]   # metrics per question_type
    avg_recall_at_3:     float
    avg_faithfulness:    float
    avg_answer_relevance:float
    avg_latency_ms:      float
    noise_filter_impact: Optional[dict]   # so sánh có/không noise filter
    persona_impact:      Optional[dict]   # so sánh có/không persona
    generated_at:        str
```

**Pipeline:**

```python
def generate_qa_pairs(
    vault_path: str,
    n_per_note: int = 2,           # sinh tối đa 2 Q&A per note
    question_types: list[str] = None,
    min_note_status: str = "review",  # chỉ dùng review/evergreen
) -> list[BenchmarkQA]:
    """
    Bước 1: Sinh Q&A từ vault.
    Dùng prompt qa_generate_persona.txt (version nâng cấp có persona context).
    Lưu vào docs/benchmark_qa.jsonl (ground truth, không commit lên git).
    """
    ...

def run_benchmark(
    qa_pairs: list[BenchmarkQA],
    *,
    use_noise_filter: bool = True,
    use_persona: bool = True,
    use_adaptive: bool = True,
    recall_k: int = 3,
) -> BenchmarkReport:
    """
    Bước 2: Chạy từng Q&A qua sb ask, đo metrics.
    Hỗ trợ A/B comparison: chạy 2 lần (có/không feature) → so sánh.
    """
    ...

def save_report(report: BenchmarkReport) -> str:
    """Lưu ra docs/benchmark-report.md."""
    ...
```

**Prompt `tools/prompts/qa_generate_persona.txt`:**

```
You are generating evaluation questions for a personal knowledge base.

Given the note below and the owner's persona context, generate {n} questions that:
1. Have definitive answers grounded in the note
2. Mix question types: factual / reasoning / multi_hop / temporal
3. "reasoning" questions should require knowing the owner's decision style

For each question output:
{"question": "...", "ground_truth": "...", "question_type": "<type>"}

Persona context:
{persona_summary}

Note:
"""
{note_content}
"""
```

**CLI:**

```bash
uv run sb benchmark generate             # sinh Q&A pairs từ vault
uv run sb benchmark generate --n 3       # 3 Q/note
uv run sb benchmark run                  # chạy evaluation
uv run sb benchmark run --no-persona     # A/B: không dùng persona
uv run sb benchmark run --no-filter      # A/B: không dùng noise filter
uv run sb benchmark compare              # so sánh runs gần nhất → bảng diff
uv run sb benchmark report               # in docs/benchmark-report.md
```

**Kết quả mong đợi (sau Phase 12–15):**

| Metric               | Baseline (Phase 11) | Target (Phase 15) |
| -------------------- | ------------------- | ----------------- |
| Recall@3             | ~? (chưa đo)        | > 0.65            |
| Faithfulness         | ~? (chưa đo)        | > 0.70            |
| Reasoning Q accuracy | ~?                  | > 0.50            |
| Latency avg          | < 30 000 ms         | < 20 000 ms       |

**Tests (`tests/test_benchmark.py`):**

```python
def test_generate_qa_question_types()       # đủ 4 loại question type
def test_generate_qa_skips_draft()          # note draft bị bỏ qua
def test_run_benchmark_recall()             # recall@k tính đúng
def test_run_benchmark_ab_comparison()      # A/B diff report populated
def test_save_report_markdown()             # output file valid markdown
def test_benchmark_idempotent()             # chạy 2 lần, ground truth không đổi
```

---

## Tổng quan Lộ trình & Phụ thuộc

```
Phase 12 (Noise Gate)
    ↓
Phase 13 (Persona)  ←── cần vault đã lọc từ Phase 12
    ↓
Phase 14 (Adaptive Retrieval)  ←── inject persona từ Phase 13
    ↓
Phase 15 (Benchmark)  ←── đo impact của cả 3 phase trên
```

### File thay đổi tổng hợp

| File                                | Hành động                                                         | Phase  |
| ----------------------------------- | ----------------------------------------------------------------- | ------ |
| `tools/secondbrain/noise_filter.py` | Tạo mới                                                           | 12     |
| `tools/secondbrain/persona.py`      | Tạo mới                                                           | 13     |
| `tools/secondbrain/benchmark.py`    | Tạo mới                                                           | 15     |
| `tools/secondbrain/extract.py`      | Sửa: thêm noise gate                                              | 12     |
| `tools/secondbrain/query.py`        | Sửa: Dynamic PageRank                                             | 14     |
| `tools/secondbrain/cli.py`          | Sửa: thêm `filter`, `persona`, `benchmark` cmds                   | 12–15  |
| `tools/secondbrain/mcp_server.py`   | Sửa: thêm `filter_note`, `get_persona_context`, `rebuild_persona` | 12–13  |
| `tools/prompts/`                    | Thêm 5 prompt mới                                                 | 12–15  |
| `.env.example`                      | Thêm 5 biến mới                                                   | 12, 14 |
| `vault/_Meta/Persona_Profile.md`    | Auto-generated                                                    | 13     |
| `docs/benchmark-report.md`          | Auto-generated                                                    | 15     |
| `docs/benchmark_qa.jsonl`           | Auto-generated, gitignore                                         | 15     |

### Cập nhật CLAUDE.md sau khi hoàn thành

```markdown
## Trạng thái hiện tại: Phase 0–15 hoàn thành. ~160+ unit test xanh.

Phase 12: Selective Memory Gate (Noise Filter)
Phase 13: Persona Synthesis Layer ("AI mang tên ◯◯")
Phase 14: Query-Adaptive Retrieval (Dynamic Weighted PageRank)
Phase 15: Real Benchmark & End-to-End Evaluation
```

---

Bạn muốn tôi bắt đầu implement từ Phase nào trước? Theo thứ tự lý tưởng là **Phase 12 → 13 → 14 → 15**, vì mỗi phase phụ thuộc phase trước. Hoặc nếu muốn thấy kết quả nhanh nhất, có thể làm **Phase 15 trước** để có baseline đo lường, rồi quay lại implement 12–14.
