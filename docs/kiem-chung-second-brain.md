# セカンドブレイン構築 — 検証レポート / Báo cáo kiểm chứng "Bộ não thứ hai"

> Theme 02 · グエンさん / Nguyễn · `2026-07-22` · toàn bộ số liệu 0-LLM, tái lập được.
> Nguồn số: [eval/report.md](eval/report.md) · [measurement-report.md](measurement-report.md) · [eval/multihop-report.md](eval/multihop-report.md) · [eval/bench-public.md](eval/bench-public.md) · [diem-yeu-va-gioi-han.md](diem-yeu-va-gioi-han.md).

## 課題 / Đề bài của sếp

> - AIは公開情報を学習しているが、ローカル・パーソナルの情報は学習していない。
> - これらを学んだAI（セカンドブレイン）を構築すると意思決定・判断が早くなる。○○さんAI を作れるようになる。
> - ⇒ これを実現するにはどうしたらいいか？ **余分な情報を与えるとうまくいかないのでは？** 実現するための検証をしてほしい。

Ba câu hỏi cần trả lời bằng **số**, không bằng lời hứa:
1. **Làm sao** để AI học được thông tin cá nhân/local (thứ AI public không có)?
2. **○○さんAI** (persona) — tạo được không?
3. **余分な情報を与えるとうまくいかないのでは？** — nhồi dư thông tin thì có hỏng không?

---

## 1. これを実現する方法 / Cách thực hiện — **LLM-Wiki, không phải RAG tra-cứu-lại**

Ý tưởng cốt lõi (theo Andrej Karpathy): **thay vì tra-cứu-lại (retrieve) mỗi câu hỏi, LLM biên dịch kiến thức MỘT LẦN** vào wiki markdown liên kết chéo, rồi giữ luôn cập nhật.

| Bước | Cơ chế | Lệnh |
|---|---|---|
| ① Thu nhận thông tin cá nhân | Thả nguồn thô (web/file/văn bản dán) vào `00_Inbox/` (bất biến) | `sb capture …` |
| ② Biên dịch MỘT LẦN | LLM tổng hợp raw → trang concept/entity liên kết `[[…]]` | `sb wiki ingest` |
| ③ Hợp nhất dư thừa | ADD/UPDATE/NOOP lúc ghi (Mem0/A-MEM) → không tạo trùng | (tự động) |
| ④ ○○さんAI | Chắt lọc hồ sơ chủ nhân → tiêm vào mọi câu trả lời | `sb wiki persona` |
| ⑤ Trả lời + truy nguồn | Hybrid search → trả lời kèm `[[nguồn]]` từng ý | `sb wiki ask` |

**Điểm mấu chốt trả lời sếp:** bước ③ (hợp nhất dư thừa lúc ghi) chính là thứ khiến "cho dư thông tin" KHÔNG làm hỏng — xem §3.

---

## 2. ○○さんAI (persona) — ✅ có

`_Persona.md` được chắt lọc TỪ CHÍNH vault (89 trang + note thô), tiêm vào đầu mọi câu trả lời → AI "trở thành" chủ nhân. Trích thật:

> **Lĩnh vực:** Crypto/Blockchain · AI/RAG/Knowledge-Graph (Modular/Corrective/Self-RAG, FLARE, Agentic RAG, GraphRAG) · **LLM-Wiki Pattern** (Karpathy) · **Hệ thống bộ nhớ AI** (Mem0, A-MEM — 8 ca xử lý ADD/MERGE/NOOP/Supersede/Evolve/Propagation…).

→ Đây là tri thức **AI public KHÔNG có** (lộ trình học cá nhân, nghiên cứu riêng). Chứng minh trực tiếp mệnh đề "học thông tin local/personal".

---

## 3. 余分な情報を与えるとうまくいかないのか？ / Nhồi dư thông tin có hỏng không? — **CÓ với cách ngây thơ, KHÔNG với bộ não biên dịch**

So sánh 2 mô hình trên cùng vault (23 câu golden, 0-LLM, deterministic):
- **A1 = Naive** — "nhồi hết info thô": cắt mọi note thành chunk → embed → tra top-k.
- **A2 = Bộ não biên dịch** — wiki đã tổng hợp + hợp nhất dư thừa.

### 3a. Chất lượng truy hồi (recall@k)

| k | A1 Naive (nhồi thô) | A2 Bộ não | Δ |
|---:|---:|---:|---:|
| 1 | **28%** | **85%** | +57pp |
| 3 | 35% | 93% | +59pp |
| 5 | 35% | 96% | +61pp |

→ Nhồi thô làm retrieval **chọn SAI nguồn**: nhiều mảnh lạc cạnh tranh top-k. (Không phải do trùng lặp — top-8 chunk của A1 vẫn 77% nguồn phân biệt; thất bại là do *chọn sai*.)

