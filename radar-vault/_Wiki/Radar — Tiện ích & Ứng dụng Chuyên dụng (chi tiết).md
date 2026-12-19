---
source_count: 15
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: '2026-10-19'
---

# Tiện ích & Ứng dụng Chuyên dụng — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Tiện ích & Ứng dụng Chuyên dụng]] · 15 nguồn · 🗓 2026-10-12

## Tổng hợp đầy đủ

Trong thế giới công nghệ, luôn có chỗ cho các ứng dụng và tiện ích chuyên dụng, giải quyết các nhu cầu cụ thể của người dùng, từ giải trí, quản lý hệ thống đến bảo mật và tài chính.

**Giải pháp Phần cứng & Giải trí:**
- `PlxNative` (2) là client Plex không chính thức, nhanh cho TV LG webOS, được viết bằng Rust. Nó cung cấp giao diện 60 fps và hỗ trợ 4K HEVC/Dolby Vision mà không cần sử dụng Chromium, giải quyết vấn đề hiệu suất của ứng dụng Plex chính thức.
- `slot` (3) là CFW (Custom Firmware) tùy chỉnh, tập trung vào Game Boy cho Anbernic RG SP, chỉ hỗ trợ các tựa GBA, GBC, GB. Giao diện người dùng được tạo bởi Claude Opus.
- `ALVR` (36) là một fork của ALVR, cho phép stream game VR từ PC sang headset qua Wi-Fi. Nó hỗ trợ nhiều loại headset phổ biến như Apple Vision Pro, Quest, Pico, Vive Focus, yêu cầu PC cấu hình cao và GPU chuyên dụng.
- `AnyPS5` (41) là công cụ tự động port các file thực thi PS5 sang Linux và Windows. Nó bao gồm một relinker chuyển đổi executable sang định dạng native của hệ thống đích và triển khai các thư viện prx hệ thống, không cần giả lập.
- `ok-wuthering-waves` (42) là chương trình tự động hóa game Wuthering Waves dựa trên nhận diện hình ảnh, hỗ trợ chạy nền thông qua mô phỏng giao diện người dùng Windows, không đọc bộ nhớ hay sửa đổi file game.
- `F1 Race Replay` (22) là công cụ trực quan hóa và phân tích dữ liệu cuộc đua F1 tương tác bằng Python, cho phép xem lại cuộc đua với vị trí tay đua theo thời gian thực, trực quan hóa Safety Car và phân tích telemetry.

**Quản lý File & Hệ thống:**
- `VERT` (12) là tiện ích chuyển đổi file mã nguồn mở, hoàn toàn cục bộ, sử dụng WebAssembly để chuyển đổi ảnh, âm thanh, tài liệu, video ngay trên thiết bị của người dùng, hỗ trợ hơn 250 định dạng file.
- `MangoDisk` (26) là công cụ dọn dẹp ổ đĩa và phân tích không gian an toàn cho macOS, Windows và Linux. Nó có các tính năng như dọn dẹp file trùng lặp, gỡ cài đặt ứng dụng, quản lý khởi động, tối ưu hóa hệ thống và dọn dẹp cache của các mô hình AI.
- `ALEAPP` (14) là công cụ phân tích sự kiện và protobuf log Android (Android Logs Events And Protobuf Parser), hữu ích cho pháp y kỹ thuật số, cung cấp các bản phát hành dựng sẵn cho Windows, macOS và Linux.
- `OpenCore Legacy Patcher` (38) là dự án Python cho phép cài đặt và sử dụng macOS Big Sur và các phiên bản mới hơn trên các máy Mac không được Apple hỗ trợ, bao gồm các tính năng như cập nhật OTA native và tăng tốc đồ họa.

**Bảo mật & Mạng:**
- `esp32-c3-adblock` (45) là một ad-blocker DNS kiểu Pi-hole chạy trên ESP32-C3 giá rẻ (chỉ $2, không cần PSRAM). Nó lưu trữ 537k tên miền dưới dạng hash 40-bit trong flash và tìm kiếm nhị phân, cung cấp giải pháp chặn quảng cáo hiệu quả với chi phí thấp.
- `Shodan Python` (43) là thư viện Python chính thức cho Shodan, công cụ tìm kiếm các thiết bị kết nối Internet. Nó cung cấp API để tìm kiếm Shodan, tra cứu IP nhanh/hàng loạt, hỗ trợ Streaming API, cảnh báo mạng và tải dữ liệu hàng loạt.

