# 🎤 Kịch bản Thuyết trình (Speech Script)

Tài liệu này chỉ chứa phần lời nói (script) để bạn cầm đọc lúc thuyết trình (lược bỏ hết bảng biểu, cấu trúc slide).

## Slide 1 — Trang bìa (1 phút)

### 🇻🇳 Tiếng Việt

Xin giới thiệu hệ thống "Second Brain" mà chúng tôi đã xây dựng trong đợt thực tập.
Đây là bản thực thi của mô hình LLM-Wiki do Andrej Karpathy đề xuất.
AI sẽ biên soạn kiến thức **chỉ một lần duy nhất** và duy trì nó dưới dạng mạng lưới Wiki Markdown.

---

## Slide 2 — Đặt vấn đề: Giới hạn của RAG truyền thống (1.5 phút)

### 🇻🇳 Tiếng Việt

Hiện tại, công nghệ RAG truyền thống đang bộc lộ nhiều giới hạn. 
Việc băm nhỏ dữ liệu và tìm kiếm lại từ đầu khiến cho kho dữ liệu càng lớn, thông tin càng bị nhiễu. Bạn sẽ thấy AI hay trả lời sai hoặc bảo không tìm thấy dữ liệu.
Ngoài ra, việc xử lý đi xử lý lại dữ liệu tốn rất nhiều chi phí.

---

## Slide 3 — Giải pháp: LLM-Wiki & Số liệu thực chứng (2 phút)

### 🇻🇳 Tiếng Việt

Để giải quyết vấn đề đó, chúng tôi cho AI đóng vai trò như biên tập viên: đọc và tổng hợp kiến thức thành trang Wiki chỉ một lần duy nhất.
Khi chúng tôi chạy thử nghiệm nghiêm ngặt trên bộ 23 câu hỏi chuẩn (Golden Set) do con người tạo ra, kết quả rất rõ ràng:
RAG thông thường chỉ tìm đúng được 35%, trong khi hệ thống của chúng tôi đạt độ chính xác lên tới 96%.

---

## Slide 4 — Kiến trúc (2 phút)

### 🇻🇳 Tiếng Việt

Cấu trúc hệ thống có 3 tầng. Bên trái là Dữ liệu thô (do con người nhập, AI không được sửa).
Ở giữa là tầng Wiki do AI biên soạn. 459 trang được liên kết chặt chẽ với nhau.
Bên phải là bộ máy Tìm kiếm. Bộ máy này hoàn toàn chạy offline ở Local, không cần gọi LLM nên không tốn chi phí.

---

## Slide 5 — Công nghệ cốt lõi ①: Biên soạn chính xác (Ingest) (2 phút)

### 🇻🇳 Tiếng Việt

Nhược điểm của AI là khi tóm tắt rất hay bỏ quên các con số và công thức.
Vì vậy chúng tôi áp dụng 2 bước "Trích xuất → Biên soạn → Kiểm chứng", những fact bị rớt sẽ được tự động nhặt lại.
Cơ chế ghi đè thông minh giúp chống phình to trang Wiki.
Những link bị hỏng sẽ được ghi vào "Sổ tay lỗi" để AI tự sửa chữa cho lần sau.
Đặc biệt, hệ thống sẽ tự động điều chỉnh chiều sâu của câu trả lời dựa theo độ phức tạp của câu hỏi.

---

## Slide 6 — Công nghệ cốt lõi ②: Quản lý và Truy vấn (MCP) (2 phút)

### 🇻🇳 Tiếng Việt

Việc cập nhật thông tin cũng được thực hiện cực kỳ an toàn. Hệ thống phân biệt rõ giữa "viết thêm" và "sửa sai", nếu có thông tin mâu thuẫn sẽ đưa ra cảnh báo.
Vào ban đêm, AI sẽ "nằm mơ", tự động tìm và kết nối các kiến thức rời rạc lại với nhau.
Khi tìm kiếm, AI sẽ đọc trang Wiki giống hệt cách chúng ta đọc Wikipedia, lần theo các link để có cái nhìn sâu sắc nhất.

---

## Slide 7 — Hiệu suất Đa ngôn ngữ (1.5 phút)

### 🇻🇳 Tiếng Việt

Chúng tôi đã đo lường hiệu suất trên các tập dữ liệu công khai.
Đối với Tiếng Nhật (JSQuAD), độ chính xác hit@1 là **92.5%**, và recall@5 là **98%**.
Mọi thứ đều được chạy offline trên CPU nên không tốn chi phí.

⚠️ Chú thích Nguồn (Chỉ hiển thị, không đọc):
- EN Hotpot hybrid: `docs/eval/bench-embeddinggemma.md` (87.0 / 80.8 / 0.920)
- JA JSQuAD hybrid: Cùng file trên (92.5 / 98.0 / 0.947)
- VI XQuAD hybrid: `docs/eval/bench-public.md`
- Reranker: `docs/eval/bench-rerank-hotpot.md`

---

## Slide 8 — Bảng giá & Chi phí (1.5 phút)

### 🇻🇳 Tiếng Việt

RAG thông thường không tốn tiền LLM lúc nạp dữ liệu. Nhưng mỗi lần có người hỏi, hệ thống phải nhét khoảng 9.000 token thô vào LLM để đọc lại, khiến chi phí tra cứu nở ra chóng mặt nếu có nhiều lượt truy vấn.
LLM-Wiki thì ngược lại. Hệ thống chấp nhận "đầu tư" một khoản tiền KHÁ LỚN lúc đầu. Thực tế đo lường trong vault, việc bắt LLM biên dịch 880.000 token thô thành hệ thống Wiki tiêu tốn từ 2.6 đến 13 USD. 
Đổi lại, luồng tra câu hỏi về sau trở nên cực kỳ nhẹ. Bước tìm kiếm chạy bằng thuật toán nội bộ với giá 0 đồng, và LLM chỉ việc đọc lại 1 trang Wiki ngắn gọn (500 token). Qua đó, hệ thống tiết kiệm đến hơn 90% chi phí token mỗi lần hỏi, đồng thời không tốn 1 đồng nào duy trì máy chủ hàng tháng.

---

## Slide 9 — Dữ liệu thực tế (2 phút)

### 🇻🇳 Tiếng Việt

Hiện tại, kho Wiki cá nhân đang chứa 459 trang. Kiến thức được hệ thống hóa và phân rã từ 66 bản thảo gốc, tăng gấp 7 lần.
99.3% các trang được liên kết chéo với nhau, không hề có link hỏng.
Ngoài ra, một hệ thống Github Action đang tự động chạy mỗi đêm, thu thập 5700 bản tin AI và tự động biên soạn thành 519 trang Wiki.

⚠️ Độ trễ tìm kiếm hiện tại đối với 459 trang chạy hoàn toàn bằng CPU đang vượt mức 1 giây. Việc mở rộng quy mô (Sharding) sẽ là mục tiêu tiếp theo cần được chia sẻ trung thực.

---

## Slide 11 — Tổng kết & Q&A (2 phút)

### 🇻🇳 Tiếng Việt

Tóm lại, chúng ta có 3 điểm chính.
① Độ chính xác tăng gấp 3 nhờ đổi từ "Tìm mỗi lần" sang "Biên soạn một lần".
② Vận hành không cần máy chủ chuyên dụng, chi phí $0.
③ Hỗ trợ đồng thời Nhật-Anh-Việt.
Các giới hạn cũng đã được chúng tôi liệt kê trung thực. Sau đây tôi xin phép trả lời các câu hỏi.

---

