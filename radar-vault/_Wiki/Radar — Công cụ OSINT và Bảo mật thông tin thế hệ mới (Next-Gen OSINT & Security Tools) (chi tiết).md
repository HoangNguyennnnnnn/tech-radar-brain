---
source_count: 5
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: '2026-09-17'
---

# Công cụ OSINT và Bảo mật thông tin thế hệ mới (Next-Gen OSINT & Security Tools) — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Công cụ OSINT và Bảo mật thông tin thế hệ mới (Next-Gen OSINT & Security Tools)]] · 5 nguồn · 🗓 2026-08-10

## Tổng hợp đầy đủ

Lĩnh vực an ninh mạng và điều tra nguồn mở (OSINT) đang chứng kiến sự ra đời của các công cụ mạnh mẽ, trực quan hóa dữ liệu phức tạp và ứng dụng AI để giảm thiểu tỷ lệ cảnh báo giả. Dưới đây là thông tin tổng hợp về các công cụ nổi bật:

*   **[[Radar — Công cụ OSINT và Bảo mật thông tin thế hệ mới (Next-Gen OSINT & Security Tools)|Web-Check]]**: Công cụ [[Radar — Công cụ OSINT và Bảo mật thông tin thế hệ mới (Next-Gen OSINT & Security Tools)|OSINT]] mã nguồn mở "tất cả trong một", cho phép người dùng quét nhanh và phân tích sâu cấu trúc bên trong của một website bất kỳ để thu thập thông tin chi tiết về IP, chứng chỉ SSL, bản ghi DNS, cổng mở, vị trí máy chủ, cookie và các cấu hình bảo mật. Từ đó, công cụ giúp phát hiện các lỗ hổng bảo mật, các vector tấn công tiềm ẩn và tối ưu hóa bảo mật.
*   **Blackbird**: Công cụ nổi bật với khả năng tìm kiếm tài khoản dựa trên username hoặc email trên hơn 600 nền tảng (tích hợp dữ liệu từ dự án WhatsMyName). Điểm đặc biệt của Blackbird là việc tích hợp một công cụ AI miễn phí giúp phân tích, phác họa chân dung hành vi và kỹ thuật của đối tượng mà không chia sẻ dữ liệu nhạy cảm.
*   **Pangolin**: Nền tảng cung cấp giải pháp truy cập từ xa dựa trên giao thức WireGuard và danh tính (identity-based / identity-aware). Công cụ này sử dụng các đường hầm outbound, kết hợp tính năng reverse proxy và kỹ thuật duyệt NAT (NAT traversal) thông minh, giúp kết nối các mạng nội bộ nằm sau tường lửa nghiêm ngặt mà không cần IP tĩnh, IP công cộng hay mở cổng công khai.
*   **Legendary OSINT**: Danh bạ tài nguyên khổng lồ và là thư mục tuyển chọn các công cụ, tài nguyên OSINT từ nhiều nguồn công khai. Danh bạ này tổng hợp các công cụ điều tra từ mạng xã hội, hàng không, hàng hải cho đến phân tích [[Radar — An ninh mạng- Sự cố Rò rỉ, Mã độc & Tội phạm Công nghệ|mã độc]] và rò rỉ dữ liệu, hỗ trợ đắc lực cho các nhà phân tích tình báo đe dọa (CTI) và điều tra viên.
*   **witr**: Công cụ dòng lệnh (CLI + TUI) giúp hiển thị tường minh nguồn gốc của một tiến trình đang chạy trên hệ thống (ví dụ: được khởi chạy bởi supervisor, container hay shell nào), đồng thời hỗ trợ xuất dữ liệu dưới dạng [[Radar — Công cụ Xử lý Dữ liệu, Trích xuất và Giao dịch Tự động|JSON]] máy đọc được.

## Nguồn (5)
- [[2026-08-09_radar_lissy93web-check|lissy93/web-check]] · [link](https://github.com/lissy93/web-check)
- [[2026-08-09_radar_fosrlpangolin|fosrl/pangolin]] · [link](https://github.com/fosrl/pangolin)
- [[2026-08-08_radar_pranshuparmarwitr|pranshuparmar/witr]] · [link](https://github.com/pranshuparmar/witr)
- [[2026-08-08_radar_p1ngul1n0blackbird|p1ngul1n0/blackbird]] · [link](https://github.com/p1ngul1n0/blackbird)
- [[2026-08-08_radar_K2SOsintLegendary_OSINT|K2SOsint/Legendary_OSINT]] · [link](https://github.com/K2SOsint/Legendary_OSINT)

## Liên quan
- [[Radar — Công cụ và Nền tảng Giám sát & Cảnh báo]]
- [[Radar — Công cụ và Nền tảng Nghiên cứu & Phân tích]]
- [[Radar — Công cụ OSINT & Kiểm thử Bảo mật Tự động]]