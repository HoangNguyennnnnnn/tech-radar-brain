---
source_count: 0
sources: []
status: evergreen
tags:
- type/guide
- domain/dev
type: guide
updated: '2026-07-21'
---

# Tool — Truy hồi (Search, Query, Ask)

> Một phần của [[Bản đồ — Kiến trúc kỹ thuật]]. File: `wiki.py` → `search`/`query_context`/`answer`.

## 1. Search engine (`search`) — hybrid, 0 hạ tầng
```
BM25 (keyword)  : tf-idf, k1=1.5 b=0.75; tokenizer \w+ (giữ tiếng Việt/Nhật)
        +
cosine (nghĩa)  : _page_vectors() (cache .embcache.json, chỉ embed trang mới)
                  + embed(query) mỗi lần hỏi
        ↓
chuẩn hoá min-max từng vế → trộn 0.5/0.5 → top-k
fallback: model lỗi/offline → BM25-only (không sập)
```
> Vì sao đủ: ở quy mô vừa (vài trăm–nghìn trang), [[Thuật toán — BM25|BM25]]+[[Cosine similarity|cosine]] cho recall tốt mà **0 [[Neo4j]], 0 [[Vector Database|vector DB]]**.

## 2. Query (`query_context`) — index-first
1. Đọc `index.md`, khớp từ khoá với dòng catalog (mỗi dòng "- wikilink — summary") → ưu tiên.
2. Hybrid `search` trên nội dung.
3. Gộp: trang index khớp mà search bỏ sót → thêm lên đầu.
4. `full_body=True` → nạp cả thân trang (1500 ký tự) + nhãn `coverage`/`status` mỗi trang.

## 3. Ask (`answer`) — truy hồi + LLM tổng hợp
- **[[Hồ sơ chủ nhân (persona)|Persona]]**: tiêm `_meta/_Persona.md` → giọng "AI của [Tên]".
- **Coverage gate**: prompt dặn *trang `unsourced`/`⚠️CHƯA KIỂM CHỨNG` CHỈ tham khảo, không làm
  căn cứ chắc chắn* → chống tin trang lửng (xem [[Tool — Lint & Hygiene]]).
- Trả lời **kèm trích nguồn** (tên trang). Thiếu thông tin → nói rõ, KHÔNG bịa.
- Fallback: [[Large Language Model|LLM]] lỗi/không cấu hình → trả thẳng `pages`.

## Cache embedding
- Wiki search dùng `.embcache.json`; auto-link (`linking.py`) dùng `.linkcache.json` — **tách riêng**
  để không giẫm cache nhau. Key cache = hash(model + text) → đổi model thì tự tính lại.

## Dùng
- Agent: `read_brain` / `wiki_query`.
- CLI: `sb wiki query` (tìm) · `sb wiki ask` (LLM trả lời) · `sb wiki search` ([[Thuật toán — BM25|BM25]]+[[Cosine similarity|cosine]]).