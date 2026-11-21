---
source_count: 15
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: '2026-09-14'
---

# Tài liệu, Thư viện và Tài nguyên Học tập Công nghệ — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Tài liệu, Thư viện và Tài nguyên Học tập Công nghệ]] · 15 nguồn · 🗓 2026-08-25

## Tổng hợp đầy đủ

- **Tài nguyên Đào tạo & Nghiên cứu AI**:
  - `ai-engineering-from-scratch` cung cấp lộ trình học tập đồ sộ gồm 511 bài học chia làm 20 giai đoạn (~329 giờ học) sử dụng Python, TypeScript, Rust và Julia. Mỗi bài học đều đi kèm một sản phẩm thực tế (prompt, skill, agent hoặc MCP server).
  - `Marin` là một chương trình nghiên cứu và nền tảng phần mềm nguồn mở phục vụ việc huấn luyện các mô hình ngôn ngữ lớn từ đầu. Dự án hiện đang tập trung huấn luyện mô hình Mixture-of-Experts (MoE) quy mô hơn 500 tỷ tham số (5e24 model-FLOPs) và cung cấp bộ công cụ Delphi để thử nghiệm mở rộng quy mô compute từ 3e18 đến 1e23 FLOPs.
  - `nanoGPT` của Andrej Karpathy hiện đã được đánh dấu là cũ và không còn duy trì tích cực, hướng người dùng chuyển sang dự án mới hơn là `nanochat`.
- **Hệ thống Thiết kế & Thư viện UI**:
  - Meta mở nguồn `Astryx` (phát triển nội bộ 8 năm qua, cung cấp năng lượng cho hơn 13.000 ứng dụng tại Meta). Đây là hệ thống thiết kế xây dựng trên React 19+ và StyleX, chứa hơn 150 component dễ tiếp cận và được thiết kế để cả con người lẫn AI Agent có thể dễ dàng tùy biến, lắp ghép mã nguồn.
  - `mapcn` cung cấp các component bản đồ React miễn phí, không cần cấu hình, xây dựng trên MapLibre GL và Tailwind, tương thích tốt với shadcn/ui.
- **Quy định cho [[AI Agent]] trên Cộng đồng**: `DefinitelyTyped` (kho định nghĩa kiểu TypeScript) đã bổ sung quy định nghiêm ngặt dành riêng cho các [[AI Agent]] lập trình: cấm tuyệt đối việc tự động quét các gói npm chưa có type để gửi PR hàng loạt; agent chỉ được gửi PR khi có sự xác nhận tiêu dùng thực tế từ người dùng và bắt buộc phải gắn nhãn `[auto-generated]` ở tiêu đề PR.
- **Cập nhật Công cụ & Thư viện**: Các dự án lớn như sách hướng dẫn Rust (`rust-lang/book`), trình phân tích mã `rust-analyzer`, công cụ build frontend `Vite` (chuẩn bị tích hợp Rolldown), bộ công cụ web `Biome` (linter/formatter tương thích 97% với Prettier), framework `Astro`, `Django`, trình quản lý file `Spacedrive` (sử dụng BLAKE3 hash và đồng bộ P2P qua Iroh/QUIC), danh sách tài nguyên bảo mật `PayloadsAllTheThings`, và danh sách dịch vụ miễn phí cho nhà phát triển `free-for-dev` đều ghi nhận các cập nhật tài liệu và tính năng mới.

## Nguồn (15)
- [[2026-08-25_radar_davebcn87pi-autoresearch|davebcn87/pi-autoresearch]] · [link](https://github.com/davebcn87/pi-autoresearch)
- [[2026-08-25_radar_rust-langbook|rust-lang/book]] · [link](https://github.com/rust-lang/book)
- [[2026-08-25_radar_marin-communitymarin|marin-community/marin]] · [link](https://github.com/marin-community/marin)
- [[2026-08-25_radar_rohitg00ai-engineering-from-sc|rohitg00/ai-engineering-from-scratch]] · [link](https://github.com/rohitg00/ai-engineering-from-scratch)
- [[2026-08-24_radar_laurent22joplin|laurent22/joplin]] · [link](https://github.com/laurent22/joplin)
- [[2026-08-24_radar_ibelickui-skills|ibelick/ui-skills]] · [link](https://github.com/ibelick/ui-skills)
- [[2026-08-24_radar_withastroastro|withastro/astro]] · [link](https://github.com/withastro/astro)
- [[2026-08-24_radar_rust-langrust-analyzer|rust-lang/rust-analyzer]] · [link](https://github.com/rust-lang/rust-analyzer)
- [[2026-08-24_radar_facebookastryx|facebook/astryx]] · [link](https://github.com/facebook/astryx)
- [[2026-08-24_radar_djangodjango|django/django]] · [link](https://github.com/django/django)
- [[2026-08-24_radar_biomejsbiome|biomejs/biome]] · [link](https://github.com/biomejs/biome)
- [[2026-08-24_radar_DefinitelyTypedDefinitelyTyped|DefinitelyTyped/DefinitelyTyped]] · [link](https://github.com/DefinitelyTyped/DefinitelyTyped)
- [[2026-08-24_radar_AnmolSaini16mapcn|AnmolSaini16/mapcn]] · [link](https://github.com/AnmolSaini16/mapcn)
- [[2026-08-23_radar_starshipstarship|starship/starship]] · [link](https://github.com/starship/starship)
- [[2026-08-23_radar_swisskyrepoPayloadsAllTheThing|swisskyrepo/PayloadsAllTheThings]] · [link](https://github.com/swisskyrepo/PayloadsAllTheThings)

## Liên quan
- [[Radar — Tài liệu, Học tập & Cơ hội Nghề nghiệp (Educational Resources, System Design &]]
- [[Radar — Tài nguyên, Thư viện và Danh sách Tổng hợp cho Lập trình viên]]