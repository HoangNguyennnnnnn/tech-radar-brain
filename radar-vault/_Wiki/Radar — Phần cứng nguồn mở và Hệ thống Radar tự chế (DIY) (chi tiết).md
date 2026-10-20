---
source_count: 4
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-08-20
---

# Phần cứng nguồn mở và Hệ thống Radar tự chế (DIY) — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Phần cứng nguồn mở và Hệ thống Radar tự chế (DIY)]] · 4 nguồn · 🗓 2026-08-20

## Tổng hợp đầy đủ

Dưới đây là bản cập nhật tích hợp đầy đủ thông tin cũ và mới theo đúng các yêu cầu của bạn:

- **Hệ thống Radar mảng pha [[Radar — Phần cứng nguồn mở và Hệ thống Radar tự chế (DIY)|AERIS-10]]**: 
  - Dự án nhằm dân chủ hóa công nghệ radar bằng cách cung cấp toàn bộ sơ đồ nguyên lý, bố cục PCB và phần mềm cho hệ thống radar mảng pha LFM xung 10.5 GHz.
  - Hệ thống hỗ trợ quét và điều khiển búp sóng điện tử góc ±45° (cả phương vị và góc tà), xử lý tín hiệu trực tiếp trên FPGA tích hợp (nén xung, Doppler FFT, MTI, CFAR).
  - Hệ thống có hai phiên bản:
    - **AERIS-10N (Nexus)**: Tầm hoạt động 3km, sử dụng mảng anten patch 8x16.
    - **AERIS-10E (Extended)**: Tầm hoạt động 20km, sử dụng mảng ống dẫn sóng khe 32x16.

- **Ứng dụng Radar trong thể thao (`OpenFlight`)**: 
  - `OpenFlight` là dự án màn hình giám sát golf nguồn mở tự chế.
  - Hệ thống đo lường các thông số bao gồm: tốc độ bóng (từ 35-200 mph với độ chính xác/sai số ±0.5%), tốc độ gậy, hệ số smash, góc phóng và khoảng cách bay.
  - Phần cứng gồm radar Doppler OPS243-A kết hợp tùy chọn radar góc TI IWR6843, chạy trên Raspberry Pi 5 kết hợp màn hình cảm ứng 7 inch và cảm biến âm thanh va chạm (kích hoạt cú đánh).
  - Tổng chi phí dao động từ $400 đến $556.

- **Phần cứng hiển thị giá rẻ ("Cheap Yellow Display" - CYD)**: 
  - "Cheap Yellow Display" (CYD) là tên gọi cộng đồng đặt cho board mạch/module ESP32-2432S028R tích hợp màn hình LCD cảm ứng điện trở 2.8 inch (320x240), khe cắm thẻ SD và LED với giá chỉ khoảng $15.
  - Dự án tập trung xây dựng tài liệu hướng dẫn chất lượng cao và thư viện phần mềm chuẩn hóa để giúp người mới bắt đầu dễ dàng tiếp cận mà không cần hàn mạch.

- **Nền tảng cảm biến WiFi RuView**: 
  - Nền tảng cảm biến WiFi chuyển đổi sóng vô tuyến thành thông tin không gian.
  - Thiết bị có khả năng phát hiện người, đo nhịp thở/tim, và theo dõi chuyển động xuyên tường mà không xâm phạm quyền riêng tư.
  - Tích hợp sẵn với Home Assistant (qua giao thức MQTT), Apple Home, Google Home và Amazon Alexa dưới dạng một Matter Bridge.

## Nguồn (4)
- [[2026-08-20_radar_ruvnetRuView|ruvnet/RuView]] · [link](https://github.com/ruvnet/RuView)
- [[2026-08-19_radar_jewbetchaopenflight|jewbetcha/openflight]] · [link](https://github.com/jewbetcha/openflight)
- [[2026-08-19_radar_NawfalMotii79PLFM_RADAR|NawfalMotii79/PLFM_RADAR]] · [link](https://github.com/NawfalMotii79/PLFM_RADAR)
- [[2026-08-18_radar_witnessmenowESP32-Cheap-Yellow|witnessmenow/ESP32-Cheap-Yellow-Display]] · [link](https://github.com/witnessmenow/ESP32-Cheap-Yellow-Display)