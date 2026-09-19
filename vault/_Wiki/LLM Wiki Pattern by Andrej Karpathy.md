---
aliases: ["LLM Wiki", "LLM-Wiki", "Karpathy LLM Wiki", "LLM Wiki và Hệ thống Tri thức Cá nhân", "Karpathy LLM-Wiki", "LLM Wiki Pattern", "Karpathy Wiki Pattern"]
source_count: 7
sources:
- '[[2026-06-20_llm-wiki_GitHub|2026-06-20 llm-wiki GitHub]]'
- '[[2026-06-20_GitHub_-_SingggggYeeawesome-llm-knowledg|2026-06-20 GitHub - SingggggYeeawesome-llm-knowledg]]'
- '[[2026-06-20_GitHub_-_atomicstratallm-wiki-compiler_T|2026-06-20 GitHub - atomicstratallm-wiki-compiler
  T]]'
- '[[2026-06-20_gist_LLM_Wiki_2|2026-06-20 gist LLM Wiki 2]]'
- 00_Inbox\2026-06-20_gist_LLM_Wiki.md
- '[[2026-07-24_How_to_Build_Karpathys_LLM_Wiki_The_Comp|2026-07-24 How to Build Karpathys
  LLM Wiki The Comp]]'
- '[[2026-06-20_gist_LLM_Wiki|2026-06-20 gist LLM Wiki]]'
status: draft
summary: Kiến trúc hệ thống tri thức cá nhân dựa trên LLM và cấu trúc thư mục markdown
  liên kết chặt chẽ để tối ưu hóa truy xuất thông tin.
tags:
- type/concept
type: concept
updated: '2026-09-18'
---

# LLM Wiki Pattern by Andrej Karpathy

Mô hình xây dựng hệ thống tri thức cá nhân dựa trên [[Large Language Model]] và cấu trúc thư mục markdown liên kết chặt chẽ.

LLM Wiki là một pattern tiên tiến dùng để xây dựng các [[Knowledge base|cơ sở tri thức]] cá nhân ([[Personal Knowledge Management]]) thông qua sự hỗ trợ đắc lực của các mô hình ngôn ngữ lớn ([[Large Language Model]]). Mô hình này được quy hoạch chặt chẽ nhằm tối ưu hóa khả năng truy xuất, tổng hợp và lưu trữ thông tin dài hạn mà không phụ thuộc hoàn toàn vào các hệ thống [[Vector Database]] phức tạp ở quy mô vừa phải.

## Kiến trúc Ba Lớp (Three-Layer Architecture)

Mô hình LLM Wiki được chia thành ba lớp cốt lõi, giúp phân tách rõ ràng giữa dữ liệu thô, cấu trúc tri thức đã qua xử lý và các quy tắc vận hành:

1. **[[Raw sources]] (Lớp nguồn thô):** Là một tập hợp các tài liệu nguồn bất biến (immutable collection), bao gồm các bài báo, tài liệu nghiên cứu, hình ảnh và tệp dữ liệu ([[Raw sources]]).
2. **[[Wiki layer (LLM Wiki)]] (Lớp wiki):** Thư mục chứa các tệp markdown do LLM tự động sinh ra và duy trì, bao gồm các tóm tắt, trang thực thể, trang khái niệm, bảng so sánh, tài liệu tổng quan và các bài tổng hợp (The wiki layer).
3. **[[Schema (LLM Wiki)]] (Lớp cấu hình):** Là một tài liệu cấu hình như `CLAUDE.md` hoặc `AGENTS.md` có nhiệm vụ định nghĩa cấu trúc, các quy ước và quy trình làm việc cho LLM khi tương tác với hệ thống ([[Schema configuration]]).

## Quy trình Nạp liệu và Vận hành (Ingestion & Maintenance)

Trong quá trình nạp liệu ([[Ingestion Process (LLM Wiki)]]), khi một nguồn tài liệu mới duy nhất được xử lý bởi LLM, nó có thể tác động và cập nhật khoảng 10 đến 15 trang wiki trong một lần chạy duy nhất ([[Ingestion Process (LLM Wiki)|Ingestion process]], [[LLM]]). 

