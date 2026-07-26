# 🎤 Kế hoạch Thuyết trình — Second Brain (LLM-Wiki)
## 20 phút Demo nội bộ (Hỗ trợ Demo không lời, phụ đề)

> Cập nhật: 2026-07-26 12:40 · Các số liệu lấy từ kết quả thực tế của lệnh sb eval / sb wiki measure (chạy lại hôm nay)
> **Định dạng:** Thuyết trình bằng lời cho phần Slide. Riêng phần Live Demo sẽ không nói mà hiển thị **phụ đề ở góc dưới màn hình**.
> AI cũng ưu tiên trả lời bằng tiếng Nhật/Việt.
> **Tham khảo thiết kế slide:** THEME 02 "Xây dựng Second Brain" (Antigravity + Obsidian)

---

## 🈁 Quy tắc cơ bản cho Live Demo không lời (Quan trọng)

1. **Hiển thị phụ đề liên tục** — Cố định câu thuyết minh tương ứng dưới mỗi slide / thao tác.
2. **Không phát biểu** — Câu chữ trong phụ đề phải ngắn gọn, súc tích để người xem tự đọc hiểu.
3. **AI trả lời theo ngôn ngữ yêu cầu** — Trong kịch bản gõ tiếng Nhật/Việt, AI sẽ tự động phản hồi đúng ngôn ngữ đó.
4. **Thao tác "Làm xong rồi Đợi"** — Click chuột → Hiện phụ đề → Đợi 2-3 giây → Sang bước tiếp theo.
5. **Đưa thẳng số liệu vào Slide** — Viết rõ nguồn và số liệu lên màn hình để không cần giải thích bằng lời.

---

## 📊 Cấu trúc Slide (11 Slide + Demo)

Trên mỗi slide sẽ có phần **【Kịch bản nói】** = Lời bạn sẽ nói khi chiếu slide.

### Slide 1 — Trang bìa (1 phút)
**Tiêu đề:** "Liên kết tri thức, tăng tốc tư duy — LLM-Wiki Second Brain"

**【Kịch bản nói】**
> Xin giới thiệu hệ thống "Second Brain" mà chúng tôi đã xây dựng trong đợt thực tập.
> Đây là bản thực thi của mô hình LLM-Wiki do Andrej Karpathy đề xuất.
> AI sẽ biên soạn kiến thức **chỉ một lần duy nhất** và duy trì nó dưới dạng mạng lưới Wiki Markdown.

---

### Slide 2 — Đặt vấn đề: Giới hạn của RAG truyền thống (1.5 phút)
**Tiêu đề:** "Đã lưu thông tin, nhưng lúc cần lại tìm không ra"

**Vấn đề của RAG truyền thống:**
1. **Tìm kiếm toàn bộ mỗi lần hỏi:** Cắt nát dữ liệu thành hàng nghìn mảnh (chunk) và phải lục tìm lại từ đầu mỗi khi có câu hỏi.
2. **Độ chính xác giảm dần:** Dữ liệu càng tăng, các mảnh thông tin rác (nhiễu) càng dễ lọt vào top tìm kiếm, đẩy thông tin đúng ra ngoài.
3. **Chi phí vận hành cao:** Tốn kém vì mỗi lần hỏi phải gửi toàn bộ các mảnh dữ liệu đó cho LLM đọc lại.

**【Kịch bản nói】**
> Hiện tại, công nghệ RAG truyền thống đang bộc lộ nhiều giới hạn. 
> Việc băm nhỏ dữ liệu và tìm kiếm lại từ đầu khiến cho kho dữ liệu càng lớn, thông tin càng bị nhiễu. Bạn sẽ thấy AI hay trả lời sai hoặc bảo không tìm thấy dữ liệu, đồng thời chi phí vận hành cũng tăng cao do phải xử lý lại thông tin liên tục.

---

