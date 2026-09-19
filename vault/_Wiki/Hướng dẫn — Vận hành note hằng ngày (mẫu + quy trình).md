---
aliases:
- Vận hành note hằng ngày
- Daily note operation
- Mẫu note
- Templates
source_count: 0
status: draft
tags:
- type/moc
- project/guide
type: moc
updated: 2026-07-23
---

# Hướng dẫn — Vận hành note hằng ngày (mẫu + quy trình)

> Cách **ghi note mỗi ngày** rồi để nó chảy vào "bộ não thứ hai" — không để kiến thức trôi mất.
> Mẫu nằm ở [`vault/_Templates/`], quy trình biến note thô → wiki tích luỹ. Đọc kèm
> [[Bản đồ — Vòng đời tri thức (trùng, nhiễu, cũ, cập nhật, tách)]].

## 1. Cấu trúc thư mục & quy tắc đặt tên

| Thư mục | Chứa gì | Ai sửa |
|---|---|---|
| `00_Inbox/` | Nguồn thô: web/commit/rss/họp/file + tin Radar crawl | người thả vào; **LLM chỉ đọc** |
| `_Templates/` | 7 mẫu: Ghi nhanh · Hôm nay · Ý tưởng · Việc · Họp · Học · Nghiên cứu | người dùng khi tạo note mới |
| `Daily/` `Notes/` | Note thô tạo từ web (Daily=1/ngày; Notes=còn lại) | người (web chỉ ghi ở đây) |
| `_Wiki/` | Trang concept/entity + `index.md` + `log.md` (kiến thức đã biên dịch) | **LLM sở hữu** |
| PARA (`10_Projects`…) | Note theo dự án/lĩnh vực (tuỳ chọn) | người |

**Đặt tên:** note thô theo ngày `YYYY-MM-DD_<loại>_<tựa-ngắn>` (crawl tự theo quy tắc này); trang wiki
đặt **tên ngôn ngữ tự nhiên** ("[[Transformer (deep learning)]]"), KHÔNG trùng slug note thô.

## 2. Bốn mẫu — dùng khi nào

| Mẫu | Khi nào | Điểm nhấn |
|---|---|---|
| **Ghi chú nhanh (Basic)** | Cần ghi 1 ý tức thì | Tối giản — 1 tiêu đề + chỗ viết tự do |
| **Ghi chú hàng ngày (Daily)** | Mỗi ngày, mở đầu tiên | Bắt MỌI thứ vào "Ghi nhanh" trước, sắp xếp sau |
| **Ý tưởng (Idea)** | Loé ra 1 ý | Ý + vì sao + bước tiếp; `status: seed` ấp tiếp |
| **Việc cần làm (Task)** | Gom việc | Checklist `- [ ]` + bối cảnh |
| **Họp (Meeting)** | Trước/trong cuộc họp | Quyết định + Action item (@người, hạn) |
| **Học tập (Study)** | Đọc bài/xem khoá | Tóm tắt **bằng lời của mình** + 1 câu rút gọn |
| **Nghiên cứu (Research)** | Đào 1 câu hỏi qua nhiều nguồn | Bảng nguồn×độ-tin + mâu thuẫn/khoảng trống |

> [[Obsidian (software)|Obsidian]]: cài core plugin **Templates**, trỏ thư mục `_Templates`, gán phím tắt chèn. Placeholder
> `{{date}}` `{{time}}` `{{title}}` tự điền.
>
> **Tạo ngay trên web** (không cần [[Obsidian (software)|Obsidian]]): bấm **＋ Tạo mới** ở **sidebar trái** (hoặc **＋ Thêm** ở
> thanh trên) → chọn 1 trong 7 loại (*Ghi chú nhanh · Hôm nay · Ý tưởng · Việc · Họp · Học · Nghiên
> cứu*) → note sinh từ mẫu (Daily → `Daily/YYYY-MM-DD.md`, còn lại → `Notes/…`, KHÔNG đè nhau), sửa +
> **Lưu** ngay trong modal hoặc mở tiếp trong [[Obsidian (software)|Obsidian]]. Cùng chỗ có **Thêm nguồn** (file/link). Web chỉ
> ghi trong `Daily/` + `Notes/` (không đụng `_Wiki`/`00_Inbox`).

## 3. Vòng đời: từ note thô → bộ não (biên dịch 1 lần, tra lại mãi)

```
Daily/Họp/Học/Nghiên cứu  →  ý đáng giữ  →  wiki ingest / save_learning  →  Trang wiki tích luỹ
      (bắt nhanh)              (chắt lọc)        (LLM tổng hợp + nối chéo)       (hỏi lại bất cứ lúc nào)
```

- **Bắt (capture):** ghi vào Daily hoặc dùng `sb capture url|file|meeting` → `00_Inbox`.
- **Chắt lọc:** cuối ngày lướt "Ghi nhanh" — ý nào tra-cứu-lại-sau thì đẩy vào bộ não.
- **Biên dịch:** `sb wiki ingest <note>` (hoặc MCP `wiki_ingest`, hoặc nút **Thêm nguồn** trên web) →
  LLM tổng hợp vào trang concept, **không chép**, gắn cờ ⚠️ nếu mâu thuẫn claim cũ.
- **Dùng:** hỏi qua **tab Trò chuyện** — có **chế độ** theo việc (💬 Trò chuyện · 📚 Học · 🔬 Nghiên
  cứu · 🗺️ Kế hoạch) định hình câu trả lời; **bấm liên kết wiki** trong câu trả lời để **xem nhanh**
  trang bên phải (peek, không rời chat); nút **💾 Lưu** dồn phát hiện hay vào note gom theo ngày
  (`Notes/YYYY-MM-DD Nghiên cứu.md`…). Hoặc `sb wiki ask` ở CLI.

## 4. Vận hành Daily Note (thói quen 2 phút)

1. **Sáng:** mở Daily, điền "🎯 Hôm nay tập trung".
2. **Trong ngày:** mọi ý/việc → "📝 Ghi nhanh" (đừng phân loại vội — bắt cho nhanh).
3. **Tối (2 phút):** lướt Ghi nhanh → ý giữ lâu dài đẩy vào bộ não (`save_learning`/`ingest`); việc dở
   kéo sang "↪️ Chuyển tiếp ngày mai".
4. **Hàng tuần:** `sb wiki lint` (dọn orphan/broken) + `sb wiki dream` (gợi ý liên kết bị bỏ lỡ).

## 5. Đồng bộ, sao lưu, bảo mật

- **Sao lưu/đồng bộ:** vault là thư mục Git → commit định kỳ (hoặc `scripts/backup.ps1`) = phiên bản +
  đồng bộ nhiều máy. Nhẹ, không khoá nhà cung cấp.
- **Bảo mật:** note nhạy cảm KHÔNG gửi cloud LLM (`is_sensitive_note` quét secret/PII tự chặn; route
  `task=privacy` chạy model local). ⛔ Không commit `.env`/API key.
- **Thông tin lỗi thời:** bộ não tự **decay → archive** tin cũ (xem [[Bản đồ — Vòng đời tri thức (trùng, nhiễu, cũ, cập nhật, tách)|Vòng đời tri thức]]).

## Liên quan
- [[Bản đồ — Vòng đời tri thức (trùng, nhiễu, cũ, cập nhật, tách)]] · [[Bản đồ — Thuật toán & Kỹ thuật (toàn bộ)]]
- [[Hướng dẫn — Lệnh & MCP tools]]