---
source_count: 1
sources:
- '[[2026-07-24_How_to_Build_Karpathys_LLM_Wiki_The_Comp|2026-07-24 How to Build Karpathys
  LLM Wiki The Comp]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
---

# Kiến trúc ba lớp LLM Wiki

Type: concept
Aliases: [Three-Layer Architecture, Kiến trúc 3 lớp của LLM Wiki]
Summary: Mô hình phân tách rõ ràng 3 tầng gồm nguồn thô bất biến, không gian wiki do LLM tạo lập và schema điều khiển.

Trong mô hình [[LLM Wiki Pattern by Andrej Karpathy]], **Kiến trúc ba lớp** giúp giải quyết bài toán suy thoái tri thức bằng cách phân định rạch ròi vai trò của con người và LLM:

1. **Nguồn thô (`raw/`)**: Nơi con người thu thập tài liệu (bài báo, repo code, PDF, web clipping). Đây là tầng bất biến để đảm bảo mọi thông tin trong wiki đều có thể kiểm chứng nguồn gốc.
2. **Wiki (`wiki/`)**: Không gian markdown sống động, tự động cập nhật bởi LLM chứa các trang Khái niệm (Concept Pages), Thực thể (Entity Pages), Index (wiki/index.md) và Log vận hành (wiki/log.md). Con người chủ yếu đóng vai trò đọc và duyệt.
3. **Schema (`CLAUDE.md`)**: "Linh hồn" và tập quy tắc hướng dẫn LLM cách hoạt động, tuân thủ định dạng YAML frontmatter, quy tắc liên kết wikilinks và các tiêu chuẩn kiểm tra chất lượng.

Kiến trúc này biến tri thức cá nhân hoặc đội ngũ từ trạng thái dễ bị hỗn loạn sang cấu trúc bền vững.

## Liên quan
- [[Schema CLAUDE]]
- [[Index (wiki-index.md)]]
- [[Wiki Index]]
- [[Ba thao tác cốt lõi trong LLM Wiki]]
- [[Learning Layers (LLM Wiki)]]