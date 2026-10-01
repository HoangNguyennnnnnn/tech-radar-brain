---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
updated: '2026-10-01'
status: draft
source_count: 5
---

# Giải pháp tự lưu trữ (Self-hosting) và Quản trị máy chủ cá nhân — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Giải pháp tự lưu trữ (Self-hosting) và Quản trị máy chủ cá nhân]] · 5 nguồn · 🗓 2026-09-30

## Tổng hợp đầy đủ

- **Hệ điều hành và Quản lý máy chủ**: *umbrelOS 2.0* (dự kiến phát hành bản ổn định vào tháng 9/2026) là hệ điều hành máy chủ gia đình miễn phí, hỗ trợ các thiết bị Intel/AMD và Raspberry Pi 5, cho phép người dùng kiểm soát hoàn toàn dữ liệu cá nhân mà không phụ thuộc vào đám mây công cộng. *Nginx Proxy Manager* cung cấp một container Docker được xây dựng sẵn để chuyển tiếp lưu lượng truy cập đến các trang web nội bộ, tích hợp sẵn chứng chỉ SSL miễn phí từ Let's Encrypt thông qua giao diện quản trị Tabler trực quan.
- **Quản lý dự án và Bảo mật**: *TaskView* là nền tảng quản lý dự án tự lưu trữ dành cho các đội ngũ phát triển phần mềm nhỏ, hỗ trợ quy trình làm việc tùy chỉnh, tích hợp nhà phát triển và tự động hóa thông qua API/MCP. *OpenBao* (thuộc OpenSSF) là giải pháp mã nguồn mở dùng để quản lý, lưu trữ và phân phối các dữ liệu nhạy cảm như thông tin đăng nhập cơ sở dữ liệu, chứng chỉ và khóa bảo mật, hỗ trợ mã hóa trước khi ghi vào bộ nhớ lưu trữ vật lý.
- **Ứng dụng đời sống**: *Mealie* là trình quản lý công thức nấu ăn và lập kế hoạch bữa ăn tự lưu trữ, sử dụng backend RestAPI và frontend Vue, cho phép tự động nhập dữ liệu công thức từ URL và tạo danh sách mua sắm phân loại theo khu vực siêu thị.

## Nguồn (5)
- [[2026-09-30_radar_mealie-recipesmealie|mealie-recipes/mealie]] · [link](https://github.com/mealie-recipes/mealie)
- [[2026-09-29_radar_Gimanhtaskview-community|Gimanh/taskview-community]] · [link](https://github.com/Gimanh/taskview-community)
- [[2026-09-28_radar_getumbrelumbrel|getumbrel/umbrel]] · [link](https://github.com/getumbrel/umbrel)
- [[2026-09-27_radar_openbaoopenbao|openbao/openbao]] · [link](https://github.com/openbao/openbao)
- [[2026-09-27_radar_NginxProxyManagernginx-proxy-m|NginxProxyManager/nginx-proxy-manager]] · [link](https://github.com/NginxProxyManager/nginx-proxy-manager)

## Liên quan
- [[Radar — Công cụ Self-hosted & Tiện ích hệ thống]]