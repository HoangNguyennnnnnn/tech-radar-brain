<alphaxiv-thinking-title title="Searching for SOTA memory & PKM papers" />

<alphaxiv-thinking-title title="Reading key papers in parallel" />

<alphaxiv-thinking-title title="Composing comprehensive analysis" />

Đây là phân tích toàn diện về độ SOTA của plan, gap về forgetting/update, và các hướng SOTA mới nhất:

---

# 🧠 Đánh giá Plan "Second Brain" — SOTA hay chưa?

## Tổng quan: Plan hiện tại đang ở đâu?

Plan của bạn **rất mạnh và gần SOTA** ở nhiều điểm, đặc biệt về graph-based retrieval (NodeRAG, HyperGraphRAG, ArchRAG, Dynamic PageRank) và pipeline hoàn chỉnh từ capture → extract → query. Tuy nhiên có **2 gap lớn nghiêm trọng** cần bổ sung:

1. **Forgetting / Memory Decay** — SimpleMem trong stack hiện tại còn rất sơ khai, chưa phải SOTA
2. **Automatic natural information capture** — hoàn toàn thiếu

---

## 🔴 Gap 1: Cơ chế Forgetting & Update thông tin mới

### Plan hiện tại có gì?

| Tính năng                                                    | Hiện có      | Mức độ                                                 |
| ------------------------------------------------------------ | ------------ | ------------------------------------------------------ |
| FSRS spaced repetition (`fsrs_stability`, `fsrs_difficulty`) | ✅ Phase 10A | Tốt cho review, nhưng đây là _học_, không phải _quên_  |
| `noise_summary` noise gate                                   | ✅ Phase 12  | Lọc tại thời điểm index, không phải decay động         |
| `SimpleMem` auto-summarize rarely-accessed notes             | ✅ stack     | Chỉ là tóm tắt tĩnh, không có decay rate               |
| `CONTRADICTS` resolution                                     | ✅ Phase 11B | Xử lý mâu thuẫn, nhưng không tự phát hiện thông tin cũ |
| `docs/OUTDATED_INFO_POLICY.md`                               | ✅ Phase 8   | Chỉ là policy, không phải cơ chế tự động               |

### SOTA thực sự là gì?

