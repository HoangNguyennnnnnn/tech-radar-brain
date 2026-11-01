---
type: note
source_count: 12
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
updated: '2026-11-01'
---

# Công cụ tự lưu trữ (Self-hosted) & Quản trị hệ thống — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Công cụ tự lưu trữ (Self-hosted) & Quản trị hệ thống]] · 12 nguồn · 🗓 2026-10-07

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

## Liên quan
- [[Radar — Hệ thống Email Tự lưu trữ]]
- [[Radar — Ứng dụng Tự lưu trữ (Self-hosted) và Quản trị Cá nhân]]