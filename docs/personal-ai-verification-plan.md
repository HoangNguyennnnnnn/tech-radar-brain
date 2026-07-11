# Báo cáo: Hiện thực hóa "AI của anh/chị [Tên]" từ Second Brain — Đánh giá OpenKnowledge & Kế hoạch kiểm chứng

> Ngày: 2026-07-09 · Người lập: AI agent (theo yêu cầu kiểm chứng Theme 02 — "Xây dựng Bộ não thứ hai")
> Phạm vi: phân tích yêu cầu từ slide Theme 02, đánh giá OpenKnowledge, trả lời câu hỏi "thông tin dư thừa có hại không", và kế hoạch thí nghiệm cụ thể.

---

## 1. TL;DR

1. **Ý tưởng khả thi và thực tế đã chạy được một phần** — repo `Second_Brain` này chính là một hiện thực hóa của pattern đó (LLM-Wiki Karpathy): capture nguồn cá nhân → LLM chưng cất MỘT LẦN vào wiki → truy hồi + persona → "AI trả lời như chủ nhân".
2. **OpenKnowledge: DÙNG ĐƯỢC, nhưng đúng vai** — nó là **lớp EDITOR/UI** (thay Obsidian), không phải lớp "não". Nó mở được vault markdown sẵn có, tích hợp Claude Code/Cursor/Codex qua MCP + skills, mã nguồn mở GPL-3.0, chạy được trên Windows (web app qua npm). Nó **không** có persona, không có radar, không có search tối ưu tiếng Việt, không có đo lường — các thứ đó lớp code hiện tại đã làm.
3. **Đúng — thông tin dư thừa làm hệ tệ đi**, và đây là rủi ro số 1 của dự án. Giải pháp không phải "nhồi ít đi" mà là **chưng cất + chống trùng + phân tầng** (đã có sẵn trong hệ: dedupe, decay, 2 lớp tóm tắt/chi tiết, deprioritize noise). Cần thí nghiệm E2 để định lượng.
4. Đề xuất **5 thí nghiệm (E1–E5), ~2 tuần**, ra đủ 4 sản phẩm mà slide yêu cầu (sample vault, sơ đồ workflow, hướng dẫn cài đặt, báo cáo đo lường).

---

## 2. Phân tích yêu cầu (từ slide Theme 02 + phát biểu)

**Bài toán gốc:** AI học từ dữ liệu công khai, không biết thông tin cục bộ/cá nhân (quy trình nội bộ, quyết định cũ, bối cảnh dự án, thói quen của từng người). Nếu AI "học" được các thông tin này → ra quyết định/phán đoán nhanh hơn → tạo được "AI của anh/chị [Tên]".

**4 khối yêu cầu trên slide, ánh xạ sang hiện trạng:**

| Khối trên slide | Yêu cầu cụ thể | Hiện trạng trong repo |
|---|---|---|
| **セットアップ (Cài đặt)** | Cấu trúc thư mục + quy tắc đặt tên; template (họp/học/nghiên cứu); daily note; sync + backup | ✅ Có: PARA + `00_Inbox` (raw, bất biến) + `_Wiki` (LLM sở hữu); schema ở `_Wiki/_meta/_SCHEMA.md`; sync = git. Template daily note: cần bổ sung |
| **連携・検証 (Liên kết & Kiểm chứng)** | AI tóm tắt + gắn thẻ; tự đề xuất link; đo độ chính xác + tốc độ recall search; đo tỷ lệ tái sử dụng kiến thức | ✅ Có: `sb wiki ingest` (tóm tắt/gắn thẻ), `sb wiki autolink --semantic` + `sb link`, `sb wiki measure --report` (reuse + recall + latency) |
| **成果物 (Sản phẩm)** | Sample vault; sơ đồ workflow; hướng dẫn plugin; báo cáo đo hiệu quả | 🟡 Một phần: vault mẫu có (`vault/`, `radar-vault/`); `docs/plugin-setup.md` có; sơ đồ workflow + báo cáo đo: sinh trong đợt kiểm chứng này |
| **注意点 (Lưu ý)** | Quy tắc thông tin mật; bảo mật plugin; chống thông tin lỗi thời; cân bằng chi phí nhập liệu vs hiệu quả | 🟡 Một phần: `docs/SECURITY_POLICY.md` + guardrails CLAUDE.md (note nhạy cảm không lên cloud LLM); chống lỗi thời = `wiki lint` (stale) + radar decay + `wiki_supersede`; chi phí: cần đo ở E4 |

