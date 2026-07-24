---
aliases:
- Graph Boost
- PPR
- Personalized PageRank
- HippoRAG
source_count: 1
sources:
- '[[2026-07-23_240514831_HippoRAG|2026-07-23 240514831 HippoRAG]]'
status: evergreen
summary: 'Prior liên tưởng: chạy Personalized PageRank (đi bộ ngẫu nhiên có restart)
  trên đồ thị wikilink sẵn có, kéo lên trang mà kết quả top trỏ tới.'
tags:
- type/concept
- project/algorithms
type: concept
updated: '2026-07-23'
---

# Thuật toán — Graph Boost (PPR)

**Graph Boost** là prior **liên tưởng** trong [[Thuật toán — Hybrid Search]]: dùng **[[Personalized PageRank (PPR)]]**
trên đồ thị `wikilink` **sẵn có** để kéo lên những trang mà kết quả top **trỏ tới**. Ý tưởng theo **HippoRAG**
(mô phỏng trí nhớ liên tưởng của hippocampus). File: `wiki.py` → `_ppr()`, `search(graph_boost=True, graph_weight=0.15)`.

## 1. Trực giác: "bạn của bạn" / truyền miệng

Tìm quán ăn: nếu **nhiều người bạn tin tưởng** đều nhắc tới một quán, quán đó đáng chú ý — **dù bạn chưa nghe tên**.
Ở đây: "người bạn tin tưởng" = các trang mà tìm kiếm thấy hợp nhất (seed); "nhắc tới" = có `wikilink` trỏ sang.
Một trang được nhiều trang-đúng trỏ tới sẽ **nổi lên**, ngay cả khi bản thân nó không khớp mặt chữ với câu hỏi.

## 2. Nền: PageRank và "đi bộ ngẫu nhiên có restart"

**[[PageRank]]** (Google) tưởng tượng một người lướt web đi ngẫu nhiên theo các liên kết; trang nào **hay được ghé**
qua thì "quan trọng". **Personalized** [[PageRank]] thêm một điều: thay vì thỉnh thoảng nhảy về *trang bất kỳ*, người
đó luôn **nhảy về tập seed** (các trang liên quan câu hỏi) → xếp hạng bị "kéo" về vùng quanh câu hỏi thay vì
quan trọng toàn cục. Đây gọi là **random walk with restart**.

## 3. Công thức (đúng `_ppr`, α=0.15, 20 vòng)

```
pref = seed đã chuẩn hoá sao cho tổng = 1        (vd top-8 trang, trọng số theo điểm hybrid)
rank₀ = pref
lặp 20 vòng:
   rankₖ₊₁(u) = α·pref(u) + (1−α)·Σ over t→u:  rankₖ(t) / outdeg(t)
```
- `t → u`: có một liên kết wikilink từ trang t sang u; `outdeg(t)` = số liên kết đi RA của t.
- **Mỗi vòng:** mỗi trang chia đều "điểm uy tín" hiện có cho các trang nó trỏ tới; đồng thời **α=15%** điểm luôn
  được "rót lại" vào seed.
- **α = 0.15 (restart probability):** 15% xác suất mỗi bước "nhảy về seed". Giá trị 0.15 là chuẩn [[PageRank]] cổ điển —
  đủ để kết quả **bám sát câu hỏi** (không trôi ra trang uy tín-toàn-cục), nhưng vẫn cho điểm lan được vài bước.
- **20 vòng lặp:** power iteration hội tụ nhanh trên đồ thị nhỏ (vài trăm trang) → 20 vòng là quá đủ để ổn định.
- Sau cùng: chuẩn hoá PPR về [0,1] rồi cộng `0.15 · ppr` vào điểm hybrid.

## 4. Ví dụ nhỏ

Seed = {A}. Cạnh: A→B, A→C, B→D, C→D.
- Vòng 1: A rót điểm cho B và C. D chưa có gì.
- Vòng 2: B và C (giờ đã có điểm) **cùng rót cho D** → D cộng dồn từ hai phía → **nổi lên**.
→ D được đề xuất dù không khớp chữ trực tiếp với câu hỏi, chỉ vì **hai trang liên quan đều trỏ tới nó**.

