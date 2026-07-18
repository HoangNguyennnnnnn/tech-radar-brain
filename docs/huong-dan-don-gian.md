# 🧠 Bộ Não Thứ Hai — Hướng dẫn dễ hiểu nhất

> Dành cho người **không rành kỹ thuật**. Đọc 5 phút là dùng được.
> Muốn chi tiết hơn thì xem [huong-dan-tong-quan.md](huong-dan-tong-quan.md).

---

## 1. Đây là cái gì? (một câu)

Một **cuốn Wikipedia của riêng bạn**, do **AI tự viết và tự cập nhật**.

Bạn thả tài liệu (bài báo, link, ghi chú họp…) vào một chỗ. AI đọc hết, **tóm tắt lại
thành từng trang gọn gàng, tự nối các trang liên quan với nhau**. Sau này bạn chỉ cần
**hỏi**, AI trả lời dựa trên cuốn wiki đó — kèm **trích nguồn** để bạn tin được.

> **Khác với Google/ChatGPT thường:** thay vì mỗi lần hỏi lại đi lục lại đống tài liệu
> từ đầu, hệ này **"học một lần, dùng mãi"** — kiến thức đã được gói sẵn thành trang.

---

## 2. Nó chạy thế nào? (3 bước)

```mermaid
flowchart LR
    A["📥 Bạn THẢ nguồn<br/>(link, file, ghi chú)"] --> B["🤖 AI ĐỌC &<br/>viết thành trang wiki<br/>+ tự nối trang"]
    B --> C["💬 Bạn HỎI<br/>AI trả lời + trích nguồn"]
    C -.->|"lưu câu trả lời hay"| B
```

| Bước | Bạn làm gì | Hệ thống làm gì |
|---|---|---|
| **1. Thả nguồn** | Bỏ tài liệu vào thư mục `00_Inbox` (hoặc bảo AI "lưu cái này") | Giữ nguyên bản gốc, không sửa |
| **2. Biên dịch** | (không cần làm gì) | AI tóm tắt → 1 trang wiki, tự gắn link `[[trang liên quan]]` |
| **3. Hỏi** | Hỏi AI như hỏi người trợ lý | Tra trong wiki → trả lời + nói rõ lấy từ trang nào |

**Ba thư mục cần biết:**
- `00_Inbox/` — nơi bạn **thả nguồn thô**. (Của bạn, AI chỉ đọc.)
- `_Wiki/` — **cuốn não** AI viết. (AI lo hết.)
- Còn lại là cấu hình, bạn không cần đụng.

---

## 3. Nó có thật sự tốt không? (kết quả đã đo)

Đã kiểm chứng bằng số, **chạy lại cho ra cùng kết quả** (không phải quảng cáo):

| Câu hỏi | Kết quả | Nghĩa là |
|---|---|---|
| Tìm đúng thông tin không? | **Wiki 80% vs cách thường 20%** | Hỏi 10 câu, wiki trả đúng ~8, cách cũ chỉ ~2 |
| Càng nhiều tài liệu có chậm không? | **Wiki không chậm thêm** | Cách cũ: kho gấp 8 lần → chậm gấp 8. Wiki vẫn nhanh |
| Tài liệu trùng lặp có làm rối không? | **Wiki miễn nhiễm** | Cách cũ bị nhiễu tụt điểm; wiki đã gộp trùng lúc viết |
| Kiến thức có được dùng lại? | **98.9% trang được nối** | Gần như mọi trang đều liên kết, không bị "mồ côi" |

📄 Xem đầy đủ: [eval/report.md](eval/report.md) (so sánh 7 góc độ) · [measurement-report.md](measurement-report.md) (sức khoẻ wiki).

---

## 4. Cài đặt (chỉ làm 1 LẦN)

1. Tải mã nguồn về máy (nút **Code → Download ZIP** trên GitHub, giải nén).
2. Vào thư mục vừa giải nén, **double-click `CAI-DAT.bat`** (nằm ngay gốc thư mục).
   *(Đừng bấm file `.ps1` — Windows sẽ mở nó bằng Notepad chứ không chạy.)*