**Tài chính & Kinh doanh:**
- `HftBacktest` (44) là công cụ backtesting và bot giao dịch tần số cao, mã nguồn mở, được thiết kế để phát triển các chiến lược giao dịch tần số cao và tạo lập thị trường. Nó tính đến lệnh giới hạn, vị trí hàng đợi và độ trễ, sử dụng dữ liệu tick đầy đủ.
- `TradingView-API` (52) là API không chính thức để lấy dữ liệu chứng khoán thời gian thực từ TradingView, cho phép xây dựng các công cụ phân tích thị trường, lấy dữ liệu nến và báo giá.

**Ứng dụng Cá nhân & Chuyên nghiệp:**
- `openGym` (47) là trình theo dõi tập luyện và cân nặng tự host, cho phép người dùng sở hữu dữ liệu của mình. Nó giúp lên kế hoạch tập luyện, ghi lại các buổi tập và theo dõi các nhóm cơ được tập luyện, mệt mỏi hoặc mất cơ.
- `Open Ontologies` (30) là công cụ lập kế hoạch, áp dụng và hoàn tác các thay đổi đối với ontology sản xuất. Nó cung cấp báo cáo tác động và bằng chứng có thể kiểm tra bởi kiểm toán viên, được viết bằng Rust.
- `PhotoSuite` (28) là trình chỉnh sửa ảnh desktop được viết hoàn toàn bằng Rust, trung thành với Adobe Photoshop cổ điển và tương thích native với PSD/PSB, được xây dựng trên engine PhotoCraft mã nguồn mở.

## Nguồn (15)
- [[2026-10-12_radar_GLinnik21plx-native|GLinnik21/plx-native]] · [link](https://github.com/GLinnik21/plx-native)
- [[2026-10-12_radar_BrandonKowalskislot|BrandonKowalski/slot]] · [link](https://github.com/BrandonKowalski/slot)
- [[2026-10-11_radar_VERT-shVERT|VERT-sh/VERT]] · [link](https://github.com/VERT-sh/VERT)
- [[2026-10-10_radar_abrignoniALEAPP|abrignoni/ALEAPP]] · [link](https://github.com/abrignoni/ALEAPP)
- [[2026-10-10_radar_IAmTomShawf1-race-replay|IAmTomShaw/f1-race-replay]] · [link](https://github.com/IAmTomShaw/f1-race-replay)
- [[2026-10-09_radar_harry0703MangoDisk|harry0703/MangoDisk]] · [link](https://github.com/harry0703/MangoDisk)
- [[2026-10-09_radar_eolixphotosuite|eolix/photosuite]] · [link](https://github.com/eolix/photosuite)
- [[2026-10-09_radar_fabio-rovaiopen-ontologies|fabio-rovai/open-ontologies]] · [link](https://github.com/fabio-rovai/open-ontologies)
- [[2026-10-07_radar_alvr-orgALVR|alvr-org/ALVR]] · [link](https://github.com/alvr-org/ALVR)
- [[2026-10-07_radar_dortaniaOpenCore-Legacy-Patche|dortania/OpenCore-Legacy-Patcher]] · [link](https://github.com/dortania/OpenCore-Legacy-Patcher)
- [[2026-10-07_radar_boykopovarAnyPS5|boykopovar/AnyPS5]] · [link](https://github.com/boykopovar/AnyPS5)
- [[2026-10-06_radar_ok-oldkingok-wuthering-waves|ok-oldking/ok-wuthering-waves]] · [link](https://github.com/ok-oldking/ok-wuthering-waves)
- [[2026-10-07_radar_achilleanshodan-python|achillean/shodan-python]] · [link](https://github.com/achillean/shodan-python)
- [[2026-10-06_radar_nkaz001hftbacktest|nkaz001/hftbacktest]] · [link](https://github.com/nkaz001/hftbacktest)
- [[2026-10-07_radar_M-Abozaidesp32-c3-adblock|M-Abozaid/esp32-c3-adblock]] · [link](https://github.com/M-Abozaid/esp32-c3-adblock)

## Liên quan
- [[Radar — Ứng dụng Đa phương tiện, Giao diện Tài chính & Dự án Phần cứng Độc đáo]]
- [[Radar — Trình Phát Đa Phương Tiện & Tiện Ích Đồ Họa Desktop]]