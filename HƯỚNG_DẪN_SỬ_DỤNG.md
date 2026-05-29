# 🧠 Second Brain — Hướng dẫn cho người mới (không cần biết kỹ thuật)

> Đọc cái này nếu bạn **không rành máy tính** và chỉ muốn dùng được, không muốn học lệnh lằng nhằng.

---

## 1. Nói đơn giản, đây là cái gì?

Hãy tưởng tượng bạn có một **cuốn sổ tay thông minh**:

- Bạn **nói** cho nó nghe điều bạn học/nghĩ/quyết định → nó **tự ghi lại** gọn gàng.
- Lúc cần, bạn **hỏi** nó → nó **tự tìm** lại và trả lời, kèm chỉ rõ "câu này lấy từ ghi chú nào".
- Càng dùng lâu, nó càng **tự nối** các ý tưởng liên quan với nhau, và **tự quên** thứ đã cũ — giống bộ não thật.

Bạn **không cần gõ lệnh gì cả**. Bạn chỉ **trò chuyện bằng tiếng Việt** với một trợ lý AI tên là **Antigravity**. Antigravity lo hết phần còn lại.

```
  BẠN nói chuyện  ──►  Antigravity (trợ lý AI)  ──►  tự lưu vào sổ tay (Obsidian)
  BẠN hỏi         ──►  Antigravity tìm giúp     ──►  trả lời + chỉ nguồn
```

> **Quan trọng:** Bạn chỉ làm việc với 2 ứng dụng: **Antigravity** (để nói chuyện) và **Obsidian** (để xem lại ghi chú). Hết.

---

## 2. Lần đầu cài đặt (làm MỘT lần duy nhất)

> 💡 **Thành thật mà nói:** phần cài đặt này hơi kỹ thuật. Nếu bạn thấy khó, **nhờ một người biết máy tính cài giúp 1 lần** (~20 phút). Cài xong rồi thì dùng cực dễ, không bao giờ phải đụng lại.

Bạn (hoặc người giúp bạn) cần cài 2 thứ chính:

### A. Obsidian — để xem ghi chú
1. Vào trang **https://obsidian.md** → bấm **Download** → cài như cài app bình thường.
2. Mở Obsidian → chọn **"Open folder as vault"** → trỏ tới thư mục `vault` nằm trong dự án này.
3. Xong. Mọi ghi chú sẽ hiện ở đây.

### B. Antigravity — để trò chuyện
1. Cài **Antigravity** (IDE AI của Google) theo hướng dẫn của họ.
2. Mở dự án `Second_Brain` này bằng Antigravity.
3. Antigravity sẽ tự kết nối tới "sổ tay" qua một cầu nối gọi là **MCP server**.

### C. Mấy thứ chạy ngầm (người IT lo giúp)
Người cài giúp bạn cần làm thêm vài bước (chỉ 1 lần):
- Cài **Python** + **uv** (công cụ chạy code).
- Bật **cầu nối MCP** để Antigravity nói chuyện được với sổ tay.
- (Tùy chọn) Cài **Docker + Neo4j** nếu muốn dùng tính năng "hỏi sâu, nối kiến thức".
- (Tùy chọn) Cài **Ollama** làm AI dự phòng khi mạng yếu.

> ✅ **Tin tốt:** Bạn **KHÔNG cần đăng ký, KHÔNG cần mua API key, KHÔNG cần nhập mật khẩu gì cả.** Antigravity tự lo phần AI.

**Mức tối thiểu để bắt đầu:** chỉ cần **Obsidian + Antigravity + cầu nối MCP** là đã ghi và xem được ghi chú. Neo4j/Ollama là nâng cao, thêm sau cũng được.

---

## 3. Dùng hàng ngày — chỉ cần NÓI CHUYỆN

Đây là phần bạn dùng 99% thời gian. Mở **Antigravity** lên và gõ bằng tiếng Việt như nhắn tin cho một người bạn.

### ✍️ Khi muốn LƯU một điều gì đó

Cứ nói tự nhiên, ví dụ:

> *"Lưu vào brain giúp tôi: Hôm nay học được rằng caching giúp web chạy nhanh hơn vì không phải tính lại mỗi lần."*

> *"Ghi lại quyết định: nhóm mình chọn dùng Neo4j thay vì PostgreSQL vì cần truy vấn quan hệ phức tạp."*

> *"Nhớ giùm tôi: anh Minh phụ trách phần thanh toán, deadline 15/6."*

Antigravity sẽ tự tạo một ghi chú gọn gàng, đặt đúng chỗ, và báo cho bạn. **Bạn không cần nghĩ tới định dạng hay thư mục.**

