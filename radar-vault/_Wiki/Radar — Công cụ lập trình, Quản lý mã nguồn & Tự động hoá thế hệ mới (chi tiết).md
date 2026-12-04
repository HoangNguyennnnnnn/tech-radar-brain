---
source_count: 9
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: '2026-12-01'
---

# Công cụ lập trình, Quản lý mã nguồn & Tự động hoá thế hệ mới — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Công cụ lập trình, Quản lý mã nguồn & Tự động hoá thế hệ mới]] · 9 nguồn · 🗓 2026-08-30

## Tổng hợp đầy đủ

- **Worktrunk**: Giải quyết rào cản trải nghiệm (UX) phức tạp của tính năng Git worktree mặc định. Công cụ này cho phép gán mỗi Agent vào một thư mục làm việc riêng dựa trên tên nhánh, tự động hóa quy trình thông qua các hook cục bộ, tối ưu cho việc chạy nhiều Agent song song.
- **screenshot-to-code**: Ứng dụng chuyển đổi ảnh chụp màn hình, mockup Figma hoặc video quay màn hình thành mã nguồn hoàn chỉnh (HTML/Tailwind, React, Vue, Ionic). Khuyên dùng Gemini và Replicate để đạt độ chính xác cao nhất trong việc trích xuất tài nguyên hình ảnh.
- **Godogen**: Công cụ tạo game tự động. Người dùng chỉ cần mô tả game, Agent sẽ tự động tạo dự án, sinh asset, viết mã nguồn (C# cho Godot 4, Rust cho Bevy), chạy thử nghiệm và ghi lại video hoặc cho phép người dùng chơi thử trực tiếp.
- **Google Workspace CLI (gws)**: Công cụ dòng lệnh không sử dụng danh sách lệnh tĩnh mà đọc trực tiếp Google Discovery Service tại thời điểm chạy để tự động cập nhật khi Google thêm API mới. Hỗ trợ xuất dữ liệu JSON cấu trúc và tích hợp sẵn các kỹ năng cho Agent.
- **Helix**: Trình soạn thảo văn bản dạng modal (modal text editor) viết bằng Rust, lấy cảm hứng từ Kakoune và Neovim. Tích hợp sẵn hỗ trợ Language Server (LSP) và cú pháp tree-sitter.
- **[[Radar — Công cụ lập trình, Quản lý mã nguồn & Tự động hoá thế hệ mới|roadmap.sh]]**: Nền tảng bản đồ lộ trình [[Radar — Học tập, lưu trữ web và cộng đồng trên Show HN|học tập]] tương tác cho lập trình viên, bổ sung các lộ trình mới như Claude Code, OpenClaw, Vibe Coding, và Forward Deployed Engineer.
- **zoxide**: Lệnh `cd` thông minh viết bằng Rust, tự động ghi nhớ các thư mục thường dùng để người dùng "nhảy" nhanh qua vài ký tự.
- **actions/checkout (v7)**: Phiên bản mới của GitHub Action checkout, tăng cường bảo mật bằng cách từ chối checkout mã nguồn từ các pull request của fork theo mặc định để tránh [[Radar — Lỗ hổng và sự cố an ninh mạng — kernel Linux, 1Password, GL.iNet, Check Point|lỗ hổng]] "pwn request".

---

## Nguồn (9)
- [[2026-08-29_radar_helix-editorhelix|helix-editor/helix]] · [link](https://github.com/helix-editor/helix)
- [[2026-08-29_radar_nilbuilddeveloper-roadmap|nilbuild/developer-roadmap]] · [link](https://github.com/nilbuild/developer-roadmap)
- [[2026-08-29_radar_googlegoogletest|google/googletest]] · [link](https://github.com/google/googletest)
- [[2026-08-29_radar_abiscreenshot-to-code|abi/screenshot-to-code]] · [link](https://github.com/abi/screenshot-to-code)
- [[2026-08-28_radar_max-sixtyworktrunk|max-sixty/worktrunk]] · [link](https://github.com/max-sixty/worktrunk)
- [[2026-08-28_radar_actionscheckout|actions/checkout]] · [link](https://github.com/actions/checkout)
- [[2026-08-28_radar_htdtgodogen|htdt/godogen]] · [link](https://github.com/htdt/godogen)
- [[2026-08-28_radar_googleworkspacecli|googleworkspace/cli]] · [link](https://github.com/googleworkspace/cli)
- [[2026-08-28_radar_ajeetdsouzazoxide|ajeetdsouza/zoxide]] · [link](https://github.com/ajeetdsouza/zoxide)

## Liên quan
- [[Radar — Công cụ hỗ trợ lập trình & Tự động hóa quy trình]]