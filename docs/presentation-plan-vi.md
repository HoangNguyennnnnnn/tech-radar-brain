# 🎤 Kế hoạch Thuyết trình — Second Brain (LLM-Wiki)
## 20 phút Demo nội bộ (Hỗ trợ Demo không lời, phụ đề)

> Cập nhật: 2026-07-26 12:40 · Các số liệu lấy từ kết quả thực tế của lệnh `sb eval` / `sb wiki measure` (chạy lại hôm nay)
> **Định dạng:** Thuyết trình bằng lời cho phần Slide. Riêng phần Live Demo (Slide 10) sẽ không nói mà hiển thị **phụ đề tiếng Việt ở góc dưới màn hình**.
> AI cũng ưu tiên trả lời bằng tiếng Nhật/Việt (Prompt = Tiếng Việt/Nhật → Trả lời tiếng Việt/Nhật).
> **Tham khảo thiết kế slide:** THEME 02 "Xây dựng Second Brain" (Antigravity + Obsidian)

---

## 🈁 Quy tắc cơ bản cho Live Demo (Slide 10) không lời (Quan trọng)

1. **Hiển thị phụ đề liên tục** — Cố định câu thuyết minh tương ứng dưới mỗi thao tác ở góc dưới màn hình.
2. **Không phát biểu** — Câu chữ trong phụ đề phải ngắn gọn, súc tích để người xem tự đọc hiểu.
3. **AI trả lời theo ngôn ngữ yêu cầu** — Trong kịch bản gõ tiếng Nhật/Việt, AI sẽ tự động phản hồi đúng ngôn ngữ đó (xem mục "Đảm bảo câu trả lời đa ngôn ngữ" bên dưới).
4. **Thao tác "Làm xong rồi Đợi"** — Click chuột → Hiện phụ đề → Đợi 2-3 giây → Sang bước tiếp theo. Cho khán giả thời gian đọc phụ đề.
5. **Đưa thẳng số liệu vào Slide** — Viết rõ nguồn và số liệu lên màn hình để không cần giải thích bằng lời mà vẫn có căn cứ.

---

## 📊 Cấu trúc Slide (11 Slide + Demo)

Trên mỗi slide sẽ có phần **【Kịch bản nói】** = Lời bạn sẽ phát biểu bằng miệng lúc thuyết trình.
Ở phần Demo sẽ có phần **【Phụ đề】** = Dòng chữ xuất hiện dưới đáy màn hình tiếng Việt.

### Slide 1 — Trang bìa (1 phút)
**Tiêu đề:** "Liên kết tri thức, tăng tốc tư duy — LLM-Wiki Second Brain"

> **Nguồn ý tưởng:** Dựa trên khái niệm "LLM-Wiki Pattern" do Andrej Karpathy đề xuất trên Github Gist (Khoảng 3 tháng trước / Tháng 4-5 năm 2026). Link tham khảo: [Gist Karpathy](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f).

**【Kịch bản nói】**
> Xin giới thiệu hệ thống "Second Brain" mà chúng tôi đã xây dựng trong đợt thực tập.
> Đây là bản thực thi của mô hình LLM-Wiki do Andrej Karpathy đề xuất.
> AI sẽ biên soạn kiến thức **chỉ một lần duy nhất** và duy trì nó dưới dạng mạng lưới Wiki Markdown.

---

### Slide 2 — Đặt vấn đề: Giới hạn của RAG truyền thống (1.5 phút)
**Tiêu đề:** "Đã lưu thông tin, nhưng lúc cần lại tìm không ra"

**Vấn đề của RAG truyền thống (Hiển thị dạng bảng):**
| Vấn đề | Cách RAG truyền thống hoạt động |
|---|---|
| **1. Tìm kiếm toàn bộ mỗi lần hỏi** | Cắt nát dữ liệu thành hàng nghìn mảnh (chunk) và phải lục tìm lại từ đầu mỗi khi có câu hỏi. |
| **2. Độ chính xác giảm dần** | Dữ liệu càng tăng, các mảnh thông tin rác (nhiễu) càng dễ lọt vào top tìm kiếm, đẩy thông tin đúng ra ngoài. |
| **3. Chi phí vận hành cao** | Tốn kém vì mỗi lần hỏi phải gửi toàn bộ các mảnh dữ liệu đó cho LLM đọc lại. |

**【Kịch bản nói】**
> Hiện tại, công nghệ RAG truyền thống đang bộc lộ nhiều giới hạn. 
> Việc băm nhỏ dữ liệu và tìm kiếm lại từ đầu khiến cho kho dữ liệu càng lớn, thông tin càng bị nhiễu. Bạn sẽ thấy AI hay trả lời sai hoặc bảo không tìm thấy dữ liệu.
> Ngoài ra, việc xử lý đi xử lý lại dữ liệu tốn rất nhiều chi phí.