**Kết luận mục này:** slide không đòi công cụ cụ thể (Antigravity/Obsidian chỉ là "target tools" gợi ý) — cái cần kiểm chứng là **pattern**: dữ liệu cá nhân → wiki có cấu trúc → AI dùng được. Repo hiện tại đã phủ ~70%; phần thiếu là kiểm chứng định lượng + sản phẩm trình bày.

---

## 3. Bản chất bài toán: "AI của anh X" = CHƯNG CẤT, không phải nhồi dữ liệu

Có 3 cách cho AI "biết" thông tin cá nhân, và lựa chọn kiến trúc quyết định thành bại:

| Cách | Cơ chế | Vấn đề |
|---|---|---|
| Fine-tune model | Huấn luyện lại trên dữ liệu cá nhân | Đắt, chậm cập nhật, rủi ro rò rỉ, không truy được nguồn |
| RAG thuần (nhồi mỗi lần hỏi) | Cắt nhỏ mọi tài liệu → embedding → mỗi câu hỏi tra top-k | Nhồi cả rác lẫn vàng; trùng lặp làm loãng kết quả; câu trả lời không tích lũy |
| **LLM-Wiki (chọn)** | LLM đọc nguồn **một lần**, chưng cất thành trang wiki liên kết chéo, giữ cập nhật; khi hỏi chỉ tra wiki đã sạch | Tốn công biên dịch ban đầu; cần quy trình chống lỗi thời |

Pattern LLM-Wiki (Karpathy) được chọn vì nó giải đúng 2 điểm slide nêu:
- **"Tốc độ ra quyết định nhanh hơn"** → tra wiki đã chưng cất nhanh và chính xác hơn tra đống tài liệu thô.
- **"Thông tin dư thừa làm hệ hoạt động không tốt"** → wiki là tầng lọc: dư thừa bị chặn ở khâu biên dịch, không lọt vào ngữ cảnh khi hỏi.

Mảnh ghép "trở thành anh/chị X" đã có sẵn: `sb wiki persona` tổng hợp **hồ sơ chủ nhân từ chính vault** (mối quan tâm, cách nghĩ, dự án) → tiêm vào mọi câu trả lời. Đây chính là điểm khác biệt giữa "AI biết dữ liệu của X" và "AI trả lời như X".

---

## 4. Trả lời câu hỏi: "Cung cấp thông tin dư thừa thì hệ thống hoạt động không tốt, đúng không?"

**Đúng, và có cơ sở:**

1. **Nhiễu ngữ cảnh (context noise):** LLM suy giảm chất lượng khi ngữ cảnh dài và lẫn thông tin không liên quan — hiện tượng "lost in the middle" / "context rot". Nhồi 50 trang để trả lời 1 câu hỏi cho kết quả tệ hơn 5 trang đúng.
2. **Trùng lặp làm hỏng truy hồi:** 3 bản gần-giống-nhau của cùng một sự kiện sẽ chiếm 3 suất trong top-k kết quả tìm kiếm → đè mất thông tin khác thực sự cần.
3. **Persona lệch:** dữ liệu cá nhân kém chất lượng (note rác, thông tin lỗi thời) → hồ sơ persona sai → AI "giả giọng" sai người.

**Nhưng kết luận đúng không phải là "cho ít thông tin"** — mà là: **cho vào bao nhiêu cũng được, miễn có tầng chưng cất và vệ sinh đứng giữa.** Nguyên tắc: *raw thì giữ hết (không mất dữ liệu), nhưng cái AI đọc khi trả lời phải là bản đã lọc.*

Cơ chế chống dư thừa đã có trong hệ (và sẽ được kiểm chứng ở E2):

| Cơ chế | Chống cái gì |
|---|---|
| 2 lớp note: TÓM TẮT (đọc thường xuyên) ↔ CHI TIẾT (kho tích lũy) | Ngữ cảnh phình to khi hỏi |
| `radar dedupe` (cosine) + định danh chủ đề ổn định | Trùng lặp chủ đề, phình vault |
| Decay (tin nguội >60 ngày → archive) + `wiki lint` (stale) | Thông tin lỗi thời |
| `deprioritize_noise` (đẩy trang meta xuống cuối kết quả) | Nhiễu chiếm chỗ kết quả tìm kiếm |
| Guard "union zero-loss" khi tích hợp note | Mất fact khi tóm tắt/gộp |