### ❓ Khi muốn HỎI lại

> *"Trong brain tôi có ghi gì về caching không?"*

> *"Tôi từng quyết định gì về database?"*

> *"Tóm tắt những gì tôi biết về AI agents."*

Antigravity tìm trong sổ tay và trả lời, kèm câu *"(lấy từ ghi chú X)"* để bạn kiểm chứng.

### 📎 Khi đang đọc một trang web hay và muốn giữ lại

> *"Lưu trang này vào brain: https://link-bai-viet..."*

Antigravity tự tải nội dung, lọc bỏ phần rác, và lưu phần đáng giá.

> **Mẹo:** Nói càng tự nhiên càng tốt. Không có "câu lệnh đúng/sai". Antigravity hiểu ý bạn.

---

## 4. Dùng thẳng trong Obsidian (KHÔNG cần Antigravity)

**Có chứ!** Nếu bạn thấy Obsidian quen tay hơn, bạn dùng nó một mình vẫn ổn cho phần lớn việc hằng ngày. Sổ tay chẳng qua là các file nằm trong thư mục `vault` — Obsidian mở thẳng được.

### 4.1. Đọc & viết ghi chú
1. Mở **Obsidian**.
2. Ghi chú mới nằm trong thư mục **`00_Inbox`** (hộp thư đến).
3. Tạo ghi chú mới: nhấn `Ctrl+N`. Gõ thoải mái. Lưu: `Ctrl+S`.

Các thư mục sắp theo kiểu **PARA** (không cần nhớ, AI tự xếp khi bạn nhờ):

| Thư mục | Để chứa gì |
|---|---|
| `00_Inbox` | Ghi chú mới, chưa sắp xếp |
| `01_Projects` | Việc đang làm, có hạn chót |
| `02_Areas` | Trách nhiệm dài hạn (sức khỏe, công việc...) |
| `03_Resources` | Tài liệu tham khảo |
| `04_Archives` | Việc đã xong |
| `_Atomic` | Từng khái niệm riêng lẻ |

### 4.2. Viết nhanh bằng mẫu có sẵn (Templater)
Trong Obsidian, mở bảng lệnh (`Ctrl+P`) → gõ *"Templater"* → chọn **Insert template** → chọn mẫu:
- **Daily_Note** — nhật ký ngày
- **Meeting_Note** — biên bản họp
- **Learning_Note** — ghi chú học tập
- **Research_Note** — nghiên cứu
- **System_Design_Note** — thiết kế hệ thống

Mẫu tự điền sẵn khung (ngày, mục lục) để bạn chỉ việc viết nội dung.

### 4.3. Xem ghi chú liên quan — tự động (Smart Connections)
Đây là tính năng **AI chạy thẳng trong Obsidian, không cần internet, không cần Antigravity.**
- Mở một ghi chú → nhìn panel **Smart Connections** ở cạnh phải.
- Nó tự gợi ý những ghi chú có nội dung **gần giống** → bấm để nhảy qua.
- Lần đầu nó cần vài phút "đọc" hết vault, cứ để máy chạy.

### 4.4. Ôn lại kiến thức (Spaced Repetition)
- Mở bảng lệnh (`Ctrl+P`) → *"Spaced Repetition: Review"*.
- Plugin nhắc bạn xem lại những ghi chú lâu chưa đọc, để khỏi quên.

### 4.5. Xem bảng điều khiển (Dataview)
- Mở các ghi chú trong thư mục **`_Meta`** → có sẵn bảng thống kê tự cập nhật (số ghi chú, ghi chú cần ôn, v.v.).

### ⚖️ Làm được gì ở đâu?

| Việc | Trong **Obsidian** | Cần **Antigravity** (hoặc người IT) |
|---|:---:|:---:|
| Viết / đọc / sửa ghi chú | ✅ | ✅ |
| Dùng mẫu (template) | ✅ | — |
| Gợi ý ghi chú liên quan | ✅ (Smart Connections) | ✅ |
| Ôn tập chống quên | ✅ (Spaced Repetition) | ✅ |
| Lưu trang web vào sổ | ❌ | ✅ |
| Hỏi-đáp "thông minh" qua cả kho kiến thức | ❌ | ✅ |
| Tự gắn nhãn / nối / tóm tắt bằng AI | ❌ | ✅ |
| Phát hiện mâu thuẫn, tổng kết tuần | ❌ | ✅ |

> **Kết luận dễ nhớ:** Việc **ghi chép thường ngày** → dùng Obsidian cũng đủ. Khi cần **AI làm việc nặng** (hỏi sâu, nối kiến thức, tóm tắt) → nói với Antigravity.

