---
type: moc
tags: [type/moc, domain/radar]
status: evergreen
updated: "2026-09-19"
---

# Bản đồ — Tech Radar

> **Vault RIÊNG cho Tech-Radar** — tách khỏi vault kiến thức cá nhân (`vault/`). Nơi AI hút tin
> công nghệ/AI mỗi đêm rồi GOM thành **chủ đề 2 lớp: tóm tắt ↔ chi tiết** (CHỈ thông tin).

## Cách hoạt động
- **Đêm:** GitHub Action (`nightly.yml`) chạy `sb radar crawl` (RSS, 0 LLM) → `sb radar enrich`
  (bù nội dung tin ngắn) → `sb radar notes` (Gemini gom chủ đề 2 lớp) → commit.
- Tin thô vào `00_Inbox/` (mỗi ý trong trang chi tiết truy nguồn về note raw gốc bằng wiki-link). **Sản phẩm** là các cặp trang
  **`Radar — <chủ đề>`** (Điểm chính) ↔ **`Radar — <chủ đề> (chi tiết)`** (kho tích luỹ),
  cùng **[[Bảng tin nổi cộm]]** (decay theo tuổi tin).
- **Khái niệm nền:** thuật ngữ/thực thể hay gặp trong tin (AI Agent, NVIDIA, LLM Serving…) có trang
  STUB trỏ sang bộ não cá nhân — danh mục ở **[[Bản đồ — Khái niệm nền]]** (`sb radar concepts`).

## Cấu hình
- Vault này được chọn qua `SB_VAULT_PATH=radar-vault`; workflow `nightly.yml` đã trỏ sẵn.
- Vault kiến thức cá nhân vẫn ở `vault/` — **hai bộ não tách biệt, không lẫn nhau**.
- Muốn thêm/bớt nguồn tin: sửa `DEFAULT_FEEDS` trong `tools/secondbrain/radar/feeds.py` hoặc truyền
  `sb radar crawl --feeds <file>`.