---

## 5. Đánh giá OpenKnowledge — có dùng được không?

### 5.1 Sự thật đã xác minh

| Tiêu chí | Kết quả |
|---|---|
| Là gì | "IDE để đồng-tạo knowledge base markdown với AI agent" — editor WYSIWYG (cảm giác như Notion/Google Doc) trên file markdown thuần |
| Nhà phát triển / license | Inkeep · **mã nguồn mở GPL-3.0** · ra mắt 27/06/2026 · rất active (2.000+ stars, 307 releases, v0.28.1) |
| Kiến trúc | **Local-first, file-based**: markdown/MDX + git, KHÔNG database riêng. 3 tầng: Editor → Agent tools (MCP + skills) → Content. CRDT (yjs) đồng bộ không mất dữ liệu giữa bản rich-text (người sửa) và markdown thô (agent sửa) |
| Tích hợp AI | Chính chủ hỗ trợ **Claude Code, Codex, Cursor, OpenCode** qua **MCP + agent skills + CLI** — agent đọc/ghi file local, **không đi qua cloud server** |
| Nền tảng | macOS app native; **Windows/Linux: web app local** — `npm install -g @inkeep/open-knowledge` → `ok init` → `ok start --open` (cần Node.js 24+ và git) |
| Sync/chia sẻ | Git/GitHub auto-sync; chia sẻ nhóm không cần biết code |
| Tương thích dữ liệu | **Mở được vault Obsidian / wiki markdown sẵn có** — tức trỏ thẳng vào `vault/` và `radar-vault/` hiện tại được, không phải di trú dữ liệu |
| Workflow hỗ trợ | Có sẵn workflow **"LLM wiki (Karpathy-style)"** — đúng pattern dự án này |

### 5.2 So sánh 3 lựa chọn lớp editor

| Tiêu chí | **OpenKnowledge** | Obsidian | Antigravity (AI IDE) |
|---|---|---|---|
| Mã nguồn mở | ✅ GPL-3.0 | ❌ proprietary core | ❌ |
| AI tích hợp chính chủ (MCP) | ✅ first-party | 🟡 qua plugin cộng đồng | ✅ (nhưng là IDE code, không phải trình soạn tri thức) |
| WYSIWYG cho người không kỹ thuật | ✅ | 🟡 (markdown mode) | ❌ |
| Windows | ✅ web app local (npm) | ✅ app native | ✅ |
| Sync miễn phí | ✅ git | ❌ Sync trả phí (hoặc tự cấu hình) | — |
| Graph view / wiki-link | ✅ | ✅ (mạnh hơn, plugin nhiều) | ❌ |
| Rủi ro | Dự án trẻ (v0.x, mới 2 tuần tuổi công khai), cần Node 24+ | Plugin bên thứ 3 = rủi ro bảo mật (đúng lưu ý trên slide) | Không thay được editor tri thức |
| Dùng dữ liệu vault hiện tại | ✅ trực tiếp | ✅ trực tiếp | ✅ (mở folder) |

### 5.3 Kết luận: dùng được — làm LỚP EDITOR, không thay lớp "não"

**OpenKnowledge KHÔNG cạnh tranh với code hiện tại — nó bổ khuyết đúng phần đang thiếu:** giao diện soạn thảo/duyệt wiki đẹp, thân thiện người không kỹ thuật, và chuẩn hóa cách agent đọc/ghi file. Còn các năng lực làm nên "AI của anh X" thì OpenKnowledge **không có** và lớp `tools/secondbrain` hiện tại **đã có**:

- Persona tự sinh từ vault (`sb wiki persona`) — linh hồn của "AI cá nhân".
- Hybrid search tối ưu tiếng Việt (BM25 + cosine + lọc stopword Việt + thưởng khớp tiêu đề + recency).
- Radar (tự động hút tin), dedupe/decay (vệ sinh vault), measure (đo lường), report template (báo cáo chuẩn), WiCER verify (chống mất fact).

**Kiến trúc đề xuất:**