> 🛠️ *(Nâng cao, cho người IT)* Có thể cài thêm plugin **Shell Commands** trong Obsidian để bấm nút chạy lệnh `sb …` ngay trong Obsidian (vd `sb ask`, `sb tag`). Cách làm trong `CLAUDE.md`.

---

## 5. Mỗi tuần "dọn dẹp" một lần (tùy chọn)

Mỗi cuối tuần, để sổ tay thông minh hơn, bạn chỉ cần nói với Antigravity:

> *"Dọn dẹp và kết nối lại kiến thức trong brain giúp tôi."*
> → Antigravity nối các ghi chú liên quan, gắn nhãn, sắp xếp.

> *"Tuần này tôi học được gì? Cho tôi một bản tóm tắt."*
> → Antigravity viết một đoạn tổng kết tuần.

> *"Có ghi chú nào mâu thuẫn nhau không?"*
> → Antigravity chỉ ra những chỗ bạn ghi trái ngược (ví dụ tuần trước nói A, tuần này nói ngược lại).

> *"Có gì tôi nên ôn lại không?"*
> → Antigravity nhắc những ghi chú lâu rồi chưa xem lại.

Nếu lười, **bỏ qua cũng không sao** — sổ tay vẫn hoạt động bình thường.

---

## 6. Khi gặp trục trặc (hỏi đáp nhanh)

**❓ Tôi nói chuyện mà Antigravity không lưu được / báo lỗi kết nối?**
→ Cầu nối MCP có thể chưa chạy. Nhờ người IT bật lại, hoặc khởi động lại Antigravity. (Người IT: chạy lại MCP server bằng lệnh `uv run python -m secondbrain.mcp_server` ở thư mục dự án.)

**❓ Hỏi mà nó nói "không tìm thấy trong Knowledge Graph"?**
→ Bình thường nếu sổ tay còn ít ghi chú, hoặc chưa "kết nối kiến thức". Bảo Antigravity: *"Kết nối lại kiến thức trong brain"* rồi hỏi lại.

**❓ AI trả lời chậm hoặc báo hết lượt (rate limit)?**
→ Chờ vài phút rồi thử lại. Nếu có cài Ollama (AI chạy ngầm trong máy), hệ thống tự chuyển sang nó.

**❓ Tôi không thấy ghi chú mới trong Obsidian?**
→ Kiểm tra thư mục `00_Inbox`. Nếu vẫn không có, bấm vào Obsidian rồi nhấn `Ctrl+R` để làm mới.

**❓ Tôi lỡ xóa/sửa nhầm ghi chú?**
→ Ghi chú là file thường trong thư mục `vault`. Nếu dự án có bật **Obsidian Git** thì có thể khôi phục bản cũ. Hỏi người IT.

---

## 7. Bảng "câu nói mẫu" để bạn copy

Cứ chép mấy câu này vào Antigravity rồi sửa cho hợp việc của bạn:

| Bạn muốn | Nói với Antigravity |
|---|---|
| Lưu một ý | *"Lưu vào brain: ……"* |
| Lưu một quyết định | *"Ghi lại quyết định: …… vì ……"* |
| Lưu trang web | *"Lưu trang này vào brain: <link>"* |
| Hỏi lại | *"Trong brain có gì về …… không?"* |
| Tóm tắt chủ đề | *"Tóm tắt những gì tôi biết về ……"* |
| Dọn dẹp tuần | *"Dọn dẹp và kết nối lại kiến thức giúp tôi"* |
| Tổng kết tuần | *"Tuần này tôi học được gì?"* |
| Tìm mâu thuẫn | *"Có ghi chú nào mâu thuẫn nhau không?"* |
| Nhắc ôn tập | *"Có gì tôi nên ôn lại không?"* |

---

## 8. Ba quy tắc vàng để xài lâu dài

1. **Cứ ghi thoải mái, đừng cầu toàn.** Ném ý vào Inbox trước, AI sắp xếp sau.
2. **Đừng lưu thông tin nhạy cảm** (mật khẩu, số tài khoản, thông tin cá nhân người khác) vào sổ tay. Sổ tay này không phải két sắt.
3. **Thỉnh thoảng nhờ AI "dọn dẹp"** để kiến thức được nối với nhau và thứ cũ tự mờ đi.

---

> 🧠 **Tóm lại trong 1 câu:** Mở Antigravity, nói chuyện bằng tiếng Việt như nhắn tin — muốn lưu thì bảo "lưu giúp tôi", muốn nhớ lại thì bảo "tìm giúp tôi". Vậy thôi!

*Phần dành cho người IT (lệnh `sb …`, build graph, đo lường, cấu hình) nằm trong `CLAUDE.md` và `README.md`.*
