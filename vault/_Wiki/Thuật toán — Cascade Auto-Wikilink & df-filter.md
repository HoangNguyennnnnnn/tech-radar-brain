---
aliases:
- Cascade Auto-Wikilink
- df-filter
- Aho-Corasick autolink
source_count: 0
status: evergreen
summary: 'Tự nối wikilink giữa trang (0 LLM, precision-first): T0 Aho-Corasick khớp
  alias → T1 margin-rule cosine khi nhập nhằng; df-filter bỏ alias quá chung.'
tags:
- type/concept
- project/algorithms
type: concept
updated: '2026-07-24'
---

# Thuật toán — Cascade Auto-Wikilink & df-filter

Hệ **tự nối wikilink** (ngoặc vuông kép bọc tên trang, kiểu [[Obsidian (software)|Obsidian]]) giữa các trang kiểu Wikipedia — **0 LLM, precision-first** (thà bỏ sót
còn hơn nối sai). File `wikilink.py`. Chạy qua `sb wiki link` (vault cá nhân) và `sb radar autolink` (radar).
Trang này giải thích **bậc thang "rẻ trước, đắt sau"** và **van df-filter** đến bản chất.

## 1. Vì sao "cascade" (bậc thang)

Nối link phải vừa **nhiều** vừa **đúng**. Nếu mọi lần nhắc đều gọi LLM để hỏi "nên nối trang nào?" thì đắt và
chậm. Nên xếp theo bậc **rẻ → đắt**: đa số ca giải quyết ở tầng **miễn phí** (khớp từ điển); chỉ ca **nhập nhằng**
mới trả giá tính [[Cosine similarity|cosine]]; ca vẫn ngờ ngợ thì đẩy cho người duyệt.

## 2. Tầng T0 — Aho-Corasick (miễn phí)

**[[Named entity recognition|Khớp tên]] bằng từ điển, một lượt quét.** Xây một *automaton* từ **từ-điển alias**
(tiêu đề + `aliases` đa ngữ VN/JP/EN của MỌI trang), rồi quét toàn văn **O(độ dài văn bản)** — tìm **mọi** tên
cùng lúc, không dò từng tên một (đó là điểm mạnh của Aho-Corasick 1975).

- **Mask giữ-offset:** vùng CẤM (frontmatter, code fenced/inline, link sẵn có, URL, heading) được thay bằng
  placeholder **cùng độ dài** → không nối bên trong code, và **vị trí các ký tự khác không xê dịch** (chèn link đúng chỗ).
- **Ranh giới `\p{L}` (Unicode):** Latin cạnh CJK/kana VẪN nối ('GPTは' được nối) nhưng 'GPTX' thì KHÔNG
  (X dính vào làm thành từ khác); full-width `ＧＰＴ` ↔ `GPT` gập 1:1; CJK không dấu cách → **longest-match** (chọn tên
  dài nhất khớp); **first-occurrence** (chỉ nối lần nhắc đầu trong trang → không spam).
- **Đúng 1 ứng viên** → auto-link ngay.
- **≥ 2 ứng viên** (một tên trỏ tới nhiều trang) → chuyển T1.

## 3. Tầng T1 — margin-rule (chỉ khi nhập nhằng, có toán)

So **[[Cosine similarity|cosine]] giữa ngữ cảnh quanh chỗ nhắc** và **profile** (tiêu đề + summary) từng ứng viên → áp luật:

```
top1 = cosine cao nhất, top2 = cao nhì
NẾU top1 ≥ 0.82 (TAU_AUTO) VÀ (top1 − top2) ≥ 0.03 (DELTA)  → LINK trang top1
NGƯỢC LẠI NẾU top1 ≥ 0.60 (TAU_FLOOR)                       → GRAY (ghi link-review.md, chờ duyệt)
NGƯỢC LẠI                                                   → BỎ (giữ chữ thường)
```
- **`DELTA=0.03` (margin) vì sao cần:** điểm [[Cosine similarity|cosine]] hay dồn vào dải hẹp; hai ứng viên xấp xỉ nhau thì nối cái nào
  cũng dễ sai → đòi **ứng viên số 1 bỏ xa số 2** mới dám tự nối.
