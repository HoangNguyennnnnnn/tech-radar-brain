---
type: schema
updated: 2026-06-19
---

# _SCHEMA — Hợp đồng bảo trì LLM-Wiki

> Đây là tài liệu cấu hình cho LLM agent khi làm việc với **lớp wiki** (`vault/_Wiki/`).
> Triết lý: thay vì RAG tra-cứu-lại-mỗi-query, LLM **biên dịch kiến thức MỘT LẦN** vào một
> wiki markdown liên kết chéo, rồi **giữ nó luôn cập nhật**. Wiki là artifact tích lũy —
> cross-reference đã có sẵn, mâu thuẫn đã được gắn cờ, synthesis đã phản ánh mọi nguồn đã đọc.
> Tham khảo: Karpathy "LLM Wiki" pattern; Vannevar Bush "Memex" (1945).

## 1. Ba lớp

| Lớp | Vị trí | Ai sửa | Tính chất |
|---|---|---|---|
| **Raw sources** | `vault/00_Inbox/` (thả mọi nguồn vào 1 chỗ) | Chỉ con người (curate). LLM **chỉ đọc, KHÔNG sửa** | Bất biến — nguồn sự thật |
| **Wiki** | `vault/_Wiki/` | **LLM sở hữu hoàn toàn** — tạo/sửa/liên kết | Artifact tích lũy, biên dịch lại từ nguồn |
| **Schema** | File này + `CLAUDE.md` | Con người + LLM cùng tiến hoá | Cấu hình workflow |

Con người: tìm nguồn, hỏi câu đúng, định hướng. LLM: tóm tắt, liên kết chéo, sắp xếp, ghi sổ.

## 2. Loại trang trong `_Wiki/`

| Loại | Frontmatter `type` | Mục đích | Ví dụ |
|---|---|---|---|
| **Concept** | `concept` | Một khái niệm, tổng hợp từ ≥1 nguồn | `GraphRAG.md` |
| **Entity** | `entity` | Người / dự án / tổ chức / sản phẩm | `entities/Neo4j.md` |
| **Source summary** | `source` | Tóm tắt 1 nguồn raw cụ thể | `sources/RAG_paper_2020.md` |
| **MOC / Overview** | `moc` | Bản đồ nội dung, gom theo chủ đề | `index.md` (catalog) |

### Frontmatter chuẩn cho trang wiki
```yaml
---
type: concept            # concept | entity | source | moc | schema | decision
tags: [domain/...]       # namespace như CLAUDE.md
aliases: [Đồ thị tri thức, ナレッジグラフ, Knowledge Graph]  # ĐỦ 3 NGỮ (VN/JP/EN) — xem §2.4
summary: "Một dòng tóm tắt trang."   # BẮT BUỘC entity/concept — nuôi auto-link T1 + index.md
sources: ["[[Knowledge_graph]]", "[[PageRank]]"]   # raw notes đã tổng hợp
updated: 2026-06-19      # ngày sửa gần nhất
status: draft            # draft | review | evergreen | unverified | superseded
source_count: 3          # số nguồn đã tích hợp (Dataview đếm được)
review_by: 2026-12-01    # (tùy chọn) quá hạn → lint đề xuất archive (temporal hygiene)
superseded_by: ""        # (tùy chọn) đường dẫn trang thay thế nếu status=superseded
---
```

### 2.4. Aliases đa ngữ & `summary` (nền cho auto-wikilink)
- **`aliases` khai đủ 3 biến thể VN / JP / EN** cho trang entity/concept → đây là cách RẺ NHẤT
  đa-ngữ-hoá matching (T0 Aho-Corasick khớp alias, không cần model). Vd trang "Knowledge Graph"
  khai `aliases: [Đồ thị tri thức, ナレッジグラフ, Knowledge Graph, KG]`. Link `[[Đồ thị tri thức]]`
  hay `[[KG]]` đều resolve đúng (đã hỗ trợ alias/acronym trong `resolve_link_target`).
- **`summary` bắt buộc** cho entity/concept: T1 linking dùng nó làm *profile embedding*, `index.md`
  dùng làm dòng catalog. `sb wiki lint` cảnh báo trang thiếu `aliases`/`summary`.

## 3. Quy ước liên kết

- Trỏ tới **trang wiki khác**: `[[GraphRAG]]` — tên trang ngôn ngữ tự nhiên, có dấu cách.
- Trích **nguồn raw**: `[[Knowledge_graph|Wikipedia: Knowledge graph]]` (slug | nhãn đọc được).
- Trang wiki **không trùng tên** với note raw (raw dùng slug `Knowledge_graph`, wiki dùng `Knowledge Graph` hoặc tên synthesis như `GraphRAG`).

## 4. Workflow

### 4.1. INGEST (nạp 1 nguồn → tích hợp vào wiki)
1. Đọc nguồn raw (KHÔNG sửa nó).
2. Thảo luận takeaway với người dùng.
3. Viết/cập nhật **trang concept** liên quan trong `_Wiki/` — tổng hợp, không chép.
4. Cập nhật/ tạo **trang entity** được nhắc tới.
5. Gắn cờ nếu nguồn mới **mâu thuẫn** với claim cũ (ghi `> ⚠️ Mâu thuẫn: ...`).
6. Cập nhật `index.md` (thêm/sửa dòng catalog).
7. Append `log.md`: `## [YYYY-MM-DD] ingest | <tên nguồn>` + 1 dòng tóm tắt + trang đã đụng.

### 4.2. QUERY (hỏi-đáp dựa trên wiki)
1. Đọc `index.md` **trước** để tìm trang liên quan (không cần embedding ở quy mô vừa).
2. Drill vào các trang đó, đọc, tổng hợp câu trả lời **kèm trích nguồn** (`[[...]]`).
3. Nếu câu trả lời có giá trị tham khảo lại → **lưu thành trang wiki mới** (đừng để trôi vào chat).
4. Append `log.md`: `## [date] query | <câu hỏi>`.

### 4.3. LINT (kiểm tra sức khoẻ wiki, định kỳ)
Rà tìm và đề xuất:
- **Mâu thuẫn** giữa các trang.
- **Claim cũ** mà nguồn mới đã thay thế (stale).
- **Trang orphan** — không có inbound link.
- **Khái niệm thiếu trang** — được nhắc nhiều nhưng chưa có trang riêng.
- **Thiếu cross-reference** — 2 trang liên quan chưa link nhau.
- **Khoảng trống dữ liệu** — chỗ nên tìm thêm nguồn / web search.
Append `log.md`: `## [date] lint | <số vấn đề tìm thấy>`.

> Hiện có sẵn để tái dùng cho lint: `insight_agent.py` (orphan/contradiction/gap detect),
> `sb contradictions --detect`, `sb insight`. Lint = gói các thứ này theo lăng kính wiki.

## 5. index.md & log.md

- **index.md** — *content-oriented*. Catalog mọi trang, gom theo category, mỗi dòng: link + tóm tắt 1 dòng + metadata. Cập nhật mỗi ingest. Đọc đầu tiên khi query.
- **log.md** — *chronological*, append-only. Prefix nhất quán `## [YYYY-MM-DD] <op> | <title>` để parse bằng `grep "^## \[" log.md | tail -5`.

## 6. Quan hệ với GraphRAG/Neo4j cũ

Ở quy mô vừa (~vài trăm trang), `index.md` + wiki liên kết là ĐỦ — **không bắt buộc** Neo4j/embedding.
Giữ GraphRAG/`sb ask`/`build_graph` như **tooling tùy chọn khi scale lớn** (search nâng cao), không phải đường chính.
