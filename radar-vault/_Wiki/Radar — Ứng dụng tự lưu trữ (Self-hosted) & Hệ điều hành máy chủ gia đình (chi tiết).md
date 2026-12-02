---
type: note
tags: [type/radar, domain/tech, radar-kind/thông-tin, radar-detail]
updated: 2026-12-03
status: draft
source_count: 10
---

# Ứng dụng tự lưu trữ (Self-hosted) & Hệ điều hành máy chủ gia đình — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Ứng dụng tự lưu trữ (Self-hosted) & Hệ điều hành máy chủ gia đình]] · 10 nguồn · 🗓 2026-12-03

## Tổng hợp đầy đủ

- **[[Radar — Ứng dụng tự lưu trữ (Self-hosted) & Hệ điều hành máy chủ gia đình|umbrelOS 2.0]]**: Hệ điều hành máy chủ gia đình (home server OS) miễn phí giúp người dùng tự lưu trữ hơn 300 ứng dụng từ Umbrel App Store mà không cần thông qua đám mây của bên thứ ba. Phiên bản 2.0 beta hiện đã có thể tải xuống hoặc cập nhật từ phiên bản 1.7.4.
- **WeFlow**: Ứng dụng cục bộ (local-first) giúp xem, phân tích và xuất lịch sử trò chuyện WeChat theo thời gian thực. Hỗ trợ giải mã hình ảnh, video, Live Photo trong Moments; phân tích thống kê nhóm chat; tạo báo cáo năm; và cung cấp giao diện HTTP API (cổng 5031) cho nhà phát triển.
- **WA-AKG**: Hệ thống tự động hóa và cổng kết nối WhatsApp đa phiên (multi-session) tự lưu trữ. Được xây dựng bằng Next.js 15, React và thư viện Baileys, cung cấp hơn 109 endpoint API chuẩn OpenAPI/Swagger để lập trình bot hoặc hệ thống chăm sóc khách hàng.
- **Mattermost**: Nền tảng cộng tác mã nguồn mở tự lưu trữ dành cho toàn bộ vòng đời phát triển phần mềm (SDLC), viết bằng Go và React, tích hợp AI và tự động hóa quy trình công việc.
- **Homarr**: Bảng điều khiển hiện đại, dễ sử dụng cho các ứng dụng tự lưu trữ. Không yêu cầu cấu hình YAML, sử dụng hệ thống lưới kéo thả, hỗ trợ mã hóa dữ liệu bằng BCrypt và AES-256-CBC, cập nhật thời gian thực qua WebSockets.
- **TaskView**: Nền tảng quản lý dự án và công việc tự lưu trữ dành cho các đội ngũ phát triển phần mềm nhỏ, hỗ trợ tích hợp nhà phát triển, phân tích và tự động hóa qua API, webhooks và MCP.
- **Mealie**: Trình quản lý công thức nấu ăn và lập kế hoạch bữa ăn tự lưu trữ với backend RestAPI và frontend Vue, hỗ trợ nhập công thức tự động từ URL và dịch thuật hơn 35 ngôn ngữ.
Dưới đây là bản tổng hợp tin công nghệ đã được cập nhật và tích hợp đầy đủ thông tin mới theo đúng các yêu cầu:
# TỔNG HỢP TIN CÔNG NGHỆ
- **Xu hướng Tự vận hành ([[Radar — Ứng dụng tự lưu trữ (Self-hosted) & Hệ điều hành máy chủ gia đình|Self-hosting]])**:
    - Phong trào tự vận hành dịch vụ ([[Radar — Ứng dụng tự lưu trữ (Self-hosted) & Hệ điều hành máy chủ gia đình|self-hosting]]) và làm chủ dữ liệu cá nhân đang ngày càng trở nên dễ tiếp cận hơn đối với người dùng phổ thông nhờ các hệ điều hành và công cụ quản lý trực quan, cho phép thay thế hoàn toàn các dịch vụ SaaS thương mại bằng các giải pháp tự lưu trữ an toàn và bảo mật.