- **Gray, không spam:** ca ngờ ngợ (0.60–0.82) không tự nối cũng không vứt — ghi vào `link-review.md` để người xem.

## 4. Cổng ngữ nghĩa (gate) — bắt buộc cho radar

Tuỳ chọn `--semantic` / dùng cho radar: **mọi link phải đạt [[Cosine similarity|cosine]](ngữ cảnh ↔ trang) ≥ gate (≈0.50)** mới nối,
kể cả ca 1-ứng-viên. Chống alias đa nghĩa ('radar' → trang nào?). Offline/không chấm được → **không nối**.
Ngưỡng 0.50 hiệu chỉnh trên 530 ứng viên thật (median 0.44, p75 0.52).

## 5. df-filter — van chống-tái-diễn ⭐ (có toán)

**Vấn đề gốc:** trong radar, một trang TIN LẺ hay lấy từ khoá CHUNG ('[[AI Agent]]', '[[NVIDIA]]', 'An ninh mạng') làm
`alias`. T0 thấy từ đó ở MỌI trang → nối hết về đúng trang tin lẻ đó → bấm "[[AI Agent]]" ra một tin lạc.

**Fix (khi xây automaton):** bỏ alias nào **(không phải tiêu đề)** xuất hiện ở **> df_cap** thân trang.

```
df_cap = max(6, số_trang // 10)     ← alias xuất hiện ở > df_cap trang bị coi là "quá chung" → loại
```
- **`df` = document frequency** = số trang chứa alias đó (như df của [[Thuật toán — BM25|BM25]], cùng trực giác
  "từ nhan nhản thì vô dụng để phân biệt").
- **Tiêu đề LUÔN được giữ:** một trang tên "[[GraphRAG]]" thì mọi lần nhắc "[[GraphRAG]]" vẫn nối về nó → **vault cá nhân
  (nối bằng chính tên concept) 0 hồi quy**. Chỉ **alias-từ-khoá chung** bị loại.
- **Ví dụ:** vault 100 trang → df_cap = max(6, 10) = 10. Alias "[[AI Agent]]" xuất hiện ở 40 trang (40 > 10) → **loại
  khỏi automaton** → không còn nối bừa. Alias "[[Retrieval-Augmented Generation]]" ở 3 trang (≤10) → **giữ**.

Bổ trợ: `radar.backfill_aliases` có df-cap 2 mức (brand 25% / plain 8%) khi SUY alias từ tiêu đề; `prune_generic_links`
([[Thuật toán — Prune Generic Links]]) dọn dữ liệu ĐÃ lỡ nối sai.

## 6. Quan hệ với Graph Boost

Chất lượng đồ thị `wikilink` do cascade tạo **chính là đầu vào** cho [[Thuật toán — Graph Boost (PPR)|PPR]]: nối
đúng → liên tưởng đúng → truy hồi tốt hơn. Precision-first ở đây bảo vệ chất lượng đồ thị đó.

## 7. Giới hạn

- **T2 (LLM/GLiNER) chưa hiện thực** — ca cực nhập nhằng vẫn chỉ tới mức "gray chờ duyệt".
- Ngưỡng (0.82 / 0.03 / 0.60 / df_cap) là hằng số hiệu chỉnh tay; corpus rất khác có thể cần chỉnh.

## 8. Nguồn (THẬT)

- **Aho–Corasick** — Alfred V. Aho & Margaret J. Corasick, *"Efficient string matching: An aid to bibliographic
  search"* (Communications of the ACM, 1975): khớp nhiều mẫu cùng lúc thời gian tuyến tính.
- **df / idf** trực giác chung với [[Thuật toán — BM25]] (Spärck Jones).

## Liên quan
- [[LLM Wiki Pattern by Andrej Karpathy]]
- [[Semantic Search]]
- [[Thuật toán — Reranker (Cross-Encoder)]]
- [[Thuật toán — Prune Generic Links]] · [[Thuật toán — Graph Boost (PPR)]] · [[Cosine similarity]] · [[Named entity recognition]]
- [[Bản đồ — Thuật toán & Kỹ thuật (toàn bộ)]]