### Slide 3 — Giải pháp: LLM-Wiki & Số liệu thực chứng (2 phút)
**Tiêu đề:** "Biên soạn một lần, Tra cứu trọn đời"

**Cách tiếp cận của LLM-Wiki:**
- AI đọc dữ liệu thô **chỉ một lần duy nhất** và tổng hợp thành các trang Wiki có hệ thống.
- Khi tìm kiếm, chỉ tìm trên kho Wiki đã được dọn sạch rác, đảm bảo độ chính xác tuyệt đối.

**Đo lường thực tế trên Golden Set:**
- **Dữ liệu so sánh:** Bộ 23 câu hỏi chuẩn (Golden Set) do con người chốt. Chạy test tự động (0-LLM) để đảm bảo tính khách quan.
- **Đối tượng so sánh:** Naive RAG (Cắt nguyên văn thành các mảnh 500 chữ) vs Hệ thống LLM-Wiki (Tìm kiếm lai Hybrid).
- **Kết quả (recall@8):** LLM-Wiki đạt **96%** vs Naive RAG lẹt đẹt ở **35%**.

**【Kịch bản nói】**
> Để giải quyết vấn đề đó, chúng tôi cho AI đóng vai trò như biên tập viên: đọc và tổng hợp kiến thức thành trang Wiki chỉ một lần duy nhất.
> Chúng tôi đã đo lường thực tế trên bộ 23 câu hỏi chuẩn khắt khe nhất (Golden Set). Kết quả là RAG thông thường chỉ tìm đúng được 35%, trong khi hệ thống LLM-Wiki của chúng tôi vọt lên tới 96% nhờ việc loại bỏ hoàn toàn nhiễu.

---

### Slide 4 — Kiến trúc (2 phút)
**Tiêu đề:** "Cấu trúc 3 tầng: Raw → Wiki → Index"

**【Kịch bản nói】**
> Hệ thống có 3 tầng. Bên trái là Dữ liệu thô (Người dùng nạp vào). Ở giữa là Wiki do AI biên soạn (459 trang được liên kết).
> Bên phải là bộ máy Tìm kiếm, hoàn toàn chạy offline trên máy tính, không tốn chi phí LLM.

---

### Slide 5 — Công nghệ cốt lõi ①: Biên soạn chính xác (Ingest) (2 phút)
**Tiêu đề:** "Cơ chế đảm bảo chất lượng biên soạn"

**【Kịch bản nói】**
> Khi AI tóm tắt rất hay bỏ quên các con số. Vì vậy chúng tôi chia làm 2 bước "Trích xuất → Biên soạn → Kiểm chứng", tự động nhặt lại các fact bị rớt.
> Việc ghi đè cũng loại bỏ các ý trùng lặp. Link hỏng được lưu vào "Sổ tay lỗi" để AI tự rút kinh nghiệm.

---

### Slide 6 — Công nghệ cốt lõi ②: Quản lý và Truy vấn (MCP) (2 phút)
**Tiêu đề:** "Thao tác tri thức dành cho AI Agent (MCP)"

**【Kịch bản nói】**
> Quá trình cập nhật thông tin cực kỳ an toàn. Việc "viết thêm" và "sửa sai" được phân định rõ.
> Ban đêm, AI sẽ "nằm mơ", tự động kết nối các kiến thức rời rạc. Khi tìm kiếm, AI sẽ đọc và lần theo các đường link như con người.

---

### Slide 7 — Hiệu suất Đa ngôn ngữ (1.5 phút)
**Tiêu đề:** "Hỗ trợ trơn tru Nhật - Anh - Việt"

**【Kịch bản nói】**
> Độ chính xác hit@1 cho Tiếng Nhật là 92.5%, recall@5 là 98%. Tất cả xử lý offline bằng CPU, không phát sinh chi phí.

---

### Slide 8 — Bảng giá & Chi phí (1.5 phút)
**Tiêu đề:** "Không tốn hạ tầng, Không tốn phí duy trì"

