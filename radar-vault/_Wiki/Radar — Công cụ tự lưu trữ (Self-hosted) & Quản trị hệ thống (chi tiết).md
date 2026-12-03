---
type: note
tags: [type/radar, domain/tech, radar-kind/xu-hướng, radar-detail]
updated: 2026-12-03
status: draft
source_count: 12
---

# Công cụ tự lưu trữ (Self-hosted) & Quản trị hệ thống — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Công cụ tự lưu trữ (Self-hosted) & Quản trị hệ thống]] · 12 nguồn · 🗓 2026-12-03

## Tổng hợp đầy đủ

# KẾT QUẢ (bản đã tích hợp = giữ hết cũ + thêm mới):
- **Hạ tầng liên lạc và Năng suất tự chủ**:
  - [[Radar — Công cụ tự lưu trữ (Self-hosted) & Quản trị hệ thống|Mailflare]] tận dụng hạ tầng Cloudflare Email Routing để cung cấp dịch vụ email tự lưu trữ cho tên miền tùy chỉnh, xử lý email đi/đến, hỗ trợ chia sẻ hộp thư, tích hợp sẵn lịch làm việc, trang đặt lịch hẹn công cộng, và trợ lý AI hỗ trợ soạn thảo thư nháp qua giao thức MCP.
  - **WA-AKG** cung cấp giải pháp WhatsApp Gateway chuyên nghiệp, chuyển đổi tài khoản WhatsApp thành một RESTful API có thể lập trình với hơn 109 endpoint, hỗ trợ gửi tin nhắn theo lịch và tự động phản hồi/trả lời.
  - **WeFlow** tập trung vào việc xử lý dữ liệu WeChat cục bộ, cho phép người dùng giải mã hình ảnh, video, ngăn chặn rút lại tin nhắn, phân tích tần suất trò chuyện và xuất dữ liệu ra các định dạng phổ biến như HTML, [[Radar — Công cụ Năng suất và Quản lý tri thức cá nhân|Markdown]] hay [[Radar — Công cụ Xử lý Dữ liệu, Trích xuất và Giao dịch Tự động|JSON]].
- **Quản trị, Giám sát tập trung và Tối ưu hóa phần cứng**:
  - **Homarr** đơn giản hóa việc quản lý hạ tầng cá nhân, loại bỏ việc cấu hình YAML phức tạp bằng giao diện kéo thả trực quan. Công cụ này tích hợp sẵn hơn 40 dịch vụ phổ biến, hỗ trợ quản lý người dùng chi tiết qua OIDC/LDAP, cập nhật thời gian thực qua WebSockets và tRPC, đồng thời mã hóa dữ liệu nhạy cảm bằng AES-256-CBC.
  - **TaskView** hướng tới các đội ngũ phát triển phần mềm cần kiểm soát dữ liệu tuyệt đối, hỗ trợ tự động hóa quy trình qua API và webhook.
  - **esp32-c3-adblock** giải quyết bài toán giới hạn phần cứng bằng cách lưu trữ danh sách chặn hơn 140.000 tên miền dưới dạng các chuỗi hash FNV-1a 40-bit đã được sắp xếp ngay trên bộ nhớ flash của chip ESP32-C3 giá 2 USD. Phương pháp này giúp thiết bị thực hiện tìm kiếm nhị phân trong khoảng 10ms và chỉ tiêu tốn khoảng 50KB RAM, loại bỏ hoàn toàn yêu cầu về bộ nhớ PSRAM đắt đỏ.
- **Ứng dụng đời sống và Vận hành cá nhân**:
  - **openGym**: Công cụ theo dõi tập luyện tự lưu trữ hỗ trợ đăng nhập bằng passkey và hoạt động ngoại tuyến.
  - **Mealie**: Trình quản lý công thức nấu ăn và lập kế hoạch bữa ăn gia đình, hỗ trợ tự động nhập liệu từ URL.
  - **FounderOS**: Trung tâm điều hành doanh nghiệp một thành viên tích hợp sẵn cơ sở dữ liệu SQLite cục bộ và các phòng ban hỗ trợ bởi AI.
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
Xu hướng tự vận hành dịch vụ (Self-hosted) ghi nhận nhiều công cụ thiết thực. **Mailflare** (44) cho phép tự host hộp thư điện tử cá nhân/nhóm trên Cloudflare kết hợp Resend/AWS SES, tích hợp lịch làm việc và AI trợ lý. **WA-AKG** (59) biến tài khoản WhatsApp thành RESTful API tự host để tạo bot và tự động hóa tin nhắn dựa trên Next.js 15 và Baileys. **WeFlow** (58) hỗ trợ xem, trích xuất và phân tích dữ liệu tin nhắn WeChat hoàn toàn local.
Ở quy mô phần cứng siêu nhỏ, **esp32-c3-adblock** (38) biến bo mạch ESP32-C3 giá $2 thành thiết bị chặn quảng cáo DNS dạng Pi-hole. Nhờ lưu trữ 537.000 tên miền dưới dạng chuỗi băm 40-bit FNV-1a trong bộ nhớ flash, thiết bị chỉ tốn ~50 KB RAM để khớp dữ liệu trong 10 ms mà không cần PSRAM.
Về quản trị và làm việc nhóm, **FounderOS** (48) ra mắt bảng điều khiển nguồn mở dành cho mô hình kinh doanh một người vận hành, tích hợp các phòng ban AI đảm nhận công việc cụ thể. Trong khi đó, **Mattermost** (56) tiếp tục cập nhật nền tảng bảo mật cho collaboration, tích hợp nhắn tin, tự động hóa quy trình làm việc và cuộc gọi nội bộ trên hạ tầng tự quản lý.

## Nguồn (12)
- [[2026-10-07_radar_M-Abozaidesp32-c3-adblock|M-Abozaid/esp32-c3-adblock]] · [link](https://github.com/M-Abozaid/esp32-c3-adblock)
- [[2026-10-07_radar_DuarteSantos8openGym|DuarteSantos8/openGym]] · [link](https://github.com/DuarteSantos8/openGym)
- [[2026-10-06_radar_hieunc229mailflare|hieunc229/mailflare]] · [link](https://github.com/hieunc229/mailflare)
- [[2026-10-06_radar_BennettxaiFounderOS-DEMO|Bennettxai/FounderOS-DEMO]] · [link](https://github.com/Bennettxai/FounderOS-DEMO)
- [[2026-10-05_radar_mattermostmattermost|mattermost/mattermost]] · [link](https://github.com/mattermost/mattermost)
- [[2026-10-04_radar_zerx-labFluxDown|zerx-lab/FluxDown]] · [link](https://github.com/zerx-lab/FluxDown)
- [[2026-10-04_radar_hicccc77WeFlow|hicccc77/WeFlow]] · [link](https://github.com/hicccc77/WeFlow)
- [[2026-10-04_radar_mrifqidaffaadityaWA-AKG|mrifqidaffaaditya/WA-AKG]] · [link](https://github.com/mrifqidaffaaditya/WA-AKG)
- [[2026-10-02_radar_homarr-labshomarr|homarr-labs/homarr]] · [link](https://github.com/homarr-labs/homarr)
- [[2026-10-02_radar_qbittorrentsearch-plugins|qbittorrent/search-plugins]] · [link](https://github.com/qbittorrent/search-plugins)
- [[2026-09-30_radar_mealie-recipesmealie|mealie-recipes/mealie]] · [link](https://github.com/mealie-recipes/mealie)
- [[2026-09-29_radar_Gimanhtaskview-community|Gimanh/taskview-community]] · [link](https://github.com/Gimanh/taskview-community)