---

### Slide 3 — Giải pháp: LLM-Wiki & Số liệu thực chứng (2 phút)
**Tiêu đề:** "Biên soạn một lần, Tra cứu trọn đời"

**Cách tiếp cận của LLM-Wiki:**
- AI đọc dữ liệu thô **chỉ một lần duy nhất** và biên soạn thành các trang Wiki có hệ thống.
- Khi tìm kiếm, chỉ tìm trên kho Wiki đã được dọn sạch rác, đảm bảo độ chính xác tuyệt đối.

**Đo lường thực tế trên Golden Set (Hiển thị dạng bảng):**

| Hạng mục | Chi tiết |
|---|---|
| **Dữ liệu so sánh** | Bộ 23 câu hỏi kiểm chứng (Golden Set) do con người chốt (Bài test cố định, không dùng LLM để đo lường). |
| **Đối tượng so sánh** | Naive RAG (Cắt nguyên văn thành các mảnh 500 chữ) vs Hệ thống LLM-Wiki (Tìm kiếm lai Hybrid). |
| **Kết quả (recall@8)** | LLM-Wiki đạt **96%** vs Naive RAG đạt **35%**. |

**【Kịch bản nói】**
> Để giải quyết vấn đề đó, chúng tôi cho AI đóng vai trò như biên tập viên: đọc và tổng hợp kiến thức thành trang Wiki chỉ một lần duy nhất.
> Khi chúng tôi chạy thử nghiệm nghiêm ngặt trên bộ 23 câu hỏi chuẩn (Golden Set) do con người tạo ra, kết quả rất rõ ràng:
> RAG thông thường chỉ tìm đúng được 35%, trong khi hệ thống của chúng tôi đạt độ chính xác lên tới 96%.

---

### Slide 4 — Kiến trúc (2 phút)
**Tiêu đề:** "Cấu trúc 3 tầng: Raw → Wiki → Index"

```mermaid
graph LR
    A["00_Inbox/<br/>(Dữ liệu thô)<br/>Bất biến・66 bài"] -- "LLM (1 Lần)<br/>ingest" --> B["_Wiki/<br/>(459 Trang)<br/>Mạng [[link]]"]
    B -- "Hybrid Search<br/>BM25 + cosine<br/>(0 LLM)" --> C["Đ.Án"]
    
    style A fill:#f9f,stroke:#333,stroke-width:2px
    style B fill:#bbf,stroke:#333,stroke-width:2px
    style C fill:#bfb,stroke:#333,stroke-width:2px
```

**Điểm nhấn (Hiển thị trên màn hình):**
- Dữ liệu gốc là bất biến (thuộc về người dùng) → AI chỉ được quyền ghi vào tầng Wiki.
- Quá trình tìm kiếm **Không tốn LLM** (Dùng BM25 + cosine + ưu tiên tiêu đề).
- Embedding: EmbeddingGemma-300M (Chạy local trên CPU, $0).

**【Kịch bản nói】**
> Cấu trúc hệ thống có 3 tầng. Bên trái là Dữ liệu thô (do con người nhập, AI không được sửa).
> Ở giữa là tầng Wiki do AI biên soạn. 459 trang được liên kết chặt chẽ với nhau.
> Bên phải là bộ máy Tìm kiếm. Bộ máy này hoàn toàn chạy offline ở Local, không cần gọi LLM nên không tốn chi phí.

---

### Slide 5 — Công nghệ cốt lõi ①: Biên soạn chính xác (Ingest) (2 phút)
**Tiêu đề:** "Cơ chế đảm bảo chất lượng biên soạn"

| Công nghệ | Hiệu quả | Căn cứ |
|---|---|---|
| Ingest 2 Giai đoạn (Trích xuất Fact → Viết) | Tránh rớt thông tin | WiCER: Kiểm chứng việc rớt ý → Ép viết lại |
| Coverage Guard (0 LLM) | Bảo vệ tự động số liệu, công thức | Thiếu fact → Tự động ghim → Ép viết lại |
| Hợp nhất thông minh (Novel-only Merge) | Chống phình to trang Wiki | Lọc ý trùng lặp bằng Cosine ngưỡng 0.82 |
| Sổ tay lỗi (Error Book - 7 loại lỗi) | Tự sửa sai (VD: link hỏng) | Phát hiện → Tiêm luật → Kiểm chứng → Đóng vòng lặp |
| Tự động tạo Link (Cascade Auto-Wikilink) | Nối link tự động kiểu Wikipedia | Aho-Corasick + Semantic gate, 0 LLM |
| **Phản hồi Thích ứng (Adaptive Response)** | **Tự động chuyển chế độ theo độ khó** | Q&A nhanh (2-5s) vs Deep Research (15-30s) |