Hệ thống quản lý thông qua hai tệp đặc biệt đóng vai trò điều phối trung tâm:
- **[[Wiki Index]] (`index.md`):** Hoạt động cực kỳ hiệu quả ở quy mô vừa phải — khoảng 100 nguồn tài liệu và hàng trăm trang wiki — mà không cần đến cơ sở hạ tầng RAG dựa trên embedding phức tạp ([[Wiki Index|index.md]] file).
- **[[Wiki Log]] (`log.md`):** Đóng vai trò là bản ghi chép theo thứ tự thời gian (append-only chronological record) ghi lại mọi hoạt động nạp liệu, truy vấn và các đợt kiểm tra vệ sinh hệ thống ([[Wiki Log|log.md]] file).

Để hỗ trợ thu thập và tìm kiếm dữ liệu, hệ thống tích hợp các công cụ mạnh mẽ như [[Obsidian Web Clipper]] — tiện ích mở rộng trình duyệt chuyên dùng để chuyển đổi các bài báo web sang định dạng markdown ([[Obsidian Web Clipper]]) — kết hợp cùng [[qmd]], một công cụ tìm kiếm cục bộ dành cho các tệp markdown hỗ trợ tìm kiếm kết hợp hybrid [[Thuật toán — BM25|BM25]]/vector cùng khả năng tái xếp hạng bằng LLM ([[qmd]]).

## Liên quan
- [[LLM Wiki App (lucasastorian)]]
- [[LlamaIndex]]
- [[SingggggYee-awesome-llm-knowledge-bases]]
- [[LLM Wiki v2 và Các Mở rộng Nâng cao]]
- [[WiCER (Wiki-memory Compile, Evaluate, Refine)]]
- [[LLM Wiki API & Local Server]]
- [[Hệ sinh thái Công cụ Quản lý Tri thức và Hỗ trợ Lập trình LLM]]
- [[Hệ thống Ngữ cảnh, Truy vấn và Tiện ích Mở rộng trong LLM Wiki]]
- [[ussumantllm-wiki-compiler-github-repository]]

## Cập nhật [2026-07-26]

Mô hình thiết kế bộ nhớ cho [[AI Agent]] được Andrej Karpathy phổ biến vào năm 2026, chuyển dịch từ tư duy tìm kiếm tức thời (Retrieval/[[RAG truyền thống]]) sang tư duy biên dịch và duy trì tri thức liên tục (Compilation/Stateful Wiki).

## Tổng quan và Triết lý
Khác với RAG truyền thống hoạt động theo cơ chế **Stateless (Interpreter)** — tìm kiếm các mảnh chunk dữ liệu thô tại thời điểm nhận truy vấn rồi quên ngay, **LLM Wiki Pattern** hoạt động theo cơ chế **Stateful (Compiler)**. Hệ thống dùng AI Agent tự động đọc dữ liệu, tổng hợp, cập nhật và duy trì một bộ kiến thức dạng các trang Markdown được liên kết chặt chẽ (`Link`).

## So sánh với RAG Truyền thống
| Tiêu chí | Traditional RAG | LLM Wiki Pattern |
| :--- | :--- | :--- |
| **Bản chất** | Tìm kiếm (Retrieval/Search) | Biên dịch & Tóm tắt (Compilation/Maintenance) |
| **Trạng thái** | Stateless (Xóa sạch sau mỗi câu hỏi) | Stateful (Tích lũy & Tiến hóa liên tục) |
| **Đơn vị dữ liệu** | Đoạn văn bản thô (Raw Chunks) trong [[Vector Database|Vector DB]] | Các trang Wiki Markdown đã cấu trúc hóa |
| **Độ minh bạch** | Thấp (Vector embedding khó kiểm duyệt) | Cao (File Markdown người dùng đọc/sửa trực tiếp) |
| **Khả năng tổng hợp** | Hạn chế khi cần kết nối nhiều nguồn xa nhau | Rất mạnh nhờ các liên kết thực thể được thiết lập trước |

## Ưu điểm
- **Compounding Knowledge**: Bộ nhớ agent thông minh hơn theo thời gian khi nạp thêm dữ liệu.
- **Tiết kiệm Token & Chi phí**: Tránh việc gửi lại vô số chunk thô trùng lặp vào context window.
- **Dễ kiểm toán (Auditable)**: Dễ dàng mở và chỉnh sửa bằng các công cụ như [[Obsidian (software)|Obsidian]].

## Liên quan
- [[Large Language Model]]
- [[LLM Agents & Frameworks]]
- [[A-MEM (Agentic Memory)]]
- [[Transformer (deep learning)]]

## Cập nhật [2026-09-18]