## 5. Van an toàn (giữ precision)

Chỉ cộng PPR cho trang **đã có ≥1 khớp chữ** (`bm25 > 0` hoặc `cosine > 0`). Trang hoàn toàn lạc đề **không** được
PPR "thổi" lên — dù cấu trúc link có trỏ tới nó. Đây là cùng tinh thần van 0-khớp-chữ của [[Thuật toán — Hybrid Search]].

## 6. Vì sao tái dùng đồ thị `wikilink` SẴN CÓ (không xây KG riêng)

[[GraphRAG]]/[[Neo4j]] xây một **[[Knowledge Graph]] riêng** (trích entity/quan hệ bằng LLM) → nặng, tốn, cần hạ tầng DB.
Ở đây đồ thị **đã tồn tại**: chính là các `wikilink` giữa trang wiki (do ingest + [[Thuật toán — Cascade Auto-Wikilink & df-filter|auto-link]] tạo).
→ PPR chạy **0 LLM, 0 [[Vector Database|vector DB]], tức thời** ở quy mô cá nhân. Chất lượng đồ thị link càng tốt → graph boost càng
chính xác → auto-link và graph boost **cộng hưởng**.

## 7. Vì sao hữu ích (loại câu nào)

Câu hỏi dạng **bản đồ / đa-hop**: trang đích không khớp trực tiếp query, nhưng một trang "Bản đồ —" hoặc concept
trung tâm **link thẳng tới nó**. PPR để **cấu trúc liên kết tự nói lên độ liên quan**. Đo golden: recall **không
thụt lùi** khi bật (80.0% = 80.0%) → thêm tín hiệu mà không hại; lợi ích rõ hơn ở câu bản-đồ/đa-hop.

## 8. Giới hạn

- Chỉ mạnh khi **đồ thị link đủ dày và đúng**; vault ít link thì PPR gần như vô tác dụng (nhưng cũng không hại nhờ van §5).
- Trọng số 0.15 cố định → không tự thích nghi theo mật độ đồ thị.
- Là *prior liên tưởng*, không thay được relevance: một trang chỉ "được trỏ tới nhiều" mà 0 khớp chữ vẫn bị loại.

## 9. Nguồn (THẬT)

- **[[PageRank]]** — Page, Brin, Motwani, Winograd (1998), *"The PageRank Citation Ranking"*.
- **Personalized PageRank / Random Walk with Restart** — Haveliwala (Topic-Sensitive PageRank, 2002); Tong et al. (RWR, 2006).
- **HippoRAG** — Gutiérrez et al., arXiv **2405.14831** (2024): dùng PPR trên KG mô phỏng *hippocampal indexing* cho RAG.
  **HippoRAG 2** — arXiv **2502.14802** (2025). Dự án mượn *ý tưởng PPR-trên-đồ-thị* nhưng chạy trên đồ thị `wikilink`
  markdown có sẵn thay vì KG trích bằng LLM.

## Liên quan
- [[Thuật toán — Prune Generic Links]]
- [[Thuật toán — Hybrid Search]] · [[Thuật toán — Cascade Auto-Wikilink & df-filter]] · [[Knowledge Graph]] · [[GraphRAG]]
- [[Bản đồ — Thuật toán & Kỹ thuật (toàn bộ)]]

## Cập nhật [2026-07-23]

HippoRAG là một framework [[Retrieval Augmented Generation|RAG]] mới, được lấy cảm hứng từ lý thuyết lập chỉ mục bộ nhớ vùng hải mã (hippocampal indexing theory) của bộ nhớ dài hạn ở người. Mục tiêu của nó là cho phép các [[Large Language Model|LLM]] tích hợp kiến thức sâu hơn và hiệu quả hơn từ các trải nghiệm mới, giải quyết vấn đề [[Knowledge Integration (AI)]] và [[Multi-hop Question Answering (QA)]] mà các phương pháp RAG hiện tại còn gặp khó khăn.