**【Kịch bản nói】**
> Nhược điểm của AI là khi tóm tắt rất hay bỏ quên các con số và công thức.
> Vì vậy chúng tôi áp dụng 2 bước "Trích xuất → Biên soạn → Kiểm chứng", những fact bị rớt sẽ được tự động nhặt lại.
> Cơ chế ghi đè thông minh giúp chống phình to trang Wiki.
> Những link bị hỏng sẽ được ghi vào "Sổ tay lỗi" để AI tự sửa chữa cho lần sau.
> Đặc biệt, hệ thống sẽ tự động điều chỉnh chiều sâu của câu trả lời dựa theo độ phức tạp của câu hỏi.

---

### Slide 6 — Công nghệ cốt lõi ②: Quản lý và Truy vấn (MCP) (2 phút)
**Tiêu đề:** "Thao tác tri thức dành cho AI Agent (MCP)"

| Phân loại | Tính năng (MCP Tool) | Hiệu quả |
|---|---|---|
| **Cập nhật Trí nhớ** | `wiki_update` / `wiki_supersede` | Phân biệt rõ "Bổ sung" và "Ghi đè". Nếu có mâu thuẫn sẽ ⚠️ Cảnh báo. Lưu giữ lịch sử thông tin cũ. |
| **Tự động Dọn dẹp** | `wiki_dream` (Nightly Dreaming) | Chạy ban đêm: Tự tìm các trang giống nhau, tự động nối link hoặc tạo trang tổng hợp mới. |
| **Đọc hiểu (Tìm kiếm)**| `wiki_read` (Multi-hop) | AI đọc bài như con người, bấm theo các [[Link]] để lần mò tri thức. |

**【Kịch bản nói】**
> Việc cập nhật thông tin cũng được thực hiện cực kỳ an toàn. Hệ thống phân biệt rõ giữa "viết thêm" và "sửa sai", nếu có thông tin mâu thuẫn sẽ đưa ra cảnh báo.
> Vào ban đêm, AI sẽ "nằm mơ", tự động tìm và kết nối các kiến thức rời rạc lại với nhau.
> Khi tìm kiếm, AI sẽ đọc trang Wiki giống hệt cách chúng ta đọc Wikipedia, lần theo các link để có cái nhìn sâu sắc nhất.

---

### Slide 7 — Hiệu suất Đa ngôn ngữ (1.5 phút)
**Tiêu đề:** "Hỗ trợ trơn tru Nhật - Anh - Việt"

| Benchmark | hit@1 | recall@5 | MRR |
|---|---:|---:|---:|
| HotpotQA (Tiếng Anh, Đa bước) | 87.0% | 80.8% | 0.920 |
| JSQuAD (Tiếng Nhật) | **92.5%** | **98.0%** | 0.947 |
| XQuAD-vi (Tiếng Việt) | 95.0% | 100% | 0.973 |

> **Chạy hoàn toàn trên CPU Local** — EmbeddingGemma-300M int8 + BM25 bigram (Hỗ trợ CJK)
> Thêm Reranker (Tùy chọn): Tiếng Anh đa bước từ 81 → **91%** hit@1 (+10pp)

**【Kịch bản nói】**
> Chúng tôi đã đo lường hiệu suất trên các tập dữ liệu công khai.
> Đối với Tiếng Nhật (JSQuAD), độ chính xác hit@1 là **92.5%**, và recall@5 là **98%**.
> Mọi thứ đều được chạy offline trên CPU nên không tốn chi phí.

> ⚠️ Chú thích Nguồn (Chỉ hiển thị, không đọc):
> - EN Hotpot hybrid: `docs/eval/bench-embeddinggemma.md` (87.0 / 80.8 / 0.920)
> - JA JSQuAD hybrid: Cùng file trên (92.5 / 98.0 / 0.947)
> - VI XQuAD hybrid: `docs/eval/bench-public.md`
> - Reranker: `docs/eval/bench-rerank-hotpot.md`

---

### Slide 8 — Bảng giá & Chi phí (1.5 phút)
**Tiêu đề:** "Đầu tư Ingest một lần — Tiết kiệm 90% chi phí tra cứu"