**【Kịch bản nói】**
> Chi phí duy trì hàng tháng là . Không dùng Vector DB nặng nề, mọi thứ là file Markdown và code tìm kiếm cục bộ.

---

### Slide 9 — Dữ liệu thực tế (2 phút)
**Tiêu đề:** "Vận hành thực tế với 459 trang (Đo đạc hôm nay)"

**【Kịch bản nói】**
> Hiện tại, kho Wiki cá nhân đang có 459 trang, phân rã từ 66 bài báo gốc (gấp 7 lần).
> 99.3% các trang đều được nối link chéo với nhau. Bot Github tự động thu gom 5700 tin tức mỗi đêm.

---

### Slide 10 — Live Demo (5.5 phút)
**Tiêu đề:** "Thực hành trực tiếp — Web UI + Antigravity + Obsidian"

**【Phụ đề (Mở đầu)】**
> Sau đây là màn hình thực tế trên Web UI, Antigravity IDE và Obsidian.

---

### Slide 11 — Tổng kết & Q&A (2 phút)
**Tiêu đề:** "Bài học & Hướng phát triển"

**【Kịch bản nói】**
> Xin tóm tắt lại 3 điểm: Đổi từ "Tìm mỗi lần" sang "Biên soạn một lần" tăng gấp 3 độ chính xác; Không tốn phí máy chủ; Hỗ trợ chung Nhật-Anh-Việt.
> Sau đây xin mời các câu hỏi.

---

## 🖥️ Kịch bản Live Demo Không lời (6 phút)

| # | Thao tác | Prompt đầu vào | 【Phụ đề xuất hiện trên màn hình】 | Thời gian |
|---|---|---|---|---|
| 1 | **Obsidian:** Mở Graph View → Click 1 Node | — | Đây là Graph của Obsidian. 459 trang đang nối link. | 30s |
| 2 | **Web UI:** Mở Tab Graph → Gõ tìm kiếm | Transformer | Tìm kiếm lai trên Web. Nhanh chóng ra kết quả không cần tốn API LLM. | 40s |
| 3 | Web UI: Hỏi bằng tiếng Nhật ở chế độ Nghiên cứu | RAGとLLM-Wikiの違いは何ですか？ | Chế độ Nghiên cứu: AI trả lời chi tiết và đính kèm [Nguồn] gốc. | 50s |
| **4** | **⭐ Web UI: Vào Tab Sổ tay → Ghi lịch trình cá nhân → Lưu** | hôm nay tôi có lịch thuyết trình project với giám đốc HBA vào 13h chiều và ăn tối lúc 17h30 | Viết note lịch trình cá nhân. AI sẽ tự động đồng bộ vào bộ não gốc. | 30s |
| **5** | **⭐ Web UI: Vào Tab Chat hỏi lại xem AI có nhớ không?** | Hôm nay tôi có lịch gì? | Hỏi AI xem lịch hôm nay là gì. Nó sẽ đọc chính xác từ cuốn sổ vừa lưu. | 30s |
| 6 | **Antigravity IDE:** Hỏi câu tương tự qua trình soạn thảo | Hôm nay tôi có lịch gì? | Đổi sang IDE. AI trong code editor cũng nhận chung 1 kiến thức qua chuẩn MCP. | 20s |
| 7 | Antigravity: Hỏi câu mang tính kỹ thuật | LLM-Wikiパターンの利点と... | Câu hỏi kỹ thuật cũng trả lời được. Có trích dẫn đàng hoàng. | 50s |
| 8 | **Radar Vault:** Mở tab Tech-Radar → Hỏi News | 最近のAI技術の動向について... | Hỏi kho tin mà Github Action đi gom hộ mỗi đêm. | 40s |
| 9 | Kiểm tra sức khỏe hệ thống (Lint) | ウィキの品質チェックを実行してください。 | Kiểm tra sức khỏe Wiki. Không có link hỏng, tự động duy trì kho sạch sẽ. | 30s |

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
