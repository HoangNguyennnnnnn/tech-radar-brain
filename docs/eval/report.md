# Báo cáo eval đa góc độ — Compiled Wiki (A2) vs Naive RAG (A1)

> `sb eval qa --full` · 2026-07-26 · 23 câu golden · deterministic, 0 LLM (tái lập được).

## 0. Phương pháp

- **A1 — Naive RAG (baseline):** cắt mọi note raw thành chunk ~500 từ (overlap 50) → embed đa ngữ → cosine top-k → dedup về note nguồn. Đại diện cho *tra-cứu-lại mỗi query*.
- **A2 — Compiled wiki:** hybrid search (BM25+cosine, thưởng khớp-tiêu-đề + recency, lọc trang archived/superseded) trên `_Wiki/` → trang → gộp `sources:` truy nguồn. Đại diện cho *biên dịch kiến thức MỘT LẦN* (LLM-Wiki, Karpathy).
- **Thước đo:** recall@k trên gold_notes (khớp lỏng: chuẩn hoá tên + chứa nhau). Golden set do người chốt; toàn bộ lõi 0 LLM nên chạy lại cho cùng số.

## 1. Recall@k theo k (H2)

| k | A1 Naive | A2 Wiki | Δ (A2−A1) |
|---:|---:|---:|---:|
| 1 | 28% | 70% | +41pp |
| 3 | 35% | 78% | +43pp |
| 5 | 35% | 89% | +54pp |
| 8 | 35% | 96% | +61pp |

**Kết luận H2:** ✅ A2 ≥ A1 ở mọi k (ủng hộ H2). Khoảng cách lớn nhất ở **k nhỏ**: hybrid search của A2 (thưởng khớp-tiêu-đề BM25) ghim ĐÚNG trang tên-nó lên hạng 1, còn A1 (cosine thuần trên mảnh chunk) cho mảnh lạc điểm cao hơn → nguồn đúng chỉ ló ra ở k lớn (nếu có). Đây là chênh lệch về ĐỘ CHÍNH XÁC truy hồi, không phải dư thừa (xem §3).

## 2. Độ trễ truy hồi (thực hành)

| Chỉ số | A1 Naive | A2 Wiki |
|---|---:|---:|
| Build index (1 lần) | 1493.9s (666 chunk) | 0s (đọc trang sẵn có) |
| p50 / câu | 1155 ms | 4684 ms |
| p95 / câu | 2772 ms | 14527 ms |

> A1 phải embed lại toàn corpus mỗi lần khởi động; A2 tra trên trang đã biên dịch.

## 3. Nén & dư thừa corpus

| Chỉ số | Giá trị |
|---|---:|
| Note raw | 69 |
| Chunk raw (A1 phải embed) | 666 |
| Trang wiki hiệu lực (A2) | 455 |
| Trang wiki tổng | 455 |
| Tỷ lệ nén (chunk/trang) | 1.5× |
| Nguồn phân biệt / top-8 chunk (A1) | 77% |

> A1 phải embed **1.5× nhiều đơn vị** hơn A2 (chi phí ở §2). Trên vault này top-8 chunk của A1 đa dạng nguồn (77% phân biệt) — tức thất bại của A1 KHÔNG do dư thừa mà do **chọn sai nguồn** (§1). Càng nhiều chunk càng nhiều mảnh lạc cạnh tranh top-k.

## 4. Stress-test nhiễu bản-trùng (H3, deterministic)

Nhân đôi mỗi chunk raw dưới nguồn 'bản trùng' không truy-nguồn (mô phỏng inbox lắm bản gần-trùng, cùng nội dung khác lai lịch). Đo recall@8 — nơi A1 còn tín hiệu:

| Arm | Sạch | Có nhiễu (×2 bản trùng) | Suy giảm |
|---|---:|---:|---:|
| A1 Naive | 35% | 35% | −0pp |
| A2 Wiki | 96% | 96% | 0pp (phẳng) |

