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

## 4. Cách dùng ĐƠN GIẢN NHẤT

### 🟢 Cách dễ nhất: chỉ cần NÓI CHUYỆN với AI

Bạn dùng **Claude** hoặc **Antigravity** (đã kết nối sẵn với bộ não). Cứ nói tự nhiên:

| Bạn muốn | Chỉ cần gõ cho AI |
|---|---|
| Hỏi kiến thức đã có | *"Trong bộ não của tôi, A-MEM là gì?"* |
| Xem gần đây có gì mới | *"Gần đây công nghệ AI có gì mới?"* |
| Thêm 1 bài báo/link vào não | *"Lưu link này vào vault: <dán link>"* |
| Lưu điều vừa học | *"Lưu kiến thức này vào bộ não giúp tôi"* |

AI sẽ **tự tra bộ não trước**, trả lời kèm *"(Từ wiki: tên trang)"*. Bạn không cần nhớ lệnh gì.

### 🟡 Muốn ĐỌC bằng mắt: mở Obsidian

1. Cài **Obsidian** (miễn phí) → mở thư mục `vault/`.
2. Xem các trang trong `_Wiki/`, bấm vào link `[[...]]` để nhảy trang.
3. Bật **Graph view** (biểu tượng vòng tròn) để thấy bản đồ kiến thức nối nhau.

> Xem [plugin-setup.md](plugin-setup.md) để cài vài plugin cho đẹp (không bắt buộc).

### 🟠 Nếu muốn gõ lệnh (tùy chọn) — chỉ cần nhớ 3 lệnh

```bash
uv run sb wiki ask "câu hỏi của bạn"     # Hỏi, AI trả lời theo mẫu báo cáo + trích nguồn
uv run sb capture url <link>             # Thả 1 link vào Inbox
uv run sb wiki ingest <tên-nguồn>        # Bảo AI biến nguồn đó thành trang wiki
```

---

## 5. Giữ an toàn & sao lưu (làm 1 lần)

- **Sao lưu:** chạy `powershell -File scripts/backup.ps1` cuối ngày → tự lưu lên git.
  Chi tiết: [backup-sync.md](backup-sync.md).
- **Bí mật:** đừng thả mật khẩu/API key vào vault. Ghi chú nhạy cảm để trong thư mục
  `secret/` — AI sẽ không gửi lên mạng. Xem [SECURITY_POLICY.md](SECURITY_POLICY.md).

---

## 6. Gặp trục trặc?

| Triệu chứng | Cách xử lý |
|---|---|
| AI không tự tra bộ não | Khởi động lại Claude/Antigravity (kết nối MCP cần load lại) |
| Không thấy trang mới trong Obsidian | Bấm nút refresh, hoặc chạy `uv run sb wiki index` |
| Muốn kiểm tra wiki có lỗi gì | `uv run sb wiki lint` (báo link hỏng, trang cô lập…) |

---

> **Tóm lại:** thả nguồn → AI viết wiki → bạn hỏi. Chỉ cần **nói chuyện với AI** là dùng
> được; Obsidian để đọc; lệnh terminal chỉ khi muốn. Kiến thức càng dùng càng "lãi". 🎯
