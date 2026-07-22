---
aliases:
- Cascade Auto-Wikilink
- df-filter
- Aho-Corasick autolink
source_count: 0
status: draft
tags:
- type/concept
- project/algorithms
type: concept
updated: '2026-07-23'
---

# Thuật toán — Cascade Auto-Wikilink & df-filter

Hệ **tự nối wikilink** (ngoặc đôi kiểu `Tên trang`) giữa các trang kiểu Wikipedia, **0 LLM**, precision-first. File `tools/secondbrain/wikilink.py`. Chạy qua `sb wiki link` (vault cá nhân) và `sb radar autolink` (radar).

## Cascade 2 tầng

**T0 — Aho-Corasick.** Xây một automaton từ **từ-điển alias** (tiêu đề + `aliases` đa ngữ VN/JP/EN của mọi trang) → quét toàn văn O(n) tìm mọi lần nhắc.
- **Mask giữ-offset:** thay vùng CẤM (frontmatter, code fenced/inline, link sẵn có, URL, heading) bằng placeholder CÙNG độ dài → không nối trong code, không phá offset.
- **Boundary `\p{L}`** (Unicode): Latin cạnh CJK/kana VẪN nối ('GPTは'), nhưng 'GPTX' thì không; full-width ＧＰＴ↔GPT gập 1:1; CJK không dấu-cách → **longest-match**; first-occurrence.
- **1 ứng viên** → auto-link ngay.

**T1 — margin-rule.** ≥2 trang cùng nhận 1 alias (nhập nhằng) → so **[[Cosine similarity|cosine]] ngữ-cảnh** (câu quanh chỗ nhắc) với **profile** (tiêu đề+summary) từng trang. Cách biệt đủ lớn → link trang thắng; không → **gray** (ghi vào `link-review.md` chờ người duyệt, KHÔNG spam).

**Cổng ngữ nghĩa (gate).** Tuỳ chọn bắt buộc mọi link phải đạt [[Cosine similarity|cosine]] ngữ-cảnh↔trang ≥ gate → chống alias đa nghĩa (vd 'radar'). `--semantic`.

## df-filter (van chống-tái-diễn) ⭐

**Vấn đề gốc:** trong radar, một trang TIN LẺ hay đặt từ khoá CHUNG ('[[AI Agent]]', '[[NVIDIA]]', 'An ninh mạng') làm `alias`. T0 thấy từ đó ở MỌI trang → nối hết về đúng trang tin lẻ → bấm '[[AI Agent]]' ra 1 tin lạc.

**Fix:** khi xây automaton, **bỏ alias nào (KHÔNG phải tiêu đề) xuất hiện ở > df_cap thân trang** (df = document frequency). `df_cap = max(6, n_trang // 10)`.
- **Tiêu đề LUÔN được giữ** (một trang tên "[[GraphRAG]]" thì mọi lần nhắc "[[GraphRAG]]" vẫn nối về nó) → vault cá nhân (nối bằng chính tên concept) **0 hồi quy**.
- Chỉ **alias-từ-khoá chung** bị loại → hết nối sai về trang tin lẻ.

Bổ trợ: `radar.backfill_aliases` cũng có df-cap 2 mức (brand 25% / plain 8%) khi SUY alias từ tiêu đề. Còn `prune_generic_links` ([[Thuật toán — Prune Generic Links]]) dọn dữ liệu ĐÃ lỡ nối sai.

## Cách dùng
```bash
sb wiki link [<trang>] --apply       # cascade T0/T1, DRY-RUN diff mặc định
sb wiki alias-index                  # xem số alias + collision (nhập nhằng)
sb radar autolink --apply            # nối từ-khoá giữa trang radar
```

## Liên quan
- [[Bản đồ — Thuật toán & Kỹ thuật (toàn bộ)]] · [[Thuật toán — Prune Generic Links]] · [[Thuật toán — Radar Concept Auto-Builder]]
- [[Named entity recognition]] · [[Cosine similarity]]