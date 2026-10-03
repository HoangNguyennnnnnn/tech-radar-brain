---
type: moc
aliases:
- Vòng đời tri thức
- Knowledge lifecycle
- Curation lifecycle
source_count: 0
status: draft
tags:
- type/moc
- project/algorithms
updated: '2026-10-03'
---

# Bản đồ — Vòng đời tri thức (trùng, nhiễu, cũ, cập nhật, tách)

> Bộ não KHÔNG chỉ nhét thông tin vào. Nó **curate**: gặp tin gần trùng thì gộp, gặp nhiễu thì lọc,
> gặp tin cũ thì làm mờ, có tin mới thì cập-nhật-chứ-không-đẻ-trang-mới, và khi 1 chủ đề phình to thì
> tách lớp. Trang này trả lời đúng 5 câu đó — kèm hàm code + đối chiếu SOTA. Đọc kèm
> [[Bản đồ — Thuật toán & Kỹ thuật (toàn bộ)]].

Khung tham chiếu SOTA: **[[Mem0]]** (ADD / UPDATE / DELETE / NOOP — với mỗi fact mới, LLM soi top-k memory
giống nhất rồi chọn thao tác) và **[[A-MEM (Agentic Memory)|A-MEM]]** ([[Zettelkasten]] tự tiến hoá: tạo note atomic → tự nối → tiến
hoá note hàng xóm khi có tin mới). Bộ não làm đúng tinh thần này nhưng **cho radar thì 0-LLM ở phần
quyết định** ([[Cosine similarity|cosine]]) để rẻ + tất định.

## 1. Hai thông tin gần giống nhau? → GỘP, không nhân bản

Ba tầng chống trùng:

| Tình huống | Cơ chế | Hàm | Ngưỡng |
|---|---|---|---|
| Chủ đề **tái xuất** (cùng chuyện, tin mới) | Khớp về note CŨ ([[Cosine similarity|cosine]]) → **cập nhật** thay vì tạo trang mới | `_match_existing_topic()` | [[Cosine similarity|cosine]] ≥ **0.86** |
| 2 trang **đã lỡ tạo** trùng nghĩa | Phát hiện cặp trùng (dry-run) → đề xuất gộp | `topic_dupes()` | [[Cosine similarity|cosine]] ≥ **0.85** |
| Gộp thật | Union Điểm chính + nguồn + chi tiết (cả 2 lớp) + **redirect wikilink** khắp vault + xoá bản trùng | `merge_topics()` | — |

→ Đây chính là **UPDATE/NOOP** của [[Mem0]], làm bằng [[Cosine similarity|cosine]] (0 LLM) nên rẻ. "Gần giống" ở mức chủ đề →
1 trang; chỉ khi [[Cosine similarity|cosine]] dưới ngưỡng mới coi là chủ đề mới. Trang cá nhân dùng nhánh LLM:
`resolve_action()` (ADD/UPDATE/NOOP) + `evolve_neighbors()` (tự nối 2 chiều) — xem
[[Bản đồ — Thuật toán & Kỹ thuật (toàn bộ)]] §6.

## 2. Nhiều thông tin nhiễu? → LỌC ở 3 chốt

- **Chốt vào (crawl):** `_is_relevant()` chỉ giữ tin AI/IT, bỏ vật lý/khí hậu/chính trị/thể thao. Tin
  không liên quan không bao giờ vào kho.
- **Chốt link:** [[Thuật toán — Cascade Auto-Wikilink & df-filter|df-filter]] + [[Thuật toán — Prune Generic Links|prune generic links]] —
  từ chung ('[[AI Agent]]', '[[NVIDIA]]') xuất hiện ở > df_cap trang bị loại khỏi automaton → không nối bừa
  về 1 tin lẻ (bấm khái niệm không ra 1 tin lạc).
- **Chốt ra (truy hồi):** [[Thuật toán — Hybrid Search|hybrid search]] có **van precision** (trang 0 khớp chữ bị loại thẳng) +
  `deprioritize_noise` đẩy trang meta (cáo phó/sự kiện/tuyển dụng) xuống cuối.

→ Kiểm chứng định lượng: eval **H3 noise stress** — nhồi bản-trùng nhiễu, RAG ngây thơ (A1) tụt −20pp
recall, còn compiled-wiki (A2) **phẳng**. Nhiễu không kéo tụt câu trả lời.

## 3. Thông tin cũ? → LÀM MỜ rồi QUÊN (không xoá)

Bộ não **không** để tin cũ giả vờ còn đúng (đúng cảnh báo staleness của SOTA), nhưng cũng không xoá
mất lịch sử:

| Tầng | Hành vi | Hàm |
|---|---|---|
| **Decay** | Điểm nóng = `source_count · 0.5^(tuổi/half_life)` → chủ đề lâu không có tin mới mờ dần | `_build_trending_topics()` |
| **Rơi bảng** | Quá `decay_days` (21) không tin mới → rơi khỏi 'Bảng tin nổi cộm' (bị "quên" khỏi màn chính) | `_build_trending_topics()` |
| **Archive** | Quá `archive_days` (60) → `status: archived` → **loại khỏi retrieval/khớp-chủ-đề** (vẫn giữ file) | `_archive_cold_topics()` |
| **Supersede** | Claim cũ SAI (không phải cũ) → thay ở thân, đẩy claim cũ vào `## Đã thay thế (lịch sử)` | `supersede_claim()` |