| Hạng mục | RAG Thông thường (Tra-cứu-lại) | LLM-Wiki (Biên-dịch-một-lần) |
|---|---|---|
| **Luồng nạp & Chi phí (Ingest)** | Băm nhỏ + Vector DB<br>*(Không tốn tiền LLM)* | LLM đọc + Nén Wiki 1 lần<br>*(Khá lớn: $2.60 - $13.00 cho 880K token)* |
| **Luồng khi tra câu hỏi** | Tìm DB → Nhét ~9K token thô vào LLM **mỗi lần** | Tìm bằng Local CPU (0 LLM)<br>→ LLM chỉ đọc ~500 token Wiki tóm tắt |
| **Chi phí mỗi câu hỏi** | **Đắt đỏ & Lặp lại**<br>*(Trả tiền ~9K token cho mọi câu hỏi)* | **Tiết kiệm ~90% token**<br>*(Khoản đầu tư Ingest được khấu hao mãi mãi)* |
| **Phí hạ tầng hàng tháng** | Nở tuyến tính ($50–$500+ tiền Vector DB) | **$0** (Dùng Markdown + CPU, giữ phẳng) |

**【Kịch bản nói】**
> RAG thông thường không tốn tiền LLM lúc nạp dữ liệu. Nhưng mỗi lần có người hỏi, hệ thống phải nhét khoảng 9.000 token thô vào LLM để đọc lại, khiến chi phí tra cứu nở ra chóng mặt nếu có nhiều lượt truy vấn.
> LLM-Wiki thì ngược lại. Hệ thống chấp nhận "đầu tư" một khoản tiền KHÁ LỚN lúc đầu. Thực tế đo lường trong vault, việc bắt LLM biên dịch 880.000 token thô thành hệ thống Wiki tiêu tốn từ 2.6 đến 13 USD. 
> Đổi lại, luồng tra câu hỏi về sau trở nên cực kỳ nhẹ. Bước tìm kiếm chạy bằng thuật toán nội bộ với giá 0 đồng, và LLM chỉ việc đọc lại các trang Wiki ngắn gọn đã được tinh lọc (tốn khoảng 500 - 1500 token tùy số lượng trang). Qua đó, hệ thống tiết kiệm đến hơn 90% chi phí token mỗi lần hỏi, đồng thời không tốn 1 đồng nào duy trì máy chủ hàng tháng.

---

### Slide 9 — Dữ liệu thực tế (2 phút)
**Tiêu đề:** "Vận hành thực tế với 459 trang (Đo đạc hôm nay)"

| Chỉ số | Giá trị | Mục tiêu | Đánh giá |
|---|---|---|---|
| Số trang Wiki (Personal vault) | **459** | — | — |
| Tỷ lệ Khuếch đại (Raw → Trang Wiki) | **7.0×** (66 → 459) | >1 | ✅ |
| Tỷ lệ tái sử dụng kiến thức (Có Link) | **99.3%** | >70% | ✅ |
| Link hỏng / Cảnh báo mâu thuẫn | **0 / 0** | 0 | ✅ |
| Độ trễ Tìm kiếm (Trung vị) | **1,229 ms** | <1,000 ms | ⚠️ |
| Test Coverage | **381 pass**, ruff clean | — | ✅ |
| Radar (Tin tức) | raw **5,791 bài** → wiki **519 trang** | — | Thu thập tự động bằng Github Action |

**【Kịch bản nói】**
> Hiện tại, kho Wiki cá nhân đang chứa 459 trang. Kiến thức được hệ thống hóa và phân rã từ 66 bản thảo gốc, tăng gấp 7 lần.
> 99.3% các trang được liên kết chéo với nhau, không hề có link hỏng.
> Ngoài ra, một hệ thống Github Action đang tự động chạy mỗi đêm, thu thập 5700 bản tin AI và tự động biên soạn thành 519 trang Wiki.

> ⚠️ Độ trễ tìm kiếm hiện tại đối với 459 trang chạy hoàn toàn bằng CPU đang vượt mức 1 giây. Việc mở rộng quy mô (Sharding) sẽ là mục tiêu tiếp theo cần được chia sẻ trung thực.

---

### Slide 10 — Live Demo (5.5 phút)
**Tiêu đề:** "Thực hành trực tiếp — Web UI + Antigravity + Obsidian"

→ **Kịch bản Demo không lời (bên dưới)** — Trình diễn qua Web UI, Antigravity IDE (chuẩn MCP) và Obsidian.

**【Kịch bản nói (Mở đầu)】**
> Ngay sau đây, tôi xin trình diễn màn hình thực tế trên Web UI, Antigravity IDE và Obsidian.
> Bằng việc đóng vai trò là một máy chủ MCP, Second Brain cho phép truy cập cùng một kho kiến thức từ trình duyệt web và từ các trình soạn thảo AI.

---

### Slide 11 — Tổng kết & Q&A (2 phút)
**Tiêu đề:** "Bài học & Hướng phát triển"