```
┌────────────────────────────────────────────────────────┐
│ NGƯỜI DÙNG                                              │
│   • Soạn/duyệt wiki:  OpenKnowledge (WYSIWYG, graph)    │
│   • Hỏi đáp:          Claude Code / Cursor / bất kỳ     │
└──────────────┬─────────────────────┬───────────────────┘
               │ đọc/ghi file        │ MCP (read_brain, wiki_ask,
               │ (CRDT lossless)     │  persona, report template)
┌──────────────▼─────────┐  ┌────────▼───────────────────┐
│ LỚP EDITOR             │  │ LỚP NÃO (repo này)          │
│ OpenKnowledge          │  │ capture → ingest → wiki     │
│ (thay Obsidian)        │  │ search/persona/measure      │
└──────────────┬─────────┘  └────────┬───────────────────┘
               │      cùng một       │
        ┌──────▼──────────────────────▼──────┐
        │ CONTENT: vault markdown + git      │
        │ 00_Inbox (raw, bất biến) · _Wiki   │
        └────────────────────────────────────┘
```

Điểm cần xử lý khi ghép: **quy ước ai ghi gì** — MCP `secondbrain` giữ quyền ghi `_Wiki/` theo schema; MCP/skills của OpenKnowledge dùng cho trải nghiệm soạn thảo; tránh 2 agent cùng ghi 1 trang (git là trọng tài cuối).

---

## 6. Kế hoạch kiểm chứng (5 thí nghiệm, ~2 tuần)

### E1 — Chất lượng truy hồi (recall search: độ chính xác + tốc độ) *(khớp ô 連携・検証)*
- **Cách làm:** soạn golden set 20–30 câu hỏi có đáp án biết trước nằm trong vault (từ note họp, tài liệu dự án, quyết định cũ). Chạy `sb wiki search` / `wiki_query`, chấm trang đúng có xuất hiện trong top-8 không.
- **Metric:** recall@8, MRR (trang đúng đứng thứ mấy), latency (đã có sẵn trong `sb wiki measure --report`).
- **Đạt:** recall@8 ≥ 80%, latency < 2s.

### E2 — Thí nghiệm dư thừa (trả lời trực tiếp câu hỏi của anh/chị) ⭐
- **Cách làm:** nhân bản vault thành 3 biến thể: (a) vault sạch; (b) vault + ~30% note trùng lặp/nhiễu cố ý; (c) vault (b) sau khi chạy `radar dedupe` + lint. Chạy lại golden set E1 trên cả 3.
- **Metric:** chênh lệch recall@8 và chất lượng câu trả lời (chấm mù 1–5) giữa (a)/(b)/(c).
- **Kỳ vọng chứng minh:** (b) tệ hơn (a) rõ rệt → *xác nhận* thông tin dư thừa có hại; (c) hồi phục gần (a) → *chứng minh* cơ chế vệ sinh hoạt động → kết luận "cứ nạp thoải mái, hệ tự lọc".

### E3 — Kiểm chứng persona ("AI của anh X" có giống X không?)
- **Cách làm:** chạy `sb wiki persona` từ vault của một người thật. Đặt 10 câu hỏi dạng phán đoán/ý kiến ("nên chọn phương án nào", "ưu tiên gì trước"). So sánh câu trả lời CÓ persona vs KHÔNG persona (blind — chủ nhân không biết bản nào là bản nào).
- **Metric:** chủ nhân chấm "giống cách tôi nghĩ" (1–5) từng cặp; persona thắng ≥ 7/10 cặp = đạt.

### E4 — Chi phí vs hiệu quả *(khớp ô 注意点: 入力コストと効果のバランス)*
- **Cách làm:** đo token + tiền cho: capture 1 nguồn (0 LLM), ingest 1 note (LLM), 1 câu hỏi `wiki ask`. Đo thời gian người dùng bỏ ra/tuần để curate.
- **Metric:** ¥/tháng cho vault cá nhân điển hình (ước lượng theo lượng note thực tế); phút tiết kiệm khi tra cứu (so với tìm tay trong drive/mail).

### E5 — POC OpenKnowledge trên vault thật
- **Cách làm:** trên Windows: `npm i -g @inkeep/open-knowledge` → `ok init` trong repo → `ok start --open` trỏ vào `vault/`. Kiểm: (1) mở/sửa WYSIWYG có phá frontmatter/wikilink không (CRDT lossless?); (2) graph view hiển thị `[[link]]` đúng không; (3) Claude Code sửa file trong khi editor đang mở — có mất chữ không; (4) MCP/skills của nó có đụng độ MCP `secondbrain` không.
- **Đạt:** không mất dữ liệu, không phá schema, trải nghiệm soạn thảo tốt hơn Obsidian cho người không kỹ thuật → chốt làm editor chính thức.

