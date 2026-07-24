---
aliases:
- Obsidian
source_count: 3
sources:
- '[[Obsidian_software|Wikipedia: Obsidian (software)]]'
- 00_Inbox\Obsidian_software.md
- '[[2026-07-24_How_to_Build_Karpathys_LLM_Wiki_The_Comp|2026-07-24 How to Build Karpathys
  LLM Wiki The Comp]]'
status: review
summary: Ứng dụng PKM cá nhân chạy trên file Markdown, miễn phí cá nhân, mạnh về wiki-link
  + graph view.
tags:
- type/concept
- domain/pkm
type: concept
updated: '2026-07-24'
---

**Obsidian** là ứng dụng [[Personal Knowledge Management|knowledge base]] cá nhân và ghi chú cục bộ (offline-first) chạy trên nền tảng **file Markdown** tiêu chuẩn. 

- **Loại:** Thực thể (Entity)
- **Bí danh (Aliases):** Obsidian App, Obsidian Vault
- **Bản quyền:** Miễn phí cho sử dụng cá nhân và thương mại (chỉ tính phí các dịch vụ cloud đồng bộ/early-access).
- **Nền tảng:** Hỗ trợ Desktop (macOS, Windows, Linux) và Mobile. **Không có bản web**.
- **Đặc trưng dữ liệu:** Không khóa dữ liệu (no lock-in). Một "Vault" thực chất là một thư mục chứa các file `.md` thông thường trên máy cục bộ.
- **Hệ sinh thái:** Hỗ trợ Canvas, hơn 1000+ community plugins, được sử dụng rộng rãi cho [[Personal Knowledge Management|PKM]] và [[Zettelkasten]].

## Vai trò trong dự án
Obsidian đóng vai trò là **giao diện chính (frontend)** lý tưởng để cấu hình thư mục `wiki/` thành một vault cá nhân trong [[LLM Wiki Pattern by Andrej Karpathy]]. Đây là nơi hiển thị, quản lý và duyệt đồ thị tri thức của LLM Wiki:
- **Tương thích hoàn hảo:** Wikilink kiểu Obsidian, frontmatter YAML, callout đều khớp hoàn toàn với cách wiki ghi nhận (xem [[Bản đồ — Kiến trúc kỹ thuật]]).
- **Cập nhật tức thời:** Vì hoạt động trên Markdown thuần, khi AI ghi file vào thư mục, Obsidian sẽ nhận diện ngay lập tức mà không cần cơ sở dữ liệu hay cơ chế đồng bộ riêng.

## Các tính năng cốt lõi hỗ trợ Wiki
- **Graph View (Native):** Trực quan hóa các mối liên kết, sơ đồ mạng lưới giữa các trang khái niệm và thực thể.
- **Backlinks:** Tự động theo dõi và hiển thị các trang trỏ đến nội dung hiện tại mà không cần duy trì thủ công.
- **Dataview Plugin:** Cho phép thực hiện các truy vấn dữ liệu có cấu trúc trực tiếp trên các file markdown (ví dụ: lọc các trang có thuộc tính `confidence = "low"` để tiếp tục nghiên cứu).

## Liên quan
- [[Tong-quan-ve-MCP-Second-Brain]]
- [[Personal Knowledge Management]]
- [[Knowledge Graph]]
- [[LLM Wiki Pattern by Andrej Karpathy]]

## Nguồn
- Wikipedia: Obsidian (software)