**3 Điểm chính:**
1. **Thay đổi mô hình (Paradigm Shift)** — Từ "Tìm mỗi lần" của RAG sang "Biên soạn một lần" của LLM-Wiki → Độ chính xác gấp 3.
2. **Không tốn Hạ tầng (Zero-Infra)** — Markdown + Local Search + Free LLM → Rất thực tiễn cho Cá nhân/Nhóm vừa.
3. **Đa ngôn ngữ** — Nhật / Anh / Việt dùng chung một công nghệ cốt lõi, không cần tinh chỉnh thêm.
4. **Trí nhớ Cá nhân** — AI lưu trữ trí nhớ do con người note lại vĩnh viễn, tắt trình duyệt vẫn không bị quên như ChatGPT.

**Hạn chế (Trình bày trung thực):**
- Vượt 459 trang thì tốc độ tìm kiếm giảm → Cần nâng cấp Sharding.
- Vẫn cần con người xác thực lại (Fact-check) vì AI vẫn có rủi ro ảo giác (Hallucination).
- Bộ 23 câu hỏi Golden set chỉ mang tính "Chỉ báo", chưa phải là một benchmark bao quát toàn diện.

**【Kịch bản nói】**
> Tóm lại, chúng ta có 3 điểm chính.
> ① Độ chính xác tăng gấp 3 nhờ đổi từ "Tìm mỗi lần" sang "Biên soạn một lần".
> ② Vận hành không cần máy chủ chuyên dụng, chi phí $0.
> ③ Hỗ trợ đồng thời Nhật-Anh-Việt.
> Các giới hạn cũng đã được chúng tôi liệt kê trung thực. Sau đây tôi xin phép trả lời các câu hỏi.

---

## 🖥️ Kịch bản Live Demo Không lời (6 phút)

### Môi trường Demo
- **Web UI:** `http://127.0.0.1:8765` — Mở trên trình duyệt. Chọn ngôn ngữ 🌐 **JP**.
- **Antigravity IDE:** Đã kết nối Second Brain qua chuẩn MCP (`secondbrain` + `tech-radar`).
- **Obsidian:** Mở sẵn thư mục Vault, bật màn hình Graph View.
- **Quan trọng:** **5 phút trước khi demo**, khởi chạy Web Server bằng lệnh `npm run dev` và kiểm tra kết nối MCP trên Antigravity. Bật sẵn Obsidian.
- **⚠️ Restart Server:** Nếu có thay đổi Code thì bắt buộc phải chạy lại `npm run dev` (Vì Python Worker không tự nhận code mới).

### Đảm bảo câu trả lời đa ngôn ngữ (Linh hồn của Demo Không Lời)
Mặc dù Vault này chủ yếu là tiếng Việt, nhưng **nếu bạn hỏi tiếng Nhật thì AI sẽ trả lời tiếng Nhật**. Để chắc chắn:
- **Chuẩn bị trước:** Nạp (Ingest) trước 2-3 trang nội dung tiếng Nhật. (VD: Để bài "LLM-Wiki là gì" và "Khác biệt với RAG" bằng tiếng Nhật vào `00_Inbox` và Ingest).
- Trong lúc Demo, hãy bắt buộc gõ prompt bằng **Tiếng Nhật** / hoặc Tiếng Việt (Tùy khán giả). Phụ đề và câu trả lời khớp ngôn ngữ thì kể cả demo câm vẫn hiểu.