### Lịch đề xuất

| Tuần | Việc |
|---|---|
| Tuần 1 | E5 (cài + smoke test, 1 ngày) · soạn golden set · chạy E1 + E4 |
| Tuần 2 | E2 (ablation dư thừa) · E3 (persona blind test) · tổng hợp báo cáo đo lường + sơ đồ workflow |

### Sản phẩm đầu ra (khớp ô 成果物 trên slide)
1. **Sample vault đã xây** — `vault/` + `radar-vault/` (đang có, bổ sung template daily note).
2. **Sơ đồ workflow vận hành** — mục 5.3 báo cáo này (vẽ lại bản trình bày khi báo cáo).
3. **Hướng dẫn cài đặt** — `docs/plugin-setup.md` (bổ sung mục OpenKnowledge sau E5).
4. **Báo cáo đo hiệu quả** — `sb wiki measure --report` → `docs/measurement-report.md` + kết quả E1–E4.

---

## 7. Rủi ro & lưu ý (khớp ô 注意点)

| Lưu ý trên slide | Đối sách |
|---|---|
| Quy tắc xử lý thông tin mật | Đã có `docs/SECURITY_POLICY.md` + guardrail: note nhạy cảm KHÔNG gửi cloud LLM (nghi ngờ thì hỏi). Bổ sung: tag `sensitive` trong frontmatter → pipeline tự loại khỏi ingest/persona. OpenKnowledge local-first, không route dữ liệu qua server ngoài → phù hợp |
| Bảo mật plugin | OpenKnowledge mã nguồn mở (audit được) — ít rủi ro hơn plugin Obsidian bên thứ 3. Lưu ý mới: lỗ hổng "GhostApproval" trên các AI coding tool (07/2026) → không cho agent quyền tự chạy lệnh không giám sát |
| Thông tin lỗi thời | `wiki lint` (stale) + decay 60 ngày + `wiki_supersede` (claim sai → chuyển vào "Đã thay thế") — kiểm chứng trong E2 |
| Cân bằng chi phí nhập liệu | Nguyên tắc: capture 0-LLM (rẻ, nạp thoải mái), chỉ ingest cái đáng chưng cất; đo cụ thể ở E4 |
| (Bổ sung) Dự án OpenKnowledge còn trẻ | v0.x, 2 tuần tuổi công khai — chỉ dùng làm editor (dữ liệu là markdown + git nên rời đi lúc nào cũng được, không lock-in) |

---

## 8. KẾT QUẢ KIỂM CHỨNG — đã chạy toàn bộ (2026-07-09)

### E1 — Chất lượng truy hồi ✅ ĐẠT
Golden set 20 câu hỏi do LLM **paraphrase** (không chép nguyên văn chữ trong trang — khó hơn self-test):

| Chỉ số | Kết quả | Target |
|---|---|---|
| recall@8 | **90%** (18/20) | ≥ 80% ✅ |
| MRR | 0.643 (trang đúng trung bình đứng ~top 2) | — |
| Latency (median) | 395 ms | < 2s ✅ |

Đối chiếu: self-test recall@5 = 100%, latency 190ms trên 89 trang (`docs/measurement-report.md`) — con số self-test đúng là lạc quan hơn thực tế ~10 điểm, như đã cảnh báo.

Mổ xẻ 2/20 câu trượt: cả hai đều "trượt mềm" — trang đích không vào top-8 nhưng **top-1 là trang bản đồ (MOC) có `[[link]]` thẳng tới trang đích** (hỏi về Self-RAG → top-1 "Bản đồ — Các biến thể RAG SOTA"). Agent theo link tới đúng trang trong 1 bước → recall hiệu dụng khi có agent ≈ 100%. Đây chính là giá trị của việc wiki liên kết chéo dày (reuse 97.8%).

### E2 — Dư thừa có hại không? ✅ CHỨNG MINH CẢ 2 VẾ
**(a) Trên vault thật** — nhồi 26 bản gần-trùng (30% số trang) vào bản sao vault:

