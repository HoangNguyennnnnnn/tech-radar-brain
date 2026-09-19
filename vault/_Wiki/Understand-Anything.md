---
source_count: 1
sources:
- '[[2026-06-20_GitHub_-_Egonex-AIUnderstand-Anything_Gr|2026-06-20 GitHub - Egonex-AIUnderstand-Anything
  Gr]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
summary: "Công cụ mã nguồn mở phân tích mã nguồn thành đồ thị tri thức (Knowledge Graph) tương tác, hỗ trợ đa agent và các trợ lý AI dòng lệnh."
aliases: []
---

# Understand-Anything

Công cụ mã nguồn mở phân tích mã nguồn thành [[Knowledge Graph|đồ thị tri thức]] tương tác, hỗ trợ đa agent và tương thích với nhiều trợ lý AI dòng lệnh.

## Tổng quan và Thông số Dự án
Understand-Anything (do Lum1104 khởi tạo ban đầu, hiện thuộc sở hữu và phát hành bởi Yuxiang Lin cùng Infinite Universe, Inc. dưới [[MIT License]]) là một kho lưu trữ mã nguồn mở nổi bật trên GitHub (`Egonex-AI/Understand-Anything`) đạt 64.4k stars, 5.3k forks, 205 watching, 601 commits, và 7 releases (phiên bản mới nhất là `v2.7.3` ra mắt ngày 19 tháng 5 năm 2026). Công cụ này biến mã nguồn thành [[Knowledge Graph|đồ thị tri thức]] tương tác tại `understand-anything.com`. 

Về thành phần ngôn ngữ lập trình, dự án được phân chia theo tỷ lệ: TypeScript chiếm 71.2%, JavaScript chiếm 15.8%, Python chiếm 9.2%, Astro chiếm 2.2%, PowerShell chiếm 0.6%, và Shell chiếm 0.5%. Các bài kiểm thử cho gói cốt lõi được chạy thông qua lệnh `pnpm --filter @understand-anything/core test`. Đối với các đồ thị vượt quá 10 MB, người dùng cần quản lý bằng git-lfs để tối ưu lưu trữ.

## Kiến trúc Phân tích và Đường ống Đa Agent
Công cụ được thiết kế để giúp người dùng điều hướng các codebase lớn tới 200,000 dòng lệnh. Quá trình xử lý dựa trên [[Tree-sitter]] để phân tích cú pháp mã nguồn thành cây cú pháp cụ thể (concrete syntax tree), từ đó trích xuất các sự kiện cấu trúc như imports, exports và định nghĩa hàm. 

Đường ống hoạt động dựa trên multi-agent pipeline với 5 agent chuyên biệt cho lệnh `/understand`, và mở rộng thành 6 agent khi bổ sung lệnh `/understand-domain` để trích xuất lĩnh vực kinh doanh. Hệ thống trình phân tích tệp (file analyzers) chạy song song với tối đa 5 tiến trình đồng thời (concurrent processes), xử lý các tệp theo lô từ 20 đến 30 tệp. Kết quả phân tích được lưu vào tệp `.understand-anything/knowledge-graph.json`. Thêm vào đó, hệ thống giải thích 12 mẫu lập trình (programming patterns) cụ thể như generics và closures trong ngữ cảnh thực tế của chúng.

Công cụ tự động nhóm mã nguồn thành năm tầng kiến trúc tiêu chuẩn: API, Service, Data, UI, và Utility, đồng thời tạo ra các chuỗi hướng dẫn tham quan kiến trúc (guided tours) theo thứ tự phụ thuộc.

## Tích hợp Môi trường và Trợ lý AI
Understand-Anything tích hợp sâu rộng với hệ sinh thái trợ lý lập trình hiện đại như [[Claude Code]], Codex, [[Cursor (Plan Mode)]], Copilot, và Gemini CLI. Người dùng có thể cài đặt thông qua các phương thức sau:
- **[[Claude Code]]:** Cài đặt nguyên bản bằng lệnh `/plugin marketplace add Egonex-AI/Understand-Anything` hoặc `/plugin install understand-anything`.
- **macOS / Linux:** Sử dụng lệnh `curl` để thực thi tập lệnh `install.sh` từ nhánh chính của GitHub.
- **Windows:** Sử dụng lệnh `iwr` để thực thi tập lệnh `install.ps1`.
Trình cài đặt sẽ nhân bản kho lưu trữ vào thư mục `~/.understand-anything/repo` và tạo các liên kết mềm (symlinks) phù hợp.
- **VS Code + GitHub Copilot:** Phiên bản 1.108 trở lên tự động nhận diện plugin thông qua tệp `.copilot-plugin/plugin.json`.
- **Copilot CLI:** Chạy lệnh `copilot plugin install Egonex-AI/Understand-Anything:understand-anything-plugin`.
- **Kiro IDE:** Liên kết mềm các kỹ năng vào `~/.kiro/skills/` và ghi cấu hình agent vào `~/.kiro/agents/understand.json`.
- **Nhà cung cấp mô hình cục bộ:** Hỗ trợ Ollama nhằm đảm bảo tính riêng tư và triển khai cho doanh nghiệp.

## Giao diện, Tham số và Các Lệnh Tương tác
Giao diện người dùng thích ứng theo vai trò (Persona-Adaptive UI) điều chỉnh mức độ chi tiết cho lập trình viên junior, quản lý sản phẩm (PM), và người dùng chuyên nghiệp. Các lệnh điều khiển chính bao gồm:
- `/understand`: Thực thi quét ban đầu (có thể tiêu tốn lượng lớn token trên các dự án lớn). Các lần chạy sau đó mang tính tăng dần (incremental) theo mặc định, chỉ tái phân tích các tệp thay đổi.
- `/understand-dashboard`: Mở bảng điều khiển web tương tác trực quan hóa đồ thị codebase được mã hóa màu và có thể tìm kiếm.
- `/understand-knowledge`: Phân tích các [[LLM Wiki]] để trích xuất wikilinks và danh mục từ các tệp `index.md`.

Tham số `--language` hỗ trợ 6 tùy chọn ngôn ngữ gồm `en`, `zh`, `zh-TW`, `ja`, `ko`, và `ru`, ảnh hưởng trực tiếp đến tóm tắt nút, mô tả, nhãn giao diện, nút bấm, chú thích công cụ (tooltips) và giải thích trong các chuyến tham quan có hướng dẫn. Tùy chọn ngôn ngữ này được lưu trong `.understand-anything/config.json` để tái sử dụng. Tùy chọn cấu hình người dùng cũng được lưu trữ tại `.understand-anything/config.json`.

## Liên quan
- [[Egonex]]
- [[Awesome LLM Knowledge Bases]]
- [[LLM Wiki Compiler]]
- [[llmwiki (Compiler và Hệ sinh thái)]]