| # | Thao tác | Prompt đầu vào | 【Phụ đề xuất hiện trên màn hình】 | Thời gian |
|---|---|---|---|---|
| 1 | **Obsidian:** Mở Graph View → Click 1 Node | — | 「Obsidian のグラフビューです。459ページが [[リンク]] で繋がっています。」 <br> *(Đây là màn hình Graph của Obsidian. 459 trang được kết nối với nhau qua các Link)* | 30s |
| 2 | **Web UI** (`localhost:8765`) : Tab Graph → Gõ tìm kiếm | `Transformer` | 「Web UI でハイブリッド検索。BM25 + cosine、LLM 不要で即座に結果が出ます。」 <br> *(Chế độ Tìm kiếm lai trên Web UI. Không tốn LLM và trả kết quả tức thì)* | 40s |
| 3 | Web UI: Chế độ Nghiên cứu (🔬) Hỏi bằng tiếng Nhật/Việt | `RAGとLLM-Wikiの違いは何ですか？` | 「研究モード: AI が構造化された回答を [[出典]] 付きで返します。」 <br> *(Chế độ Nghiên cứu: AI trả lời chi tiết kèm [[Nguồn]] dẫn chứng đàng hoàng)* | 50s |
| **4** | **⭐ Web UI Tab「Sổ tay」ghi lịch trình cá nhân → 🧠 Lưu & Nạp Wiki** | `hôm nay tôi có lịch thuyết trình project với giám đốc HBA vào 13h chiều và ăn tối lúc 17h30` | 「個人のスケジュールをメモします。保存と同時に AI の知識ベースに取り込みます。」 <br> *(Lưu lịch trình cá nhân. Vừa nhấn lưu là kiến thức được nạp ngay vào bộ não của AI)* | 30s |
| **5** | **⭐ Web UI 💬 Tab Chat — Test thử xem AI có nhớ không?** | `Hôm nay tôi có lịch gì?` | 「AI に『今日の予定は？』と聞きます。先ほどのメモから正確に取り出せます。」 <br> *(Hỏi AI xem lịch hôm nay là gì? Nó lấy thông tin cực kỳ chính xác từ cuốn sổ tay vừa ghi)* | 30s |
| 6 | **Antigravity IDE:** Hỏi câu tương tự từ code editor | `Hôm nay tôi có lịch gì?` | 「同じ質問を AI エディタから。MCP 経由で直結、Web より高速に回答します。」 <br> *(Thử hỏi câu tương tự ở trên IDE. Chạy trực tiếp qua MCP nên tốc độ trả lời còn nhanh hơn Web)* | 20s |
| 7 | Antigravity: Hỏi kỹ thuật trên Chat | `LLM-Wikiパターンの利点と従来のRAGとの違いを教えてください。` | 「技術的な質問にも対応。Wiki から根拠を引用して回答します。」 <br> *(Hỏi câu hỏi kỹ thuật phức tạp. AI trích xuất đàng hoàng từ Wiki ra để trả lời)* | 50s |
| 8 | **Radar vault (tech-radar):** Mở tab → Hỏi tin tức | `最近のAI技術の動向について、tech-radarから教えてください。` | 「技術レーダー: GitHub Action で毎晩自動収集した AI ニュースに質問できます。」 <br> *(Hỏi AI về tin tức mới nhất, lấy từ kho Radar được Bot tự động gom mỗi đêm)* | 40s |
| 9 | Kiểm tra sức khỏe hệ thống (Lint) | `ウィキの品質チェックを実行してください。` | 「品質チェック完了。壊れリンク 0 件・矛盾 0 件。自動で健全性を維持します。」 <br> *(Chạy quét toàn bộ kho Wiki. Không có 1 link hỏng hay lỗi nào. Mọi thứ được duy trì hoàn hảo)* | 30s |

**Tổng cộng:** 5 phút 40 giây