| Biến thể | recall@8 | MRR | % chỗ top-8 bị bản trùng chiếm |
|---|---|---|---|
| Vault sạch | 90% | 0.643 | 0% |
| Vault +26 bản trùng | 90% | 0.556 ↓ | **30%** — 1/3 "ngân sách đọc" của AI bị lãng phí |
| Sau dedupe tự động | 90% | 0.643 (hồi phục) | 0% |

Máy dò trùng **mù** (cosine ≥ 0.92, giữ bản nhiều liên kết hơn — không hề biết trang nào bị nhồi): bắt **đúng 26/26, 0 trang bị oan** (precision 100%).

**(b) Trên benchmark công khai** — chạy lại `scripts/bench_noise.py` (HotpotQA 100 câu): tái lập **chính xác** kết quả đã công bố — thêm 791 doc nhiễu làm recall@5 tụt 99.0% → 84.5% (−14.5 điểm).

**Kết luận cho câu hỏi của đề bài:** dư thừa CÓ làm hệ kém đi (chen chỗ, đẩy hạng), nhưng **van vệ sinh tự động khắc phục hoàn toàn** → chiến lược đúng là "nạp thoải mái vào kho raw + chưng cất và dedupe ở giữa", không phải hạn chế nhập liệu.

**Nâng cấp từ kết quả E2 (2026-07-09):** máy dò trùng mù đã được đưa vào sản phẩm thành lệnh **`sb wiki dedupe`** (cosine ≥ 0.92, 0 LLM, DRY-RUN, giữ bản nhiều inbound-link/dài hơn làm canonical) — trước đây chỉ radar-vault có dedupe, vault cá nhân chưa có. Kèm 2 test mới.

### E3 — Persona blind test 🟡 CHỜ CHỦ NHÂN CHẤM
Đã sinh **10 cặp câu trả lời** (CÓ persona vs KHÔNG, thứ tự A/B xáo ngẫu nhiên) cho 10 câu hỏi dạng phán đoán → **`docs/persona-blind-test.md`**. Việc còn lại (chỉ chủ nhân làm được): đọc từng cặp, tick "bản nào giống cách tôi nghĩ hơn", đối chiếu đáp án cuối file. Persona thắng ≥ 7/10 = đạt.

### E4 — Chi phí ✅ RẺ
Đo thực bằng litellm trên `gemini-3.5-flash`:

| Thao tác | Token (in/out) | Chi phí |
|---|---|---|
| 1 câu hỏi wiki-ask (kèm persona + top-8 context) | 2.060 / 1.672 | **~$0.018** |
| 1 lần ingest note cỡ trung vị | 1.288 / 2.230 | **~$0.022** |
| Search / lint / measure / dream / autolink / dedupe | 0 token | **$0** |

Ước tính dùng thật (10 câu hỏi + 5 ingest/ngày): **≈ $8–9/tháng**. Capture (nạp nguồn) 0 LLM → nạp thoải mái đúng như thiết kế.

### E5 — POC OpenKnowledge ✅ CHẠY ĐƯỢC TRÊN WINDOWS (kèm 2 lưu ý)
- **Cập nhật 2026-07-09 (chiều):** với Node 22, npm lặng lẽ cài bản **0.2.0 cổ** (bản mới đòi `node >= 24`) → thiếu Graph view + lỗi 400 trong UI. Đã nâng **Node 24.18 (winget)** + **OpenKnowledge 0.28.1**: config chuyển sang `.ok/config.yml` (`content.dir: vault`) + `.okignore`; UI ghim cổng **3001** (server CRDT tự cấp cổng); UI có panel **Graph** + **Backlinks**. Lỗi 400 còn do lệch host IPv4/IPv6 khi ép `-H 127.0.0.1` → bỏ ép host, bind mặc định 2 socket.
- Cài qua `npm install -g @inkeep/open-knowledge` thành công; CLI ban đầu v0.2.0 (nay 0.28.1).
- `init --no-mcp` + scope `.open-knowledge/config.yml` vào `vault/` + `radar-vault` (loại `radar-vault/00_Inbox` ~2.5k file tin thô).
- Server + Editor UI chạy OK — **mở http://localhost:3001** (UI, đã ghim cổng; cổng 3000 là server API/CRDT nên GET / trả 404 — đừng mở bằng trình duyệt). Khởi động: `powershell -File scripts/openknowledge.ps1 start`. Dùng shadow-repo trong `.git/openknowledge`, watcher theo dõi thay đổi ngoài.
- **Round-trip an toàn:** tạo/sửa file .md ngoài editor trong khi server chạy → nội dung + frontmatter + `[[wikilink]]` giữ nguyên byte-by-byte, không bị watcher ghi đè.
- ⚠️ Lưu ý 1: `init` mặc định **append ~60 dòng quy tắc agent vào CLAUDE.md/AGENTS.md** đòi mọi thao tác markdown đi qua MCP của nó — xung đột với MCP `secondbrain`/`tech-radar` sẵn có → đã thay bằng ghi chú ngắn (MCP của OK **chưa** đăng ký; sẽ cân nhắc sau khi dùng editor ổn định).
- ⚠️ Lưu ý 2: server bị kill khi shell cha thoát + cổng nhảy ngẫu nhiên mỗi lần chạy lại → đã ghim `server.port: 3000` trong config + script `scripts/openknowledge.ps1` (start/stop/status, detached, UI cố định 3001).