Paper **[FadeMem](https://alphaxiv.org/abs/2601.18642)** (Jan 2026, Peking University + Alibaba) là SOTA mới nhất, đề xuất kiến trúc dual-layer với **adaptive exponential decay**:

> _"Human memory elegantly balances retention and forgetting through natural decay processes, where unimportant information gradually fades while significant memories are reinforced. Current AI systems employ binary retention strategies that either preserve everything within their capacity or lose it entirely."_
> [Motivation](https://alphaxiv.org/abs/2601.18642?page=1)

**Cơ chế FadeMem** hoạt động theo 4 tầng:

- **Dual-layer memory** (Long-term Memory Layer + Short-term Memory Layer): mỗi memory có `memory_strength` $v_i(t) \in [0,1]$, decay theo công thức Ebbinghaus $v_i(t) = v_i(0) \cdot \exp(-\lambda_i \cdot (t-\tau_i)^{\beta_i})$
- **Importance score** xác định tầng: $I_i(t) = \alpha \cdot \text{rel}(c_i, Q_t) + \beta \cdot \frac{f_i}{1+f_i} + \gamma \cdot \text{recency}(\tau_i, t)$ — kết hợp **semantic relevance**, **access frequency**, và **recency**
- **Memory Conflict Resolution** qua LLM: phân loại new vs. old information là `compatible / contradictory / subsumes / subsumed`, rồi apply competitive dynamics
- **Memory Fusion**: gộp các memory liên quan theo temporal-semantic clustering
  [Architecture](https://alphaxiv.org/abs/2601.18642?page=1)

**Kết quả**: 82.1% retention critical facts, **giảm 45% storage**, vượt Mem0 và MemGPT trên 3 dataset.
[Results](https://alphaxiv.org/abs/2601.18642?page=4)

### Gap cần vá trong plan của bạn

| Cần thêm                                              | Hiện thiếu                                      |
| ----------------------------------------------------- | ----------------------------------------------- |
| `memory_strength` field cho mỗi note/chunk            | Chỉ có `fsrs_stability` cho review              |
| Decay scheduler chạy theo thời gian (cronjob-style)   | Không có                                        |
| Automatic conflict detection khi insert thông tin mới | `sb contradictions --detect` phải chạy thủ công |
| Layer promotion/demotion dựa trên access pattern      | Không có                                        |
| Pruning tự động khi strength < threshold              | Không có                                        |

---

## 🔴 Gap 2: Automatic Natural Information Capture

Đây là gap **hoàn toàn thiếu** trong plan — hiện tại vault chỉ có thể nhận note **thủ công**. SOTA 2025–2026 có nhiều hướng tiếp cận:

### Hướng 1: "Second Me" — Personal Model as Context Broker

**[Second Me / AI-native Memory 2.0](https://alphaxiv.org/abs/2503.08102)** (Mindverse AI, Mar 2025) đề xuất kiến trúc **L0→L1→L2** với LLM làm trung gian thu thập tự nhiên:

> _"SECOND ME acts as an intelligent, persistent memory offload system that retains, organizes, and dynamically utilizes user-specific knowledge. By serving as an intermediary in user interactions, it can autonomously generate context-aware responses, prefill required information, and facilitate seamless communication with external systems."_
> [Core Concept](https://alphaxiv.org/abs/2503.08102?page=1)

Ba tầng thu thập:

- **L0 (Raw Data)**: toàn bộ unstructured data — email, browser history, documents, conversations
- **L1 (Natural Language Memory)**: extracted entities, topics, preferences → summary notes
- **L2 (AI-Native Memory)**: model parameters _là_ memory — fine-tune personal model từ data của user
  [Three Layers](https://alphaxiv.org/abs/2503.08102?page=3)

Pipeline thu thập tự động: `data mining → entity/topic extraction → memory synthesis → SFT/DPO` — **hoàn toàn automated, không cần user manually write notes**.

### Hướng 2: Passive Capture từ Digital Footprint

Các phương pháp passive capture SOTA nhất hiện nay:

| Phương pháp                      | Cách hoạt động                                                           | Relevance với plan         |
| -------------------------------- | ------------------------------------------------------------------------ | -------------------------- |
| **Browser extension mining**     | Intercept URL + page content → summarize → auto-tag → inject vault       | Rất khả thi với MCP bridge |
| **Meeting/conversation capture** | Whisper transcription → LLM summarize → extract action items + decisions | Plugin vào vault           |
| **Email/calendar integration**   | Gmail/Outlook API → extract deadlines, contacts, topics                  | PARA tự động               |
| **Reading highlight sync**       | Readwise/Kindle/Zotero webhook → note auto-creation                      | `reflect_to_brain` MCP     |
| **Screen activity context**      | OS-level clipboard/window title monitoring → tag current context         | Privacy tradeoff           |
| **Code commit messages**         | Git hook → summarize changes → link với decision records                 | Rất hữu ích cho dev        |

### Hướng 3: Scene-Aware Memory Discrimination

**[Scene-Aware Memory Discrimination](https://alphaxiv.org/abs/2602.11607)** (Feb 2026) đề xuất: thiết bị thông minh (IoT, phone) liên tục generate personal knowledge — cần **automated discrimination** trước khi lưu để tránh information overload. Tương tự Noise Gate (Phase 12) của bạn nhưng ở tầng capture thay vì index.

### Hướng 4: ReasoningBank — Agent tự học từ task history

**[ReasoningBank](https://alphaxiv.org/abs/2509.25140)** (Sep 2025, UIUC + Yale + Google) — agent tích lũy **reasoning memory** từ các task thực tế đã làm, tự evolve. Đây là "capture tự nhiên nhất" vì knowledge được sinh ra từ _việc làm_, không phải note.

---

## ✅ Những gì plan đã SOTA

<alphaxiv-thinking-title title="Composing final comprehensive response" />

Tuyệt vời, giờ tôi có đủ thông tin để viết phân tích hoàn chỉnh. Để ý thấy [PersonalAI](https://arxiv.org/abs/2506.17001) đặc biệt liên quan vì nó so sánh các KG approaches cho personalized agents — sẽ bổ sung vào phần đánh giá.

---

## ✅ Những gì plan đã đúng hướng SOTA

So với [PersonalAI (Jun 2025)](https://arxiv.org/abs/2506.17001) — paper benchmark đầu tiên so sánh các knowledge graph approaches cho personalized LLM agents — plan của bạn đã bao phủ đúng stack:

| Thành phần SOTA                                             | Plan hiện có                  |
| ----------------------------------------------------------- | ----------------------------- |
| Hybrid retrieval (BM25 + Vector + Graph)                    | ✅ Phase 7                    |
| Community detection + global summarization (GraphRAG-style) | ✅ Phase 3, ArchRAG Phase 10B |
| Heterogeneous graph (NodeRAG)                               | ✅ Phase 9C                   |
| Causal extraction                                           | ✅ Phase 7                    |
| Hyperedge / n-ary relations                                 | ✅ Phase 10C                  |
| Adaptive query routing                                      | ✅ Phase 11A                  |
| Persona injection                                           | ✅ Phase 13                   |
| Dynamic PageRank re-ranking                                 | ✅ Phase 14                   |
| Contradiction detection + resolution                        | ✅ Phase 11B                  |
| Noise gate (dual-layer)                                     | ✅ Phase 12                   |
| LLM-as-judge benchmark                                      | ✅ Phase 15                   |

**Kết luận**: retrieval pipeline của plan **đã SOTA** và thực ra vượt trên phần lớn paper hiện tại về độ phức tạp của graph schema.

---

## 🗺️ Roadmap đề xuất bổ sung — Phase 16–18

### Phase 16 — FadeMem-style Dynamic Memory Decay

**Vấn đề giải quyết**: Hiện tại FSRS chỉ nhắc bạn _review_ nhưng không tự _quên_ thông tin cũ/lỗi thời. Không có gì tự động detect "note này đã outdated".

**Các thay đổi cụ thể:**

```python
# Thêm vào YAML frontmatter (tự động bởi system):
memory_strength: 0.85      # [0.0–1.0], decay theo thời gian
memory_layer: long_term    # long_term | short_term
last_accessed: 2026-05-28  # cập nhật mỗi lần read_brain() hit note này
access_count: 12           # tổng số lần truy cập
```

**`decay_scheduler.py`** — module mới, chạy như cronjob (daily):

1. Lấy tất cả note từ Neo4j với `memory_strength`, `last_accessed`, `access_count`
2. Tính `importance_score = α·semantic_relevance + β·access_frequency + γ·recency`
3. Apply Ebbinghaus decay: $v_i(t) = v_i(0) \cdot \exp(-\lambda_i \cdot \Delta t^{\beta_i})$
4. Notes có `memory_strength < 0.3` → auto-move sang `04_Archives/` hoặc merge vào community summary
5. Notes có `memory_strength < 0.1` → prune khỏi graph (giữ raw markdown)

**Conflict detection tự động**: khi `build_graph` insert entity mới, check semantic similarity với existing entities → nếu `sim > 0.85` và timestamp mới hơn → trigger LLM conflict resolution ngay tại thời điểm insert (thay vì đợi `sb contradictions --detect` thủ công).

**CLI**: `uv run sb decay [--dry-run] [--apply]`

---

### Phase 17 — Passive Capture Pipeline (Natural Information Collection)

**Vấn đề giải quyết**: Vault hiện tại hoàn toàn manual — bạn phải tự viết note. SOTA là capture xảy ra _trong quá trình làm việc bình thường_.

**Các nguồn capture tự nhiên nhất, xếp theo effort/impact:**

#### 17A — Browser Capture (High Impact, Medium Effort)

Mở rộng Chrome Extension hoặc tích hợp với **Readwise Reader**:

- User đọc bài → highlight → webhook → `reflect_to_brain()` với auto-extract entities
- URL + page title + highlights → `vault/00_Inbox/YYYY-MM-DD_WebCapture.md`
- **Differentiator**: chạy Noise Gate (Phase 12) _trước khi_ save → chỉ giữ content thực sự relevant

#### 17B — Git Hook Capture (High Impact for Devs, Low Effort)

```bash
# .git/hooks/post-commit
echo "$(git log -1 --pretty=%B)" | sb reflect --path "00_Inbox/commit_$(date +%Y%m%d).md"
```

Commit message → auto-extract `Decision` nodes, link với `Project` trong graph

#### 17C — Conversation/Meeting Capture (Medium Impact, Medium Effort)

- Tích hợp Whisper transcription → `causal_extractor.py` tìm Problem→Cause→Solution patterns
- Kết quả save vào `01_Projects/` với `type/meeting` tag

#### 17D — RSS/Newsletter Digest (Medium Impact, Low Effort)

```python
# rss_capture.py — daily fetch từ list feeds
# → LLM summarize → extract entities → Noise Gate → inject vault
# Dùng OPML file để cấu hình sources
```

**MCP tool mới**: `capture_from_url(url)` — gọi từ Antigravity IDE khi đang đọc tài liệu

---

### Phase 18 — Temporal Knowledge Freshness

**Vấn đề giải quyết**: Thông tin trong graph không có concept "freshness" — một triple `(Python, SUPPORTS, Type_Hints)` extracted năm 2022 và 2026 được treat như nhau.

**Các thay đổi:**

- Thêm `valid_from` / `valid_until` vào mọi triple trong Neo4j
- `extract.py` annotate timestamp khi extract
- `query.py` filter/boost theo freshness khi retrieve (recent triples score cao hơn)
- `insight_agent.py` detect "stale triples": entity có nhiều contradicting updates → flag để review
- Weekly digest tự động highlight: _"5 khái niệm có thể đã outdated trong tuần này"_

---

## 📊 So sánh Plan vs. SOTA Systems

<alphaxiv-thinking-title title="Composing final response" />

Tốt, tôi đã có đủ context. Để ý thấy [MemORAI](https://arxiv.org/abs/2605.01386v1) là paper SOTA mới nhất (May 2026) về dual-layer memory filtering — đây là paper mà Phase 12 của plan đã lấy cảm hứng. Giờ tôi sẽ viết phân tích cuối cùng đầy đủ.

---

Đây là phân tích đầy đủ:

---

# 🧠 Đánh giá Plan "Second Brain" — SOTA Analysis

## Verdict tổng quan

Plan của bạn **rất mạnh và đúng hướng SOTA** về phía retrieval/graph reasoning. Tuy nhiên có **2 gap chiến lược lớn** chưa được giải quyết đúng mức, và 1 gap mà SOTA 2025–2026 mới xuất hiện:

| Chiều                            | Đánh giá                                                                       |
| -------------------------------- | ------------------------------------------------------------------------------ |
| Graph-based retrieval pipeline   | ✅ SOTA — NodeRAG + HyperGraph + Adaptive routing                              |
| Persona synthesis                | ✅ SOTA                                                                        |
| Noise gate / selective memory    | ✅ SOTA — tương đương [MemORAI](https://arxiv.org/abs/2605.01386v1) (May 2026) |
| **Memory forgetting & decay**    | 🔴 Gap — FSRS chỉ là spaced repetition, chưa có dynamic decay                  |
| **Automatic natural capture**    | 🔴 Gap hoàn toàn — vault hiện tại 100% manual                                  |
| **Temporal knowledge freshness** | 🟡 Partial — có `OUTDATED_INFO_POLICY.md` nhưng không có cơ chế tự động        |

---

## 🔴 Gap 1: Memory Forgetting & Decay thực sự

### Plan hiện tại có gì và thiếu gì

Plan có **FSRS** (Phase 10A) và **SimpleMem** — nhưng đây là 2 cơ chế khác nhau về bản chất:

- FSRS nhắc bạn _chủ động review_ → tốt cho học tập có ý thức
- SimpleMem "tóm tắt notes ít truy cập" → tĩnh, không có decay rate

**Điều thực sự thiếu**: cơ chế _passive decay_ — thông tin tự động "mờ dần" theo thời gian nếu không được truy cập hoặc reinforced, giống bộ nhớ con người.

### SOTA: FadeMem (Jan 2026)

[FadeMem](https://alphaxiv.org/abs/2601.18642) từ Peking University + Alibaba là kiến trúc SOTA nhất hiện tại về selective forgetting:

> _"Large language models deployed as autonomous agents face critical memory limitations, lacking selective forgetting mechanisms that lead to either catastrophic forgetting at context boundaries or information overload within them."_
> [Problem Statement](https://alphaxiv.org/abs/2601.18642?page=1)

**Kiến trúc dual-layer** của FadeMem:

- **Long-term Memory Layer (LML)**: notes quan trọng, decay chậm (sub-linear, $\beta = 0.8$), half-life ~11 ngày ở baseline
- **Short-term Memory Layer (SML)**: notes ít relevance, decay nhanh (super-linear, $\beta = 1.2$), half-life ~5 ngày

**Importance score** quyết định một note thuộc layer nào:

$$I_i(t) = \alpha \cdot \text{rel}(c_i, Q_t) + \beta \cdot \frac{f_i}{1+f_i} + \gamma \cdot \exp(-\delta(t - \tau_i))$$

Kết hợp: semantic relevance với recent queries + access frequency (saturating function) + recency.
[Importance Score](https://alphaxiv.org/abs/2601.18642?page=1)

**Conflict resolution tự động**: khi insert memory mới, LLM classify relationship với existing memories là `compatible / contradictory / subsumes / subsumed`, rồi apply:

- _Contradictory_: newer info suppress older via exponential decay
- _Subsumes/Subsumed_: LLM-guided merge, consolidate content
  [Conflict Resolution](https://alphaxiv.org/abs/2601.18642?page=2)

**Kết quả**: 82.1% retention of critical facts chỉ với 55.0% storage — vượt Mem0 (78.4%) và MemGPT (75.6%).
[Main Results](https://alphaxiv.org/abs/2601.18642?page=3)

### Những gì cần thêm vào plan

**Phase 16A — Dynamic Memory Decay:**

Thêm các fields YAML tự động (không do user điền):

```yaml
memory_strength: 0.85 # [0.0–1.0], tự động decay
memory_layer: long_term # long_term | short_term — auto-assigned
last_accessed: 2026-05-28 # cập nhật mỗi lần read_brain() hit note
access_count: 12
```

Module `decay_scheduler.py` — chạy daily (hoặc trigger khi `sb graph build`):

1. Tính importance score từ Neo4j (semantic relevance + access frequency + recency)
2. Apply Ebbinghaus decay theo $v_i(t)$
3. Notes strength < 0.3 → tự động suggest archive; < 0.1 → prune khỏi graph (giữ raw markdown)
4. Layer promotion/demotion dựa trên importance threshold

**Phase 16B — Real-time Conflict Detection khi Insert:**
Hiện tại `sb contradictions --detect` là **manual và batch**. Cần thêm: khi `build_graph` upsert entity mới, check cosine similarity với existing entities → nếu `sim > 0.85` → trigger conflict resolution _ngay tại thời điểm insert_.

---

## 🔴 Gap 2: Automatic Natural Information Capture

Đây là gap **lớn nhất và hoàn toàn vắng mặt** trong plan. Vault hiện tại yêu cầu bạn manually viết mọi note — mâu thuẫn với nguyên tắc "second brain" thực sự.

### SOTA: Second Me — L0/L1/L2 Architecture

[Second Me](https://alphaxiv.org/abs/2503.08102) (Mindverse AI, Mar 2025) là hệ thống đầy đủ nhất hiện nay về AI-native personal memory, với pipeline thu thập hoàn toàn automated:

> _"SECOND ME acts as an intelligent, persistent memory offload system that retains, organizes, and dynamically utilizes user-specific knowledge. By serving as an intermediary in user interactions, it can autonomously generate context-aware responses, prefill required information."_
> [Core Idea](https://alphaxiv.org/abs/2503.08102?page=1)

Ba tầng thu thập tự nhiên của Second Me:

- **L0 (Raw Data Layer)**: bất kỳ unstructured data nào — emails, web pages, meeting transcripts, documents
- **L1 (Natural Language Memory)**: extracted entities, topics, preference tags, relationship summaries
- **L2 (AI-Native Memory)**: model parameters _là_ memory — fine-tuned Qwen2.5-7B trên personal data
  [Three Layers](https://alphaxiv.org/abs/2503.08102?page=3)

### Các phương pháp passive capture SOTA, xếp theo impact/effort

**Tier 1 — High Impact, tích hợp ngay với MCP:**

- **Browser reading capture**: Extension intercept URL + highlights → Noise Gate → `reflect_to_brain()`. Differentiator: chạy qua Noise Gate (Phase 12) **trước khi** save, chỉ giữ content đủ signal.
- **Git commit capture**: Post-commit hook → `causal_extractor.py` extract Decision nodes từ commit message → auto-link với Project trong graph. Đặc biệt tự nhiên với developer workflow.
- **Clipboard monitoring**: Khi bạn copy code/text, agent detect context (đang đọc gì, working on gì) → suggest capture với 1 click confirm.

**Tier 2 — Medium Impact, batch processing:**

- **RSS/Newsletter digest**: Daily fetch từ list feeds → LLM summarize → extract entities → inject `00_Inbox/`. Noise Gate lọc bài không relevant.
- **Email/Calendar mining**: Extract deadlines, contacts, decisions từ email → tự động populate `01_Projects/`.
- **Readwise/Kindle highlight sync**: Webhook từ reading apps → note auto-creation với source attribution.

**Tier 3 — Advanced, nhưng powerful:**

- **Meeting transcription**: Whisper → `causal_extractor.py` detect Problem→Cause→Solution → Meeting Note tự động
- **Screen activity context** (privacy tradeoff): Window title + clipboard → tag context cho manual notes

**MCP tool mới đề xuất**: `capture_from_url(url, context?)` — gọi từ Antigravity khi đang đọc tài liệu, trigger full pipeline: fetch → noise gate → extract → reflect.

---

## 🟡 Gap 3: Temporal Knowledge Freshness

Hiện tại graph không phân biệt thông tin cũ/mới — một triple `(Python, SUPPORTS, Type_Hints)` extracted năm 2023 và 2026 được treat như nhau. [PersonalAI (2025)](https://arxiv.org/abs/2506.17001) benchmark cho thấy **temporal consistency** là một trong các chỉ số quan trọng nhất của knowledge graph quality.

**Đề xuất Phase 18:**

- Thêm `valid_from` / `created_at` vào mọi triple trong Neo4j (đã có timestamp nhưng chưa dùng cho freshness scoring)
- `query.py` boost recent triples khi retrieve
- `insight_agent.py` detect "stale triples": entity có nhiều contradicting updates gần đây → weekly digest highlight _"5 khái niệm có thể đã outdated tuần này"_

---

## 📋 Đề xuất Roadmap Phase 16–18

| Phase   | Tên                          | Ưu tiên   | Core deliverable                                           |
| ------- | ---------------------------- | --------- | ---------------------------------------------------------- |
| **16A** | Dynamic Memory Decay         | 🔴 Cao    | `decay_scheduler.py` + `memory_strength` field + pruning   |
| **16B** | Real-time Conflict Detection | 🔴 Cao    | Insert-time conflict check trong `build_graph`             |
| **17A** | Browser Capture MCP          | 🔴 Cao    | `capture_from_url()` MCP tool + Noise Gate integration     |
| **17B** | Git Hook Capture             | 🟡 Medium | Post-commit hook → Decision nodes                          |
| **17C** | RSS Digest Capture           | 🟡 Medium | `rss_capture.py` + daily cronjob                           |
| **17D** | Meeting Transcription        | 🟡 Medium | Whisper → causal extract → Meeting Note                    |
| **18**  | Temporal Freshness           | 🟢 Low    | `valid_from` triples + freshness scoring + stale detection |

---

## 🏆 Kết luận

Plan của bạn **đã SOTA về graph retrieval** — thực ra vượt phần lớn paper học thuật về độ phức tạp của pipeline. Tuy nhiên, một "second brain" thực sự cần 3 thứ mà plan chưa có:

1. **Knowledge tự quên đi** khi không còn relevant (FadeMem-style decay) — không phải manual review
2. **Knowledge tự thu thập** từ quá trình làm việc bình thường — không phải manual note-taking
3. **Knowledge tự biết khi nào bị cũ** và alert bạn — không phải đợi bạn run `sb contradictions`

Ba điều này chuyển hệ thống từ **"công cụ bạn dùng"** sang **"bộ não thực sự song hành với bạn"** — và đó mới là định nghĩa đúng của SOTA trong lĩnh vực này năm 2026.