**Nguồn cảm hứng:**
HippoRAG mô phỏng cách bộ não động vật có vú lưu trữ lượng lớn kiến thức và liên tục tích hợp thông tin mới mà không gặp phải [[Catastrophic Forgetting]]. Cụ thể, nó dựa trên [[Hippocampal Memory Indexing Theory]], tái tạo vai trò của Neocortex, Hippocampus và Parahippocampal Regions (PHR) trong bộ nhớ con người.

**Kiến trúc và Hoạt động:**
HippoRAG phối hợp một cách hiệp đồng giữa [[Large Language Model|LLM]], [[Knowledge Graph|Knowledge Graph (KG)]] và thuật toán [[Personalized PageRank (PPR)]].
1.  **Offline Indexing (Giai đoạn lập chỉ mục ngoại tuyến)**: Tương tự như quá trình mã hóa bộ nhớ ở người.
    *   Một [[Large Language Model|LLM]] (đóng vai trò [[Neocortex (HippoRAG)]]) sử dụng [[Open Information Extraction (OpenIE)]] để trích xuất các bộ ba (triples) [[Knowledge Graph|KG]] không có schema từ các đoạn văn bản trong corpus. Quá trình này tạo ra các cụm danh từ rời rạc, hỗ trợ [[Pattern Separation (Memory)]].
    *   [[Knowledge Graph|KG]] này trở thành chỉ mục vùng hải mã nhân tạo (artificial hippocampal index), đóng vai trò [[Hippocampus (HippoRAG)]].
    *   [[Retrieval Encoders]] (đóng vai trò [[Parahippocampal Regions (HippoRAG)]]) tạo thêm các cạnh giữa các cụm danh từ tương tự trong [[Knowledge Graph|KG]] để hỗ trợ [[Pattern Completion (Memory)]] và phát hiện từ đồng nghĩa.
2.  **Online Retrieval (Giai đoạn truy xuất trực tuyến)**: Mô phỏng quá trình truy xuất bộ nhớ ở người.
    *   [[Large Language Model|LLM]] (Neocortex) trích xuất các thực thể được đặt tên (named entities) nổi bật từ truy vấn.
    *   Các thực thể này được liên kết với các nút trong [[Knowledge Graph|KG]] (Hippocampus) dựa trên độ tương đồng được xác định bởi [[Retrieval Encoders]] (PHR), tạo thành các "query nodes" (tín hiệu một phần).
    *   Thuật toán [[Personalized PageRank (PPR)]] được chạy trên [[Knowledge Graph|KG]], sử dụng các query nodes làm "hạt giống" (seeds), để khám phá các đường dẫn trong [[Knowledge Graph|KG]] và xác định các biểu đồ con (subgraphs) liên quan. Quá trình này thực hiện suy luận [[Thuật toán — Multi-hop & Bandit|đa bước]] (multi-hop reasoning) trong một bước truy xuất duy nhất, mô phỏng [[Pattern Completion (Memory)]].

**Ưu điểm và Hiệu suất:**
*   **Hiệu quả vượt trội:** HippoRAG thực hiện truy xuất [[Thuật toán — Multi-hop & Bandit|đa bước]] (multi-hop retrieval) trong một bước duy nhất, nhanh hơn 6-13 lần và rẻ hơn 10-20 lần so với các phương pháp truy xuất lặp lại như [[IRCoT (Iterative Retrieval with Chain-of-Thought)]].
*   **Cải thiện hiệu suất:** Vượt trội hơn các phương pháp RAG hiện có tới 20% trên các benchmark [[Multi-hop Question Answering (QA)]] như [[MuSiQue (Benchmark)]] và [[2WikiMultiHopQA (Benchmark)]].
*   **Khả năng tích hợp:** Có thể kết hợp với [[IRCoT (Iterative Retrieval with Chain-of-Thought)]] để mang lại những cải tiến đáng kể hơn nữa, thậm chí trên các dataset ít thách thức hơn như [[HotpotQA (Benchmark)]].
*   **Giải quyết các kịch bản mới:** Có khả năng xử lý các loại kịch bản "path-finding multi-hop QA" mà các phương pháp hiện có không thể đạt được.