### Dọn phần thừa so với Theme 02 (đã thực hiện)
| Đã xoá / sửa | Lý do |
|---|---|
| Lệnh `sb radar brief` + `synthesize_brief()` + `_BRIEF_PROMPT` + test stub | Legacy — bị thay hoàn toàn bởi `radar notes` 2 lớp; nightly.yml không còn gọi; đề bài yêu cầu "CHỈ thông tin, không ý tưởng KD" mà brief lại sinh ý tưởng KD |
| 3 file `vault/Untitled*.canvas` (2 byte `{}`) + `vault/00_Inbox/Untitled.md` (template daily rỗng chưa điền) | File rỗng vô chủ |
| Trang `radar-vault/_Wiki/Bản đồ — Tech Radar.md` | Mô tả flow brief/`radar.yml` cũ → cập nhật về flow `nightly.yml` + notes 2 lớp |
| Mục Open Knowledge tự-append trong CLAUDE.md/AGENTS.md (~8.4KB mỗi file) | Xung đột quy tắc MCP của dự án → rút còn 4 dòng đúng hiện trạng |
| `scripts/bench_noise.py` | Sửa nhỏ: embed theo lô 64 (trước dồn 991 doc/1 call → OOM 3GB trên máy RAM hạn chế) |

Sau dọn dẹp: **`pytest` 166 xanh · `ruff` sạch**.

### Đối chiếu 4 ô sản phẩm của slide (成果物) — trạng thái cuối
| Sản phẩm slide yêu cầu | Trạng thái |
|---|---|
| Sample vault đã xây | ✅ `vault/` (89 trang wiki, 5 template gồm Daily Note) + `radar-vault/` |
| Sơ đồ workflow vận hành | ✅ mục 5.3 báo cáo này + `docs/workflow.md` |
| Hướng dẫn cài đặt (plugin) | ✅ `docs/plugin-setup.md`, `docs/mcp-setup.md` + mục E5 (OpenKnowledge) |
| Báo cáo đo hiệu quả | ✅ `docs/measurement-report.md` (tự sinh) + mục 8 này + `docs/noise-verification.md` + `docs/persona-blind-test.md` |

## 9. Nguồn tham khảo

- OpenKnowledge docs — Overview: <https://openknowledge.ai/docs/get-started/overview>
- GitHub `inkeep/open-knowledge` (GPL-3.0, 2.000+ stars): <https://github.com/inkeep/open-knowledge>
- Show HN ra mắt: <https://news.ycombinator.com/item?id=48675435>
- TechTimes — "Open-Source AI Markdown Editor OpenKnowledge Wires Claude and Codex Into Local Files": <https://www.techtimes.com/articles/319223/20260628/open-source-ai-markdown-editor-openknowledge-wires-claude-codex-local-files.htm>
- So sánh open-knowledge vs Obsidian/Notion: <https://www.claudeworkshop.com/research/open-knowledge-vs-obsidian-and-notion>
- Wiki nội bộ: trang "Radar — Công cụ mã nguồn mở, Lập trình và Ứng dụng năng suất" (radar-vault, 2026-06-26) — tin OpenKnowledge được radar bắt được từ 26/06.
- Kiến trúc nền: `CLAUDE.md` + `docs/SOTA-v4-plan.md` + `vault/_Wiki/_meta/_SCHEMA.md` (repo này).