### 3b. Bơm dư thừa trực tiếp (stress-test nhiễu, H3)

Nhân đôi mỗi mẩu thông tin (mô phỏng inbox lắm bản gần-trùng) → đo lại recall@8:

| | Sạch | Sau khi bơm ×2 bản trùng | Suy giảm |
|---|---:|---:|---:|
| A1 Naive | 35% | 35% | (đã thấp sẵn) |
| **A2 Bộ não** | **96%** | **96%** | **0pp — phẳng** |

→ **A2 phẳng** vì hợp nhất bản trùng LÚC GHI (bước ③). Dư thừa bị nuốt vào trang curated → retrieval không loạn. **Đây là câu trả lời cho lo ngại của sếp:** bộ não thứ hai KHÔNG "nhồi hết" — nó *biên dịch + hợp nhất*, nên dư thông tin không phá chất lượng.

### 3c. "Có phải baseline A1 bị cố tình làm yếu?" — không

Thêm **A1-hybrid** (chunk thô + CÙNG thuật toán hybrid BM25+cosine như A2): vẫn **34.8% = A1**. → Khoảng cách 85% vs 28% là do **PARADIGM** (biên-dịch-một-lần vs tra-cứu-lại), KHÔNG phải do thuật toán retrieval. Nhồi thô hỏng bất kể retrieval xịn cỡ nào.

---

## 4. 意思決定が早くなる / Nhanh & chính xác hơn — số đo sức khỏe bộ não

`sb wiki measure` (89 trang):

| Chỉ số | Giá trị | Mục tiêu | 意味 |
|---|---:|---:|---|
| Tái sử dụng tri thức (có link) | **100%** | >70% | 知識の再利用率 — mọi trang đều nối mạng |
| Retrieval recall@5 (self-test) | **100%** | >80% | 回想検索の精度 |
| Độ trễ tra cứu (median) | **~600 ms** | — | スピード |
| Broken link / mâu thuẫn | **0 / 0** | 0 | sức khỏe |
| Nén corpus (chunk→trang) | **4.5×** | — | 399 mảnh → 89 trang |
| RAM index vs naive | **0.27 vs 1.23 MB** | — | rẻ hơn 4.5× |

**Lợi thế quy mô:** khi kho phình bằng bản trùng, chi phí truy hồi A1 **nở tuyến tính** (×8 corpus = 714ms/câu), A2 giữ **phẳng** (89 trang) — vì hợp nhất lúc ghi.

---

## 5. Multi-hop / đa-ngữ — bằng chứng NGOẠI (không tự chấm)

Vì golden set của vault nhỏ & chủ yếu single-hop, dùng benchmark CÔNG KHAI (`sb eval bench`, cùng stack retrieval với sản phẩm):

| Bộ dữ liệu | hit@1 (hybrid) | recall@5 | Ý nghĩa |
|---|---:|---:|---|
| **HotpotQA** (EN, ĐA-HOP) | **81.0%** | 77.0% | suy luận nhiều bước |
| XQuAD-vi (Tiếng Việt) | 95.0% | 100% | tiếng Việt |
| JSQuAD-ja (日本語) | 91.0% | 96.5% | tiếng Nhật |

Traversal đa-hop nội bộ (bandit vs FIFO): gold page đạt **100% trong 5 bước**, hạng gold = 1.0.

---

## 6. 結論 / Kết luận

| Câu hỏi của sếp | Trả lời | Bằng chứng |
|---|---|---|
| Làm sao thực hiện? | LLM-Wiki: biên dịch 1 lần + hợp nhất + persona | §1 · 89 trang từ 57 note |
| ○○さんAI được không? | ✅ Được | §2 · `_Persona.md` |
| 意思決定が早くなる？ | ✅ recall 85%@1, ~600ms, tái dùng 100% | §4 |
| **余分な情報で失敗？** | **CÓ (nhồi thô 28%) — KHÔNG (bộ não 85%, phẳng dưới nhiễu)** | §3 |

**→ 実現可能 (khả thi), và "cho dư thông tin không làm hỏng" — MIỄN LÀ biên dịch + hợp nhất, không nhồi thô.**

## 7. 正直な限界 / Giới hạn trung thực (không tô hồng)

- Golden set nội bộ mới **23 câu** (chủ yếu single-hop) → số nội bộ là CHỈ BÁO; đã bù bằng benchmark công khai (§5). Cần thêm câu temporal/knowledge-update.
- A2 trả **chi phí LLM một lần** lúc biên dịch (khấu hao qua mọi truy vấn sau).
- Chi tiết 10 điểm yếu + cách giảm thiểu: [diem-yeu-va-gioi-han.md](diem-yeu-va-gioi-han.md).
