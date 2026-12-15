---
source_count: 9
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
type: note
updated: '2026-08-06'
---

# Trợ lý lập trình AI & Công cụ phát triển trên Terminal — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Trợ lý lập trình AI & Công cụ phát triển trên Terminal]] · 9 nguồn · 🗓 2026-08-05

## Tổng hợp đầy đủ

- **[[Radar — Trợ lý lập trình AI & Công cụ phát triển trên Terminal|Codebuff]]**: Công cụ hỗ trợ [[Radar — Quy trình Lập trình Kết hợp Gemini Neon và Claude Code|lập trình AI]] mã nguồn mở điều phối các agent chuyên biệt sử dụng mô hình nguồn mở (DeepSeek, MiMo, MiniMax) để chỉnh sửa mã nguồn qua ngôn ngữ tự nhiên. Phiên bản miễn phí Freebuff (hỗ trợ quảng cáo) cho phép cài đặt qua npm và chạy trực tiếp trong terminal mà không cần đăng ký hay cấu hình phức tạp.
- **Happy**: Cho phép lập trình viên theo dõi và điều khiển các phiên làm việc của Claude Code/Codex từ điện thoại (iOS/Android) hoặc web với kết nối mã hóa đầu-cuối. Hệ thống hỗ trợ thông báo đẩy khi agent cần cấp quyền hoặc gặp lỗi, và cho phép chuyển đổi thiết bị điều khiển tức thì chỉ bằng một phím nhấn.
- **Destructive Command Guard (dcg)**: Là một hook hiệu năng cao giúp bảo vệ mã nguồn khỏi việc bị xóa nhầm bởi các công cụ như Claude Code, Cursor, Copilot CLI, Gemini CLI, Grok, và các trợ lý AI khác bằng cách chặn các lệnh git và shell nguy hiểm trước khi chúng thực thi.
- **Phân tích mã nguồn bằng Đồ thị**: 
  - *Graphify* ánh xạ toàn bộ dự án (mã nguồn, tài liệu, [[Radar — Dịch Thuật Tự Động, OCR & Xử Lý Tài Liệu Bằng AI|PDF]]) thành đồ thị tri thức mà không cần cơ sở dữ liệu vector hay embeddings. Công cụ sử dụng tree-sitter để phân tích cú pháp AST cục bộ và phân biệt rõ ràng giữa các liên kết trực tiếp (EXTRACTED) và suy luận (INFERRED).
  - *Code-Graph-RAG* xây dựng đồ thị tri thức của kho mã nguồn đa ngôn ngữ trong Memgraph, hỗ trợ tìm kiếm và thay thế cấu trúc bằng ast-grep, đồng thời theo dõi luồng dữ liệu (data-flow tracing) qua các ngôn ngữ như C#, Java, C, và Go.
- **Các Agent tối ưu hóa cho Terminal**:
  - *DeepSeek-Reasonix* là một agent viết bằng Go, được thiết kế xung quanh tính năng bộ nhớ đệm tiền tố (prefix-cache) của DeepSeek để giữ chi phí token ở mức thấp trong các phiên làm việc kéo dài.
  - *oh-my-pi (omp.sh)* là một agent dòng lệnh mạnh mẽ viết bằng Rust (~55k dòng mã nguồn), tích hợp sẵn 14 thao tác LSP, 28 thao tác DAP và tự động tạo tập lệnh hoàn thành lệnh (shell completions).
  - *CodeWhale* là một khung điều phối agent mã nguồn mở viết bằng Rust, hỗ trợ chuyển đổi mô hình linh hoạt qua lệnh `/model` và chạy tương tác trong giao diện TUI hoặc tích hợp vào CI/CD qua lệnh `codewhale exec`.
- **[[Radar — Trợ lý lập trình AI & Công cụ phát triển trên Terminal|gstack]]**: Bộ công cụ gồm 23 công cụ được định cấu hình sẵn theo thiết lập thực tế của Garry Tan (CEO Y Combinator) để tối ưu hóa quy trình làm việc với Claude Code.

## Nguồn (9)
- [[2026-08-05_radar_CodebuffAIcodebuff|CodebuffAI/codebuff]] · [link](https://github.com/CodebuffAI/codebuff)
- [[2026-08-05_radar_slopushappy|slopus/happy]] · [link](https://github.com/slopus/happy)
- [[2026-08-05_radar_Dicklesworthstonedestructive_c|Dicklesworthstone/destructive_command_guard]] · [link](https://github.com/Dicklesworthstone/destructive_command_guard)
- [[2026-08-05_radar_Graphify-Labsgraphify|Graphify-Labs/graphify]] · [link](https://github.com/Graphify-Labs/graphify)
- [[2026-08-05_radar_vitali87code-graph-rag|vitali87/code-graph-rag]] · [link](https://github.com/vitali87/code-graph-rag)
- [[2026-08-04_radar_esengineDeepSeek-Reasonix|esengine/DeepSeek-Reasonix]] · [link](https://github.com/esengine/DeepSeek-Reasonix)
- [[2026-08-04_radar_garrytangstack|garrytan/gstack]] · [link](https://github.com/garrytan/gstack)
- [[2026-08-04_radar_can1357oh-my-pi|can1357/oh-my-pi]] · [link](https://github.com/can1357/oh-my-pi)
- [[2026-08-04_radar_HmbownCodeWhale|Hmbown/CodeWhale]] · [link](https://github.com/Hmbown/CodeWhale)

## Liên quan
- [[Radar — Công cụ sáng tạo nội dung đa phương tiện và Mô hình tạo sinh]]