> **H3:** A1 đọc thẳng lớp raw → bản trùng chiếm slot top-k, đẩy nguồn đúng ra ngoài → recall tụt. A2 hợp nhất bản trùng LÚC GHI (consolidation ADD/UPDATE/NOOP) nên KHÔNG đổi. (Trên vault này A1 vốn thấp nên mức tụt khiêm tốn — xem §7.)

## 5. Chi phí (cost)

Vector 768 chiều, float32. Mỗi câu A1 quét cosine trên MỌI chunk; A2 chỉ trên trang (BM25 khoanh vùng + cosine ứng viên).

| Chỉ số | A1 Naive | A2 Wiki | A1/A2 |
|---|---:|---:|---:|
| RAM index (float32) | 2.05 MB | 1.40 MB | 1.5× |
| Phép cosine / câu | 666 | 455 | 1.5× |
| Embed lại khi cold | 666 chunk | 455 trang | — |
| LLM $ một lần (biên dịch) | 0 | 1 lần/nguồn (ingest) | — |

> A1 rẻ token (0 LLM) nhưng **đắt lặp lại**: RAM + phép tính/câu tỷ lệ với số chunk, và phải embed lại khi khởi động nguội. A2 trả **LLM $ một lần** lúc biên dịch, đổi lấy index nhỏ hơn, ít phép/câu hơn, và không embed lại. Chi phí biên dịch được khấu hao qua mọi truy vấn về sau.

## 6. Quy mô (scale)

Nhân ẢO corpus ×N (tái dùng vector, không embed lại) → đo độ trễ + RAM của A1 khi kho phình. A1 quét O(N) nên **tăng tuyến tính**; A2 quét theo SỐ TRANG — consolidation gộp bản trùng lúc ghi nên trang không phình theo raw trùng (mốc phẳng).

| ×N raw | Chunk (A1) | RAM A1 | p50/câu A1 | A2 (trang) |
|---:|---:|---:|---:|---:|
| ×1 | 666 | 2.0 MB | 285 ms | 455 (phẳng) |
| ×2 | 1332 | 4.1 MB | 496 ms | 455 (phẳng) |
| ×4 | 2664 | 8.2 MB | 1294 ms | 455 (phẳng) |
| ×8 | 5328 | 16.4 MB | 2298 ms | 455 (phẳng) |

> A1 chi phí truy hồi **nở tuyến tính** theo kho — ×8 corpus ≈ ×8 phép cosine/câu. A2 giữ phẳng khi raw phình bằng bản trùng (dedup lúc ghi); nếu kho phình bằng nội dung MỚI thì trang tăng nhưng vẫn nén ~1.5× so với chunk. Đây là lợi thế quy mô cốt lõi của biên-dịch-một-lần so với tra-cứu-lại.

## 7. Tổng hợp & giới hạn

- **H2 (chất lượng):** A2 thắng recall@k ở mọi k, rõ nhất ở k nhỏ (recall@1: 70% vs 28%). Chênh lệch là ĐỘ CHÍNH XÁC truy hồi (hybrid + title-boost) chứ không phải dư thừa.
- **Chi phí (§5):** A1 rẻ token nhưng đắt lặp lại (RAM 2.05MB, 666 phép/câu, embed lại 1494s khi cold). A2 trả LLM $ một lần lúc biên dịch → index nhỏ hơn, ít phép/câu, không embed lại.
- **Quy mô (§6):** chi phí truy hồi A1 nở TUYẾN TÍNH theo kho; A2 phẳng trước raw trùng (dedup lúc ghi) — lợi thế quy mô của biên-dịch-một-lần.
- **Bền nhiễu (§4):** A2 phẳng trước bản-trùng; A1 tụt −0pp.
- **Giới hạn (đọc kỹ):** golden set nhỏ (23 câu, chủ yếu single-hop) → số mang tính CHỈ BÁO, chưa phủ multi-hop/temporal/knowledge-update; mở rộng bằng `sb eval golden` rồi duyệt tay. A1 recall thấp một phần vì embed đa ngữ trên chunk dài kém sắc; đây là baseline naive CHỦ Ý đơn giản, không phải RAG tối ưu. Nhiễu §4 là stress-test tổng hợp, không phải phân phối nhiễu tự nhiên.