Hệ thống này mang tính chất tích lũy bền vững, được ví như sự kế thừa tư tưởng từ [[Vannevar Bush's Memex]] xuất bản vào năm 1945 — một kho lưu trữ tri thức cá nhân được tuyển chọn với các đường dẫn liên kết (associative trails) giữa các tài liệu. Toàn bộ wiki thực chất là một kho lưu trữ [[Git Version Control for Wikis|Git]] chứa các tệp markdown files. Trong hệ sinh thái này, [[Raw sources|các nguồn thô]] đóng vai trò bất biến (immutable), chỉ được [[Large Language Model|LLM]] đọc chứ không bao giờ bị chỉnh sửa trực tiếp. Thay vào đó, [[Large Language Model|LLM]] nắm giữ hoàn toàn [[Wiki layer (LLM Wiki)]], chịu trách nhiệm tự động tạo lập, cập nhật trang và duy trì [[Purpose.md — Linh hồn của Wiki]].

## Quy trình Nạp liệu và Cấu trúc Hệ thống
Khi tiếp nhận một nguồn dữ liệu mới (chẳng hạn như các luồng tin từ Slack, bản ghi cuộc họp, tài liệu dự án hoặc cuộc gọi với khách hàng), [[Large Language Model|LLM]] sẽ tiến hành xử lý qua một chuỗi các bước chuẩn hóa:
1. Đọc hiểu nguồn dữ liệu mới và thảo luận về các điểm cốt lõi với người dùng.
2. Viết một trang tóm tắt nội dung mới.
3. Cập nhật trang index.md.
4. Cập nhật các trang thực thể ([[Named entity recognition]]) và khái niệm có liên quan.
5. Ghi thêm một dòng mục mới vào log.md.

Trong quá trình này, một nguồn thông tin đơn lẻ thường có sức ảnh hưởng chạm tới từ 10 đến 15 wiki pages. Hệ thống tuân thủ theo [[Schema (LLM Wiki)]] — tài liệu định hướng cách thức tổ chức cấu trúc wiki và các quy ước cần tuân thủ. Tài liệu này có thể được mô tả chi tiết thông qua [[CLAUDE.md (tệp quy tắc agent)|CLAUDE.md]] nhằm định hướng cách [[AI Agent]] kiến tạo tri thức mới.

## Quản lý Thư mục và Công cụ Hỗ trợ
Việc vận hành wiki kết hợp chặt chẽ với các công cụ hiển thị và quản lý tập tin thực tế:
- [[Obsidian (software)]] cho phép duyệt kết quả wiki theo thời gian thực, trong đó [[Obsidian (software)|Obsidian]]'s graph view là phương pháp trực quan nhất để quan sát hình thù và độ liên kết của wiki.
- [[Obsidian Web Clipper]] hỗ trợ chuyển đổi các bài báo trên web thành định dạng markdown.
- Trong cấu hình [[Obsidian (software)|Obsidian]], đường dẫn thư mục đính kèm được cố định thông qua cài đặt *Files and links* (ví dụ: `raw/assets/`), đồng thời tính năng tải tệp đính kèm được gán phím tắt (Ctrl+Shift+D) tại *Hotkeys*.

Bên cạnh đó, các tệp quản lý cốt lõi gồm có:
- index.md: Mang tính định hướng nội dung, đóng vai trò là mục lục tổng hợp mọi thành phần trong wiki, được [[Large Language Model|LLM]] cập nhật sau mỗi lần nạp liệu. Cấu trúc này hoạt động hiệu quả ở quy mô vừa phải (khoảng 100 nguồn, hàng trăm trang) và loại bỏ sự phụ thuộc vào hạ tầng RAG dựa trên embedding.
- log.md: Mang tính chất niên đại, là nhật ký chỉ ghi nối (append-only) ghi nhận sự kiện diễn ra và thời gian. Khi định dạng tiền tố mỗi dòng trong nhật ký được giữ đồng nhất, tệp log có thể dễ dàng phân tích bằng [[Unix tools]] thông qua các lệnh như `grep "^## \[" log.md | tail -5` để lấy ra 5 mục gần nhất.

## Liên quan
- [[Zettelkasten]]
- [[Hướng dẫn xây dựng LLM Wiki theo Andrej Karpathy]]
- [[Claude Routines và Quy trình Tự động hóa tri thức]]
- [[Công cụ và Thực thi LLM Wiki]]
- LLM Wiki Pattern by Andrej Karpathy
- [[Kiến trúc Tự động hóa và Kiểm tra Sức khỏe LLM Wiki]]