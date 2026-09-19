# Lưu bài web vào bộ não bằng Obsidian Web Clipper

Đọc bài hay trên trình duyệt → bấm 1 phím → bài vào **`00_Inbox/`** của bộ não, đúng định dạng,
sẵn sàng để AI tổng hợp thành trang wiki. Không cần copy-paste, không cần gõ lệnh.

## Cài một lần (5 phút)

1. **Cài tiện ích** cho Edge:
   [Obsidian Web Clipper](https://microsoftedge.microsoft.com/addons/detail/obsidian-web-clipper/eigdjhmgnaaeaonimdklocfekkaanfme)
   (Chrome / Firefox / Safari cũng có bản cùng tên).
2. **Mở Obsidian** với thư mục `vault/` ít nhất một lần (`uv run sb setup` hoặc `CAI-DAT.bat` đã
   làm sẵn). Tiện ích gửi bài qua Obsidian nên Obsidian phải được cài.
3. Mở **cài đặt của tiện ích** (chuột phải biểu tượng → *Options*):
   - **General → Vaults:** thêm tên vault là `vault` (đúng tên thư mục).
   - **Templates → Import:** chọn file [`docs/web-clipper/second-brain.json`](web-clipper/second-brain.json).
   - **Kéo template "Second Brain → 00_Inbox" lên ĐẦU danh sách** — template đầu tiên là mặc định.

## Dùng hằng ngày

| Việc | Cách |
|---|---|
| Lưu cả bài | `Ctrl+Shift+O` (mở khung clip) → **Add to Obsidian** |
| Lưu nhanh, không mở khung | `Alt+Shift+O` |
| Chỉ lưu một đoạn | bôi đen đoạn đó rồi clip — chỉ phần chọn được lưu |

Bài được lưu thành `00_Inbox/<ngày>_<tiêu đề>.md` với đủ thông tin bộ não cần: `type: web-clip`,
`created`, `tags`, `status: draft`, `confidence: low`, `source` (link gốc), tác giả, ngày đăng, mô tả.
Tên file có **ngày ở đầu** nên không bao giờ trùng tên một trang wiki.

## Sau khi clip — biến bài thành kiến thức

Bài thô chỉ là nguyên liệu (không bị sửa). Để AI tổng hợp thành trang wiki liên kết chéo, chọn 1:

- **Web** (`localhost:8765`) → tab **Nạp wiki** → bài mới clip hiện ở đầu danh sách → bấm nạp.
- **Nói với AI** (Claude Desktop / Claude Code / Antigravity): *"nạp các bài mới clip vào não"*.
- **Lệnh:** `uv run sb wiki sync` (nạp mọi nguồn chưa nạp; nguồn đã nạp tự bỏ qua, không tốn token).

## Chưa import template vẫn dùng được

Template gốc của tiện ích lưu vào thư mục **`Clippings/`** (không có `status`/`confidence`). Bộ não
vẫn nhận: `sb validate` coi là hợp lệ (chỉ cần `created` + `source`), tab **Nạp wiki** và
`sb wiki sync` đều đọc cả `Clippings/`. Import template chỉ để note gọn gàng, đồng nhất hơn.

## Riêng tư

Bài có chứa khoá/mật khẩu THẬT (không phải chữ mẫu kiểu `your-api-key`) bị tự động loại khỏi mọi
lần gửi lên AI trên mây — xem [SECURITY_POLICY.md](SECURITY_POLICY.md).