→ Đây là **temporal half-life decay** (SOTA gọi là "recency prior + explicit forgetting"): mới thì
nóng, cũ thì mờ, quá cũ thì rời tầm nhìn — nhưng file còn nguyên để truy vết. Phân biệt **cũ** (decay)
với **sai** (supersede): cũ vẫn đúng lịch sử → làm mờ; sai → thay + ghi chú.

## 4. Cập nhật thông tin thế nào — hay tạo mới?

Quy tắc 1 dòng: **khớp được chủ đề cũ → cập nhật CHÍNH nó; không khớp → mới**.

1. Cluster tin mới → `_match_existing_topic()` ([[Cosine similarity|cosine]] ≥ 0.86).
2. **Khớp** → cập nhật:
   - **Note tóm tắt** (Điểm chính): LLM chắt lọc lại gọn — luôn atomic, đọc nhanh.
   - **Note chi tiết** (kho tích luỹ): `_integrate_detail()` — LLM **tích hợp** mới vào cũ với **guard
     zero-loss** (bản gộp ngắn bất thường ⇒ nghi rơi fact ⇒ fallback UNION giữ nguyên cũ + nối mới).
     Không bao giờ ghi đè mất fact.
3. **Không khớp** → tạo chủ đề mới (2 lớp).

→ Giống **Update Phase của [[Mem0]]** + **[[Tool — Memory Evolution (tổng quan)|memory evolution]] của [[A-MEM (Agentic Memory)|A-MEM]]**, nhưng phần "có mất fact không" được
chốt bằng guard độ-dài ([[WiCER (Wiki-memory Compile, Evaluate, Refine)|WiCER]]-lite) thay vì tin LLM tuyệt đối. Nhánh cá nhân: `wiki_update` (bổ sung
section có ngày, không đè) vs `wiki_save` (ADD) — bộ điều phối `resolve_action()` chọn giúp.

## 5. Một lĩnh vực quá nhiều tin — có bị nhồi 1 file không? Khi nào tách?

Không nhồi hết vào 1 md. Có **ba mức tách**, từ thô đến tinh:

1. **Tách theo CHỦ ĐỀ (tự động).** "Quá nhiều tin về AI" không thành 1 file khổng lồ: mỗi cluster
   không-khớp-≥0.86 thành **trang riêng** ('Radar — [[AI Agent]]', 'Radar — Chip AI', 'Radar — An toàn
   AI'…). Định danh chủ đề ổn định (`_match_existing_topic`) vừa chống trùng vừa **chia nhỏ** tự nhiên.
2. **Tách theo LỚP (2 tầng).** Mỗi chủ đề = **tóm tắt** (atomic, chắt lọc — thứ bạn đọc) ↔ **chi tiết**
   (kho tích luỹ đầy đủ). Bạn không phải cuộn qua trăm dòng: đọc tóm tắt, cần sâu mới mở chi tiết.
3. **Tách theo THỜI GIAN (mới — chống phình).** Chủ đề nóng nhiều tháng → note chi tiết vẫn có thể phình.
   Khi vượt **16 000 ký tự**, `_roll_detail_archive()` **dồn phần CŨ (đầu) sang trang '… — lưu trữ (chi
   tiết)'** (`status: archived`, rời retrieval) và giữ phần MỚI ở bản chính + 1 link cấu trúc. **Zero-
   loss**: không xoá gì, chỉ di chuyển; không có ranh giới đoạn an toàn thì giữ nguyên (không cắt giữa
   câu). Nhiều lần dồn thì **nối tiếp** vào cùng kho.

→ Đúng nguyên tắc SOTA về **granularity / atomic notes**: "bắt đầu bằng note dài, tách khi cần"; summary
giữ atomic để đọc, detail là collector, phần quá cũ trôi sang archive. Không có file phình vô hạn.

## Bảng tổng: 1 câu / 1 mối lo

| Câu hỏi | Câu trả lời ngắn | Hàm chính |
|---|---|---|
| 2 tin gần giống? | Khớp [[Cosine similarity|cosine]] → **gộp/cập nhật**, không nhân bản | `_match_existing_topic`, `merge_topics` |
| Nhiều nhiễu? | **Lọc 3 chốt** (vào/link/ra) → nhiễu không kéo tụt | `_is_relevant`, [[Thuật toán — Cascade Auto-Wikilink & df-filter|df-filter]], `deprioritize_noise` |
| Tin cũ? | **Decay → rơi bảng → archive**; sai thì supersede | `_build_trending_topics`, `_archive_cold_topics` |
| Cập nhật hay mới? | Khớp → cập nhật (zero-loss); không → mới | `_integrate_detail`, `resolve_action` |
| 1 lĩnh vực quá nhiều? | Tách **chủ đề → lớp → thời gian** (archive 16k) | `_match_existing_topic`, `_roll_detail_archive` |

## Liên quan
- [[Bản đồ — Thuật toán & Kỹ thuật (toàn bộ)]] · [[Thuật toán — Radar Concept Auto-Builder]]
- [[Thuật toán — Prune Generic Links]] · [[Thuật toán — Cascade Auto-Wikilink & df-filter]]
- [[Thuật toán — Hybrid Search]]