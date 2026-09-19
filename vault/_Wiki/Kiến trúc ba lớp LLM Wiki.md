---
source_count: 3
sources:
- '[[2026-07-24_How_to_Build_Karpathys_LLM_Wiki_The_Comp|2026-07-24 How to Build Karpathys
  LLM Wiki The Comp]]'
- '[[2026-06-20_gist_LLM_Wiki_2|2026-06-20 gist LLM Wiki 2]]'
- '[[2026-06-20_llm-wiki_GitHub|2026-06-20 llm-wiki GitHub]]'
status: draft
summary: Mô hình phân tách 3 tầng gồm nguồn thô bất biến, không gian wiki do LLM tạo
  lập và schema điều khiển để duy trì tri thức bền vững.
tags:
- type/concept
type: concept
updated: '2026-07-24'
aliases: ["LLM Wiki Three-Layer Architecture", "Three-layer wiki structure"]
---

# Kiến trúc ba lớp LLM Wiki

Mô hình phân tách rõ ràng 3 tầng gồm nguồn thô bất biến, không gian wiki do LLM tạo lập và schema điều khiển.

Trong mô hình [[LLM Wiki Pattern by Andrej Karpathy]], **Kiến trúc ba lớp** giúp giải quyết bài toán suy thoái tri thức bằng cách phân định rạch ròi vai trò của con người và LLM:

1. **Nguồn thô (`raw/`)**: Nơi con người thu thập tài liệu (bài báo, repo code, PDF, web clipping). Đây là tầng bất biến để đảm bảo mọi thông tin trong wiki đều có thể kiểm chứng nguồn gốc.
2. **Wiki (`wiki/`)**: Không gian markdown sống động, tự động cập nhật bởi LLM chứa các trang Khái niệm (Concept Pages), Thực thể (Entity Pages), Index (wiki/[[Wiki Index|index.md]]) và Log vận hành (wiki/[[Wiki Log|log.md]]). Con người chủ yếu đóng vai trò đọc và duyệt.
3. **Schema (`CLAUDE.md`)**: "Linh hồn" và tập quy tắc hướng dẫn LLM cách hoạt động, tuân thủ định dạng YAML frontmatter, quy tắc liên kết wikilinks và các tiêu chuẩn kiểm tra chất lượng.

Kiến trúc này biến tri thức cá nhân hoặc đội ngũ từ trạng thái dễ bị hỗn loạn sang cấu trúc bền vững.

## Liên quan
- [[Kiến trúc Tự động hóa và Kiểm tra Sức khỏe LLM Wiki]]
- [[Hướng dẫn xây dựng LLM Wiki theo Andrej Karpathy]]
- [[WiCER (Wiki-memory Compile, Evaluate, Refine)]]
- [[Nightly Dreaming (LLM Wiki)]]
- [[LLM Wiki Compiler]]
- [[Ingestion Process (LLM Wiki)]]
- [[Wiki Compiler App (zhangpelf)]]
- [[Công cụ và Thực thi LLM Wiki]]
- [[Wiki Compiler]]
- [[Two-Vault Model (LLM Wiki)]]
- [[Personal Knowledge Management]]
- [[Awesome LLM Knowledge Bases]]
- [[4-Signal Relevance Model]]
- [[LLM Wiki App (nashsu)]]
- [[VaultFS]]
- [[LLM Wiki App (lucasastorian)]]
- [[Large Language Model]]
- [[atomicstrata-llm-wiki-compiler]]
- [[LLM Wiki App (lucasastorian)]]
- [[CLAUDE.md (tệp quy tắc agent)|CLAUDE.md]]
- [[Index (wiki-index.md)]]
- [[Wiki Index]]
- [[Ba thao tác cốt lõi trong LLM Wiki]]
- [[Learning Layers (LLM Wiki)]]

Cấu trúc ba lớp phân định rõ ràng gồm [[Raw sources|tài liệu thô]], tệp markdown wiki và [[Schema (LLM Wiki)|cấu hình schema]] trong hệ thống LLM Wiki.

Kiến trúc ba lớp LLM Wiki là cấu trúc nền tảng của khuôn mẫu [[LLM Wiki Pattern by Andrej Karpathy]], được thiết kế để quản lý và tổ chức tri thức một cách có hệ thống. Kiến trúc này bao gồm ba lớp riêng biệt nhưng có mối liên hệ chặt chẽ với nhau:
1.  **[[Raw sources|Nguồn thô]]**: Lớp chứa các tài liệu gốc, không thay đổi.
2.  **[[Wiki layer (LLM Wiki)|Lớp wiki]]**: Lớp chứa các tệp markdown được tạo bởi [[Large Language Model|LLM]], là trung tâm của [[Knowledge base|cơ sở tri thức]].
3.  **[[Schema (LLM Wiki)|Schema]]**: Lớp cấu hình định nghĩa cấu trúc và quy trình làm việc cho [[Large Language Model|LLM]].

Sự phân tách thành ba lớp này giúp đảm bảo tính toàn vẹn của dữ liệu gốc, cung cấp một không gian linh hoạt cho [[Large Language Model|LLM]] để tổng hợp và trình bày tri thức, đồng thời thiết lập các quy tắc rõ ràng cho hoạt động của hệ thống.