- **Hệ điều hành và Quản lý máy chủ**:
    - *[[Radar — Ứng dụng tự lưu trữ (Self-hosted) & Hệ điều hành máy chủ gia đình|umbrelOS 2.0]]* là hệ điều hành máy chủ gia đình miễn phí, cho phép biến bất kỳ máy tính cũ, mini PC, thiết bị Intel/AMD, Raspberry Pi (bao gồm Raspberry Pi 5) hay máy ảo nào thành một đám mây cá nhân an toàn, giúp người dùng kiểm soát hoàn toàn dữ liệu cá nhân mà không phụ thuộc vào đám mây công cộng. Phiên bản này hiện đang trong giai đoạn thử nghiệm (beta), dự kiến phát hành bản ổn định vào ngày 22/09/2026 và cung cấp quyền truy cập, hỗ trợ cài đặt nhanh hơn 300 ứng dụng trong cửa hàng tích hợp (Umbrel App Store).
    - *Nginx Proxy Manager* cung cấp một container Docker được xây dựng sẵn để dễ dàng chuyển tiếp lưu lượng truy cập đến các trang web nội bộ hoặc máy chủ gia đình, thiết lập reverse proxy (chuyển tiếp tên miền), cấu hình danh sách truy cập (Access Lists) và tự động gia hạn hoặc chấm dứt SSL (Let's Encrypt hoặc chứng chỉ tùy chỉnh) thông qua giao diện quản trị Tabler trực quan chạy trên Docker mà không cần kiến thức chuyên sâu về Nginx. Lưu ý: Phiên bản 2.14+ đã ngừng hỗ trợ kiến trúc armv7 do Node.js ngừng hỗ trợ armhf.
    - *Homarr* là trình quản lý bảng điều khiển (dashboard) hiện đại giúp quản lý tập trung các dịch vụ tự vận hành, nổi bật với hệ thống lưới kéo thả tùy biến cao, không yêu cầu cấu hình YAML phức tạp. Công cụ hỗ trợ quản lý người dùng chi tiết (OIDC/LDAP), mã hóa an toàn bằng BCrypt và AES-256-CBC, cập nhật widget thời gian thực qua WebSockets/tRPC/Redis, tích hợp sẵn hơn 40 ứng dụng phổ biến và hơn 11.000 biểu tượng.
- **Quản lý dự án và Bảo mật**:
    - *TaskView* là nền tảng quản lý dự án và tác vụ tự lưu trữ (source-available) tinh gọn dành cho các đội ngũ phát triển phần mềm nhỏ muốn thay thế các dịch vụ SaaS thương mại, hướng tới tính minh bạch và quyền sở hữu dữ liệu. Nền tảng hỗ trợ quy trình làm việc tùy chỉnh, theo dõi phụ thuộc, tích hợp nhà phát triển và tự động hóa vận hành thông qua API, webhooks và giao thức MCP cho [[AI Agent]].
    - *OpenBao* (một dự án quản trị mở thuộc OpenSSF dưới sự quản trị của cộng đồng) là giải pháp mã nguồn mở dùng để quản lý, lưu trữ và phân phối các dữ liệu nhạy cảm như thông tin đăng nhập cơ sở dữ liệu, API key, chứng chỉ số và khóa bảo mật, hỗ trợ mã hóa an toàn trước khi ghi xuống đĩa, cơ sở dữ liệu hoặc bộ nhớ lưu trữ vật lý.
- **Ứng dụng đời sống và Quản lý dữ liệu**:
    - *Mealie* là trình quản lý công thức nấu ăn và lập kế hoạch bữa ăn tự lưu trữ cho gia đình, sử dụng backend RestAPI và frontend Vue. Người dùng có thể tự động nhập dữ liệu công thức từ URL hoặc nhập thủ công, tạo danh sách mua sắm phân loại theo khu vực siêu thị và xuất bản sách nấu ăn cá nhân.
    - *Lap* là trình quản lý ảnh cục bộ, mã nguồn mở, tập trung vào quyền riêng tư và bảo mật cho các thư viện ảnh gia đình lớn. Ứng dụng hoạt động trực tiếp trên các thư mục hiện có mà không khóa dữ liệu trong cơ sở dữ liệu đóng; các tính năng tìm kiếm thông minh bằng AI, nhận diện khuôn mặt và gắn thẻ tự động đều chạy ngoại tuyến (offline) 100% trực tiếp trên thiết bị của người dùng.

## Nguồn (10)
- [[2026-10-05_radar_mattermostmattermost|mattermost/mattermost]] · [link](https://github.com/mattermost/mattermost)
- [[2026-10-04_radar_hicccc77WeFlow|hicccc77/WeFlow]] · [link](https://github.com/hicccc77/WeFlow)
- [[2026-10-04_radar_mrifqidaffaadityaWA-AKG|mrifqidaffaaditya/WA-AKG]] · [link](https://github.com/mrifqidaffaaditya/WA-AKG)
- [[2026-10-02_radar_homarr-labshomarr|homarr-labs/homarr]] · [link](https://github.com/homarr-labs/homarr)
- [[2026-09-30_radar_mealie-recipesmealie|mealie-recipes/mealie]] · [link](https://github.com/mealie-recipes/mealie)
- [[2026-09-29_radar_Gimanhtaskview-community|Gimanh/taskview-community]] · [link](https://github.com/Gimanh/taskview-community)
- [[2026-09-28_radar_getumbrelumbrel|getumbrel/umbrel]] · [link](https://github.com/getumbrel/umbrel)
- [[2026-09-27_radar_openbaoopenbao|openbao/openbao]] · [link](https://github.com/openbao/openbao)
- [[2026-09-27_radar_NginxProxyManagernginx-proxy-m|NginxProxyManager/nginx-proxy-manager]] · [link](https://github.com/NginxProxyManager/nginx-proxy-manager)
- [[2026-09-26_radar_julyx10lap|julyx10/lap]] · [link](https://github.com/julyx10/lap)
