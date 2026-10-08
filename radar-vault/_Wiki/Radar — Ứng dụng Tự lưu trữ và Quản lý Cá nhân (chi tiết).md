---
source_count: 8
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-10-08
---

# Ứng dụng Tự lưu trữ và Quản lý Cá nhân — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Ứng dụng Tự lưu trữ và Quản lý Cá nhân]] · 8 nguồn · 🗓 2026-10-08

## Tổng hợp đầy đủ

- **Homarr**: Giải pháp quản lý ứng dụng tự lưu trữ không cần cấu hình YAML phức tạp. Hệ thống mã hóa dữ liệu bằng BCrypt và AES-256-CBC, cập nhật widget thời gian thực qua WebSockets/tRPC/Redis và tích hợp sẵn kho biểu tượng hơn 11.000 icon.
- **FounderOS**: Một hệ điều hành cá nhân chạy cục bộ trên Node 22 và SQLite. Bản demo mã nguồn mở đi kèm dữ liệu giả lập thực tế, cho phép quản lý truyền thông, phễu khách hàng, tài chính và phân công công việc cho các [[AI Agent]] chuyên biệt.
- **Hệ thống liên lạc tự lưu trữ**:
  - **Mailflare**: Chạy trực tiếp trên tài khoản Cloudflare của người dùng, hỗ trợ gửi/nhận thư qua Resend hoặc AWS SES, tích hợp lịch trình, trang đặt lịch hẹn và trợ lý AI qua cổng MCP.
  - **WA-AKG**: Cổng tự động hóa WhatsApp chuyên nghiệp xây dựng trên Next.js 15, Baileys và Prisma, cung cấp hơn 109 endpoint API để lên lịch tin nhắn, tự động trả lời và tích hợp Webhook.
- **Sức khỏe và Đời sống**:
  - **openGym**: Ứng dụng theo dõi tập luyện thể hình và cân nặng tự lưu trữ qua Docker Compose. Hỗ trợ đăng nhập bằng passkey, hoạt động ngoại tuyến (offline-first) và sở hữu thư viện hơn 1.300 bài tập có hoạt ảnh minh họa.
  - **Mealie**: Trình quản lý công thức nấu ăn và lên kế hoạch thực đơn gia đình sử dụng backend REST API và frontend Vue, hỗ trợ tự động nhập công thức từ URL và dịch thuật hơn 35 ngôn ngữ.
- **Bảo mật dữ liệu cá nhân**:
  - **WeFlow**: Ứng dụng chạy hoàn toàn cục bộ trên Windows, macOS và Linux giúp xem, phân tích và xuất lịch sử trò chuyện WeChat. WeFlow hỗ trợ giải mã hình ảnh, video, khoảnh khắc trực tiếp, ngăn chặn tin nhắn bị rút lại và cung cấp cổng HTTP API cục bộ cho nhà phát triển.
  - **Mattermost**: Nền tảng cộng tác an toàn mã nguồn mở viết bằng Go và React, chạy dưới dạng một tệp nhị phân Linux duy nhất kết nối với cơ sở dữ liệu PostgreSQL.

---

## Nguồn (8)
- [[2026-10-06_radar_hieunc229mailflare|hieunc229/mailflare]] · [link](https://github.com/hieunc229/mailflare)
- [[2026-10-07_radar_DuarteSantos8openGym|DuarteSantos8/openGym]] · [link](https://github.com/DuarteSantos8/openGym)
- [[2026-10-06_radar_BennettxaiFounderOS-DEMO|Bennettxai/FounderOS-DEMO]] · [link](https://github.com/Bennettxai/FounderOS-DEMO)
- [[2026-10-05_radar_mattermostmattermost|mattermost/mattermost]] · [link](https://github.com/mattermost/mattermost)
- [[2026-10-04_radar_hicccc77WeFlow|hicccc77/WeFlow]] · [link](https://github.com/hicccc77/WeFlow)
- [[2026-10-04_radar_mrifqidaffaadityaWA-AKG|mrifqidaffaaditya/WA-AKG]] · [link](https://github.com/mrifqidaffaaditya/WA-AKG)
- [[2026-10-02_radar_homarr-labshomarr|homarr-labs/homarr]] · [link](https://github.com/homarr-labs/homarr)
- [[2026-09-30_radar_mealie-recipesmealie|mealie-recipes/mealie]] · [link](https://github.com/mealie-recipes/mealie)