---
source_count: 3
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-08-19
---

# Phần cứng nguồn mở và Hệ thống Radar tự chế (DIY) — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Phần cứng nguồn mở và Hệ thống Radar tự chế (DIY)]] · 3 nguồn · 🗓 2026-08-19

## Tổng hợp đầy đủ

- **Hệ thống Radar mảng pha [[Radar — Phần cứng nguồn mở và Hệ thống Radar tự chế (DIY)|AERIS-10]]**: Dự án nhằm dân chủ hóa công nghệ radar bằng cách cung cấp toàn bộ sơ đồ nguyên lý, bố cục PCB và phần mềm cho hệ thống radar mảng pha LFM xung 10.5 GHz. Hệ thống có hai phiên bản: AERIS-10N (tầm hoạt động 3km, mảng anten patch 8x16) và AERIS-10E (tầm hoạt động 20km, mảng ống dẫn sóng khe 32x16). Hệ thống hỗ trợ quét chùm tia điện tử ±45° và xử lý tín hiệu trực tiếp trên FPGA (nén xung, Doppler FFT, MTI, CFAR).
- **Ứng dụng Radar trong thể thao**: `OpenFlight` là thiết bị đo thông số golf tự chế sử dụng radar Doppler OPS243-A (đo tốc độ bóng từ 35-200 mph với độ chính xác ±0.5%) kết hợp tùy chọn radar góc TI IWR6843. Hệ thống chạy trên Raspberry Pi 5 kết hợp màn hình cảm ứng 7 inch và cảm biến âm thanh va chạm, tổng chi phí dao động từ $400 đến $556.
- **Phần cứng hiển thị giá rẻ**: "Cheap Yellow Display" (CYD) là tên gọi cộng đồng đặt cho module ESP32-2432S028R tích hợp màn hình LCD cảm ứng điện trở 2.8 inch (320x240), khe cắm thẻ SD và LED với giá chỉ khoảng $15. Dự án tập trung xây dựng tài liệu hướng dẫn và thư viện phần mềm chuẩn hóa để giúp người mới bắt đầu dễ dàng tiếp cận mà không cần hàn mạch.

## Nguồn (3)
- [[2026-08-19_radar_jewbetchaopenflight|jewbetcha/openflight]] · [link](https://github.com/jewbetcha/openflight)
- [[2026-08-19_radar_NawfalMotii79PLFM_RADAR|NawfalMotii79/PLFM_RADAR]] · [link](https://github.com/NawfalMotii79/PLFM_RADAR)
- [[2026-08-18_radar_witnessmenowESP32-Cheap-Yellow|witnessmenow/ESP32-Cheap-Yellow-Display]] · [link](https://github.com/witnessmenow/ESP32-Cheap-Yellow-Display)