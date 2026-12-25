---
source_count: 3
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: '2026-10-25'
---

# Lập Trình Hệ Thống, Trình Gỡ Lỗi & Sandbox Bảo Mật — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Lập Trình Hệ Thống, Trình Gỡ Lỗi & Sandbox Bảo Mật]] · 3 nguồn · 🗓 2026-10-17

## Tổng hợp đầy đủ

- **Microsoft LiteBox (Bài 18):** Thư viện Library OS tập trung vào bảo mật viết bằng Rust. LiteBox cắt giảm các giao tiếp với host để thu hẹp giao diện tấn công, hỗ trợ chạy ứng dụng Linux chưa qua chỉnh sửa trên Windows, sandbox ứng dụng trên [[Radar — Phát hành máy chủ đồ họa X.Org Server 26.1.0|Linux]], chạy trên SEV SNP hoặc OP-TEE.
- **[[Radar — Lập Trình Hệ Thống, Trình Gỡ Lỗi & Sandbox Bảo Mật|Open Ontologies]] (Bài 49):** Engine mã nguồn mở (MIT) viết bằng Rust cho phép lập kế hoạch thay đổi ontology sản xuất. Hệ thống hiển thị mọi hệ quả ("blast radius") trước khi áp dụng và cung cấp chứng nhận logic được kiểm tra bởi bộ kiểm tra Lean 4 để đảm bảo tính toàn vẹn.
- **Epic Games RAD Debugger (Bài 54):** Trình gỡ lỗi user-mode, đa tiến trình native trên [[Radar — Hệ điều hành & Tương tác người dùng|Windows]] x64 hỗ trợ tệp PDB. Dự án phát triển định dạng thông tin gỡ lỗi riêng RAD Debug Info (RDI) và RAD [[Radar — Công cụ lập trình & Tối ưu hóa hiệu năng|Linker]], dự kiến sẽ mở rộng sang hệ điều hành [[Radar — Phát hành máy chủ đồ họa X.Org Server 26.1.0|Linux]] và chuẩn DWARF.

---

## Nguồn (3)
- [[2026-10-14_radar_microsoftlitebox|microsoft/litebox]] · [link](https://github.com/microsoft/litebox)
- [[2026-10-09_radar_fabio-rovaiopen-ontologies|fabio-rovai/open-ontologies]] · [link](https://github.com/fabio-rovai/open-ontologies)
- [[2026-10-09_radar_EpicGamesraddebugger|EpicGames/raddebugger]] · [link](https://github.com/EpicGames/raddebugger)

## Liên quan
- [[Radar — Hạ Tầng Bảo Mật, Xác Thực Auth & CMS Mã Nguồn Mở]]