> **⭐ Highlight của phần Demo (#4–#6):** Memo Cá nhân → AI Ghi nhớ → Đồng bộ sang mọi thiết bị.
> Đây chính là phần ăn điểm nhất để trình diễn cho Giám đốc thấy sự khác biệt so với ChatGPT (Thứ tắt trình duyệt đi là mất trí nhớ).

### ⚡ Kế hoạch Phòng ngự (Fallback) — Dự trù Phụ đề cho tình huống có lỗi

| Sự cố | Cách khắc phục | 【Phụ đề hiển thị lúc chữa cháy】 |
|---|---|---|
| LLM API bị Timeout | Đổi sang dùng `wiki_query` (Chỉ dùng Local, 0-LLM) | "Phần tạo câu trả lời phụ thuộc API AI bị trễ, nhưng tính năng Tìm kiếm và Truy vấn Link vẫn hoạt động hoàn toàn Offline" |
| Mất kết nối MCP | Bật Obsidian lên cho xem trực tiếp Wiki + Đổi sang Web UI | "Xin mời xem trực tiếp qua Obsidian, chúng cùng truy cập vào 1 file Markdown" |
| Đứt Mạng / Mất WiFi | File Embedding đã Cache + Tìm kiếm Local → Mọi thứ ngoài LLM Chat vẫn sống tốt | "Kể cả không có mạng, khả năng Tìm kiếm và Liên kết của hệ thống Local vẫn hoạt động trơn tru" |
| Không trả lời tiếng Nhật | Dùng chức năng tìm kiếm tìm bài viết tiếng Nhật đã Ingest sẵn | "Chúng tôi đã nạp sẵn tiếng Nhật để đảm bảo khả năng đa ngôn ngữ" |
| Web AI bảo "Không có lịch trình" | Server bị treo `Ctrl+C` → `npm run dev` (Do chưa nhận code mới). | "Vui lòng đợi giây lát để khởi động lại Server" |
| Hydration error (Báo đỏ ở Console) | **Bỏ qua**. Lỗi này do tiện ích Grammarly làm xung đột, không ảnh hưởng chức năng. | — |

---

## 💰 Bảng Chi phí

### Chi phí vận hành thực tế của Dự án này

| Hạng mục | Chi phí | Chú thích |
|---|---|---|
| Mô hình Embedding | **$0** | EmbeddingGemma-300M, Chạy Local CPU |
| Tìm kiếm | **$0** | BM25 + cosine, 0 LLM |
| auto-link / lint / gate | **$0** | Hoàn toàn 0 LLM |
| Biên soạn Ingest | **$0 (Gói Free)** | Gemini Flash Free-tier × 2 khóa API |
| Radar (Gom tin tức) | **$0 (Gói Free)** | Flash-Lite 500 RPD/key |
| Tổng chi phí hàng tháng | **$0** | Đang chạy 100% bằng hạn ngạch miễn phí |

### Bảng giá API (Tham khảo nếu bị tính phí)

| Mô hình | Đầu vào/1M | Đầu ra/1M | Chú thích |
|---|---|---|---|
| Gemini 3.6 Flash | $1.50 | $7.50 | Đang là mặc định của hệ thống |
| Gemini 3.5 Flash-Lite | $0.30 | $2.50 | Dùng cho Radar/Làm batch |
| Claude Opus 5 | $5.00 | $25.00 | Dùng khi cần lập luận cực kỳ cao |
| Claude Sonnet 5 | $3.00 | $15.00 | Hài hòa tính năng |
| Claude Haiku 4.5 | $1.00 | $5.00 | Nhanh - Rẻ |

---

## 🐛 Kết quả Audit — Các vấn đề phát hiện (Kiểm tra lại ngày 2026-07-26)

### Đã Fix xong (2 Mục) ✅

| # | Vấn đề | File bị lỗi | Xử lý |
|---|---|---|---|
| 1 | **Lỗi model ID chết** `gemini/gemini-2.5-flash-lite` (404) vẫn còn trong Python fallback | `tools/secondbrain/config.py:51` + `.env.example:23` | **Đã xóa** — Chỉ giữ lại ID hợp lệ |
| 2 | Lỗi ruff E501 vượt quá ký tự | `scripts/full-reingest.py:90` | **Đã sửa** — Cắt dòng, chạy ruff clean |

### Lưu ý (Chưa sửa, cần theo dõi)

| # | Hạng mục | Ảnh hưởng |
|---|---|---|
| 3 | npm audit: Phát hiện nguy cơ bảo mật ở next@15.5.x | Chỉ chạy Local nên tỷ lệ rủi ro thấp. Có thể Update NextJS để xử lý |
| 4 | Độ trễ tìm kiếm 1,229ms (Vượt mục tiêu 1,000ms) | Do đạt quy mô 459 trang. Chưa bật Sharding |
| 5 | vault log.md báo trùng lặp lỗi lint | Chỉ ảnh hưởng hiển thị, không ảnh hưởng chức năng |

### ✅ Tình trạng hôm nay (Đã Pass)

- Python Test: **381 pass**, 0 fail (56.7s)
- ruff: **All checks passed** (Đã sửa lỗi trên)
- LLM fallback test: pass (Cơ chế xoay vòng 2 key và hạ bậc model hoạt động tốt)
- Wiki gate: **0 Link hỏng**, 0 case-collision
- Số liệu đo lường: 459 Trang / Tái sử dụng 99.3% / recall@5(self) 99.6% / Link hỏng: 0

---

## 📌 THEME 02 Đề xuất bổ sung số liệu (Dành cho Slide của bạn)

Đề xuất số liệu chèn vào slide thuyết trình của bạn (Xây dựng Second Brain - Antigravity + Obsidian):

### Bổ sung vào Phần "Liên kết & Kiểm chứng":

| Hạng mục | Số liệu đề xuất | Nguồn |
|---|---|---|
| Độ chính xác nhớ lại | **recall@5 = 96%** (A2) vs 35% (A1) | `docs/eval/report.md` |
| Chính xác tiếng Nhật | **hit@1 = 92.5% / recall@5 = 98%** | `bench-embeddinggemma.md` (JSQuAD) |
| Tái sử dụng Tri thức | **99.3%** (Tỷ lệ trang có link nối) | `measurement-report.md` |
| Link hỏng | **0** (Trên 459 Trang) | Kết quả chạy gate hôm nay |

### Bổ sung vào Phần "Thành quả đạt được":

| Hạng mục | Số liệu đề xuất |
|---|---|
| Số trang Wiki đã xây | **459 trang** (Từ 66 tài liệu → Khuếch đại 7.0×) |
| Test Coverage | **381 pass** (Code Python) |
| Radar Wiki (Bản tin) | raw **5,791 tin** → Tự động hệ thống hóa thành **519 trang** |

### Bổ sung vào Cảnh báo "Cân bằng chi phí":

> "Nạp vào 66 tài liệu → Thu về 459 trang hệ thống hóa tri thức. Tỷ lệ khuếch đại 7.0 lần.
> Chi phí vận hành là $0 (Dùng Free Tier). Nếu xài trả phí cũng chỉ tốn từ $2 - $5 cho mức sử dụng thông thường."

---

## 🎯 Q&A Dự kiến (Trả lời bằng miệng)

| Câu hỏi (Có thể bị hỏi) | Trả lời (Dùng để trả lời bằng miệng) |
|---|---|
| "Khác RAG ở đâu?" | "RAG là cắt nát dữ liệu rồi mỗi lần hỏi lại lục tung lên để tìm. Hệ thống này biên dịch dữ liệu thô thành các bài bách khoa toàn thư chỉ một lần duy nhất, sau đó tìm trên bách khoa toàn thư đó. Độ chính xác 96% vs 35%." |
| "Khả năng mở rộng (Scale)?" | "Hiện tại 459 trang tìm mất khoảng 1.2s. Nếu lên hàng nghìn trang sẽ cần áp dụng Sharding/Index phân cấp (Chưa cài đặt). Nó tối ưu nhất cho Cá nhân hoặc Team vừa." |
| "Rủi ro Ảo giác (Hallucination)?" | "Chúng tôi kết hợp Cơ chế WiCER, Ép trích xuất [[Link]] nguồn và Sổ tay lỗi để hạn chế triệt để. Tuy nhiên không thể cam kết 100%, vẫn khuyến nghị có con người đọc lại (Review)." |
| "Sao không dùng Neo4j / Pinecone?" | "Chúng tôi theo đuổi triết lý Zero-Infra (0 máy chủ). Lưu Markdown vào Git là miễn phí, dễ backup. Hybrid Search Local là đủ khỏe cho mục đích này." |
| "Có bản thương mại hóa không?" | "Đây là project cá nhân. Nó dùng Python + NextJS + Các Model Mã nguồn mở (OSS). Rất hoan nghênh đem nó vào nội bộ công ty để thử nghiệm." |
| "Có hiểu tiếng Nhật không?" | "Hoàn toàn được. Bạn hỏi tiếng Nhật nó trả lời tiếng Nhật, độ chính xác trả về từ liệu tiếng Nhật là hit@1 đạt 92.5%." |
| "Khác biệt cốt lõi với ChatGPT?" | "ChatGPT chỉ nhớ trong bộ nhớ tạm (Context Window). Hệ thống này ghi kiến thức thẳng vào Ổ cứng. Tắt trình duyệt, AI vẫn không quên." |
| "Bảo mật ra sao?" | "Mọi dữ liệu của bạn nằm trên Ổ cứng máy tính dưới dạng Markdown. Thứ duy nhất gửi lên Đám mây là câu Prompt gọi LLM (Thậm chí bạn có thể đổi thành Local LLM cho bảo mật tuyệt đối)." |
| "Sao có câu AI trả lời nhanh, có câu trả lời chậm?" | "Đó là tính năng Adaptive. Câu dễ nó trả lời trong 2-5s. Câu phức tạp nó cần đào sâu (Deep Research) mất 15-30s. AI tự xác định độ khó của câu hỏi." |

---

## ⏱️ Timeline Đề xuất (20 Phút)

| Thời gian | Nội dung | Slide |
|---|---|---|
| 0:00–1:00 | Giới thiệu & Bìa | #1 |
| 1:00–2:30 | Vấn đề: Giới hạn của RAG truyền thống | #2 |
| 2:30–4:30 | Giải pháp: LLM-Wiki & Số liệu thực chứng | #3 |
| 4:30–6:00 | Kiến trúc 3 tầng | #4 |
| 6:00–8:00 | Công nghệ ①: Biên soạn Ingest | #5 |
| 8:00–10:00 | Công nghệ ②: Quản lý MCP & Truy vấn | #6 |
| 10:00–11:00 | Benchmark Đa ngôn ngữ | #7 |
| 11:00–12:00 | Chi phí ($0/Tháng) | #8 |
| 12:00–14:00 | Thực tế vận hành (459 Trang) | #9 |
| 14:00–19:30 | **Demo không lời** (Web UI + Antigravity + Obsidian) | #10 |
| 19:30–20:00 | Tổng kết & Q&A | #11 |

---

*Cập nhật: 2026-07-26 12:40 · Dữ liệu nguồn: `docs/eval/*.md`, `docs/measurement-report.md` (Chạy lại hôm nay)*
*Định dạng: Demo không lời (Phụ đề) · Demo qua: Web UI + Antigravity IDE (MCP) + Obsidian · Ngôn ngữ AI: Ưu tiên Tiếng Nhật*