3. Làm theo wizard: chọn AI (Gemini **miễn phí** hay bỏ qua), dán key nếu có. Nó tự cài mọi thứ — kể cả **Obsidian** (xem bản đồ kiến thức) và **Claude Desktop** (chat với bộ não) nếu bạn gật đầu — + tạo shortcut **🧠 Bộ Não**.

> Chỉ đúng 1 việc tay này. Xong là dùng được mãi.

---

## 5. Cách dùng — 2 app quen thuộc, wizard đã cài sẵn

### 💬 Nói chuyện với AI — Claude Desktop (cách chính)
Wizard đã cài + kết nối **Claude Desktop** với bộ não. Mở Claude lên, nói chuyện bình thường:

- *"Lưu link này vào bộ não: https://…"* → AI tự đọc & viết thành trang wiki
- *"Trong bộ não có gì về A-MEM?"* → trả lời kèm 📎 nguồn từng ý
- *"Tổng hợp tin AI tuần này"* → bản tin theo mẫu, trích nguồn

Không cần nhớ lệnh gì — AI tự biết lúc nào tra bộ não, lúc nào lưu.

### 🗺️ Xem bản đồ kiến thức — Obsidian
Wizard đã cài **Obsidian** + mở sẵn bộ não. Bật **Graph view** (góc trái) → thấy mọi trang
kiến thức nối nhau thành mạng; bấm chấm nào đọc trang đó. Xem thêm [plugin-setup.md](plugin-setup.md).

### 🧠 Không muốn cài gì thêm? — Control Panel (dự phòng)
Double-click shortcut **🧠 Bộ Não** → bảng điều khiển trong trình duyệt, **3 nút**:

| Nút | Làm gì |
|---|---|
| **➕ Thêm nguồn** | Dán link, hoặc **kéo-thả file** (pdf/word/excel/ppt) → AI tự đọc & viết vào bộ não |
| **💬 Hỏi** | Gõ câu hỏi → trả lời kèm 📎 nguồn. Tick "câu khó" cho câu đa-bước |
| **📚 Xem** | Danh sách trang bộ não đã học + nút **💾 Sao lưu** |

Cả 3 cách đọc/ghi CÙNG một bộ não — dùng cách nào cũng được, đổi qua lại thoải mái.

---

## 6. An toàn & sao lưu

- **Sao lưu:** bấm nút **💾 Sao lưu** trong Control Panel (hoặc để máy tự sao lưu mỗi đêm). Chi tiết: [backup-sync.md](backup-sync.md).
- **Bí mật:** đừng thả mật khẩu/API key vào bộ não. Ghi chú nhạy cảm để thư mục `secret/` — AI không gửi lên mạng. Xem [SECURITY_POLICY.md](SECURITY_POLICY.md).

---

## 7. Gặp trục trặc?

| Triệu chứng | Cách xử lý |
|---|---|
| Bấm shortcut không mở gì | Đợi 5–10 giây (lần đầu tải model chậm), hoặc mở lại `http://127.0.0.1:8765` |
| Lỡ bấm shortcut 2 lần | Không sao — nó tự nhận ra đang chạy, chỉ mở lại trang |
| Hỏi mà không có câu trả lời | Chưa cấu hình AI → chạy lại `CAI-DAT.bat` chọn Gemini free |
| AI (Claude/Cursor) không tra được | Khởi động lại app đó (kết nối MCP cần load lại) |

---

> **Tóm lại:** cài 1 lần (double-click `CAI-DAT.bat`) → mỗi ngày **chat với Claude Desktop**
> ("trong bộ não có gì về X?") hoặc mở **Obsidian** xem bản đồ; không thích cài app thì bấm
> shortcut **🧠 Bộ Não** dùng 3 nút. Không terminal, không lệnh. Kiến thức càng dùng càng "lãi". 🎯
