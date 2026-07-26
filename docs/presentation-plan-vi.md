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

## 📊 Cấu trúc Slide (10 Slide + Demo)

Trên mỗi slide sẽ có phần **【Kịch bản nói】** = Lời bạn sẽ nói khi chiếu slide.

### Slide 1 — Trang bìa (1 phút)
**Tiêu đề:** "Liên kết tri thức, tăng tốc tư duy — LLM-Wiki Second Brain"

**【Kịch bản nói】**
> Xin giới thiệu hệ thống "Second Brain" mà chúng tôi đã xây dựng trong đợt thực tập.
> Đây là bản thực thi của mô hình LLM-Wiki do Andrej Karpathy đề xuất.
> AI sẽ biên soạn kiến thức **chỉ một lần duy nhất** và duy trì nó dưới dạng mạng lưới Wiki Markdown.

---

### Slide 2 — Đặt vấn đề (2 phút)
**Tiêu đề:** "Đã lưu thông tin, nhưng lúc cần lại tìm không ra"

| RAG truyền thống | LLM-Wiki (Hệ thống này) |
|---|---|
| Tìm kiếm toàn bộ văn bản mỗi lần hỏi | AI tổng hợp **chỉ một lần** → Sau đó tìm kiếm trên Wiki |
| Khối lượng dữ liệu càng tăng, độ chính xác càng giảm | Thông tin trùng lặp được gộp chung → Độ chính xác ổn định |
| Chi phí = Số câu hỏi × Số chunk | Chi phí = Chỉ tốn 1 lần lúc biên soạn ban đầu |

**So sánh thực tế:** Độ chính xác recall@5 = **96%** (LLM-Wiki) vs **35%** (Naive RAG).

**【Kịch bản nói】**
> RAG truyền thống phải lục tìm lại toàn bộ dữ liệu mỗi khi có câu hỏi. Dữ liệu càng nhiều độ chính xác càng giảm.
> Hệ thống này để AI sắp xếp kiến thức chỉ một lần. Với cùng 23 câu hỏi, độ chính xác chênh lệch là 96% so với 35%.

---

### Slide 3 — Kiến trúc (2 phút)
**Tiêu đề:** "Cấu trúc 3 tầng: Raw → Wiki → Index"

**【Kịch bản nói】**
> Hệ thống có 3 tầng. Bên trái là Dữ liệu thô (Người dùng nạp vào). Ở giữa là Wiki do AI biên soạn (459 trang được liên kết).
> Bên phải là bộ máy Tìm kiếm, hoàn toàn chạy offline trên máy tính, không tốn chi phí LLM.

---

### Slide 4 — Công nghệ cốt lõi ①: Biên soạn chính xác (Ingest) (2 phút)
**Tiêu đề:** "Cơ chế đảm bảo chất lượng biên soạn"

**【Kịch bản nói】**
> Khi AI tóm tắt rất hay bỏ quên các con số. Vì vậy chúng tôi chia làm 2 bước "Trích xuất → Biên soạn → Kiểm chứng", tự động nhặt lại các fact bị rớt.
> Việc ghi đè cũng loại bỏ các ý trùng lặp. Link hỏng được lưu vào "Sổ tay lỗi" để AI tự rút kinh nghiệm.

---

### Slide 5 — Công nghệ cốt lõi ②: Quản lý và Truy vấn (MCP) (2 phút)
**Tiêu đề:** "Thao tác tri thức dành cho AI Agent (MCP)"

**【Kịch bản nói】**
> Quá trình cập nhật thông tin cực kỳ an toàn. Việc "viết thêm" và "sửa sai" được phân định rõ.
> Ban đêm, AI sẽ "nằm mơ", tự động kết nối các kiến thức rời rạc. Khi tìm kiếm, AI sẽ đọc và lần theo các đường link như con người.

---

### Slide 6 — Hiệu suất Đa ngôn ngữ (1.5 phút)
**Tiêu đề:** "Hỗ trợ trơn tru Nhật - Anh - Việt"

**【Kịch bản nói】**
> Độ chính xác hit@1 cho Tiếng Nhật là 92.5%, recall@5 là 98%. Tất cả xử lý offline bằng CPU, không phát sinh chi phí.

---

### Slide 7 — Bảng giá & Chi phí (1.5 phút)
**Tiêu đề:** "Không tốn hạ tầng, Không tốn phí duy trì"

**【Kịch bản nói】**
> Chi phí duy trì hàng tháng là . Không dùng Vector DB nặng nề, mọi thứ là file Markdown và code tìm kiếm cục bộ.

---

### Slide 8 — Dữ liệu thực tế (2 phút)
**Tiêu đề:** "Vận hành thực tế với 459 trang (Đo đạc hôm nay)"

**【Kịch bản nói】**
> Hiện tại, kho Wiki cá nhân đang có 459 trang, phân rã từ 66 bài báo gốc (gấp 7 lần).
> 99.3% các trang đều được nối link chéo với nhau. Bot Github tự động thu gom 5700 tin tức mỗi đêm.

---

### Slide 9 — Live Demo (5.5 phút)
**Tiêu đề:** "Thực hành trực tiếp — Web UI + Antigravity + Obsidian"

**【Phụ đề (Mở đầu)】**
> Sau đây là màn hình thực tế trên Web UI, Antigravity IDE và Obsidian.

---

### Slide 10 — Tổng kết & Q&A (2 phút)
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
| 1:00–3:00 | Vấn đề: Tại sao RAG truyền thống đã lỗi thời | #2 |
| 3:00–5:00 | Kiến trúc 3 tầng | #3 |
| 5:00–7:00 | Công nghệ ①: Biên soạn Ingest | #4 |
| 7:00–9:00 | Công nghệ ②: Quản lý MCP & Truy vấn | #5 |
| 9:00–10:30 | Benchmark Đa ngôn ngữ | #6 |
| 10:30–12:00 | Chi phí (/Tháng) | #7 |
| 12:00–14:00 | Thực tế vận hành (459 Trang) | #8 |
| 14:00–19:30 | **Demo không lời** (Web UI + Antigravity + Obsidian) | #9 |
| 19:30–20:00 | Tổng kết & Q&A | #10 |
