---
source_count: 18
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-12-03
---

# Tiện ích đa phương tiện & Phần cứng — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Tiện ích đa phương tiện & Phần cứng]] · 18 nguồn · 🗓 2026-12-03

## Tổng hợp đầy đủ

Nhóm này bao gồm các công cụ thực dụng: **LosslessCut** (xử lý video không tái mã hóa), **Umi-OCR** (nhận diện văn bản ngoại tuyến), và **PlxNative** (client Plex tối ưu cho LG TV). Đáng chú ý là **ZLUDA** (cho phép chạy ứng dụng CUDA trên phần cứng không phải NVIDIA) và **Velxio** (giả lập phần cứng nhúng trong trình duyệt). Các dự án như **LingBot-Map** ứng dụng AI vào tái tạo 3D thời gian thực, cho thấy khả năng xử lý dữ liệu hình ảnh phức tạp ngay trên thiết bị người dùng.
Tổng hợp các công cụ tiện ích phần mềm đa nền tảng:
- **Giao diện & Tùy biến:** Bloom (Bài 3) thay thế thanh taskbar và thêm notch tương tác vật lý sống động cho Windows. Tiny11 Builder (Bài 46) giúp tạo ISO Windows 11 tinh chỉnh gọn nhẹ.
- **Phim ảnh & Giải trí:** LosslessCut (Bài 15) hỗ trợ cắt ghép video cực nhanh không mất chất lượng qua [[Radar — Công cụ Chỉnh sửa Video-Audio Lossless|FFmpeg]]. Jasna (Bài 28) khôi phục video/ảnh bị mờ/mosaic bằng GPU. LibreTV (Bài 43) là nền tảng xem/tìm kiếm video truyền hình IPTV dựng bằng Next.js 15.
- **Công cụ mạng & Dịch vụ:** Redlib (Bài 8) là frontend bảo mật cho Reddit viết bằng Rust (không JS, không tracking). LinkSwift (Bài 29) giúp lấy link tải trực tiếp cho 9 dịch vụ lưu trữ cloud Trung Quốc. PriceAI (Bài 40) hỗ trợ so sánh giá cước API và dịch vụ đăng ký AI.
- **Lập trình & Phần cứng:** OpenTerminal (Bài 44) cung cấp giao diện theo dõi tài chính/chứng khoán chuẩn Terminal từ dữ liệu công khai miễn phí. UniFi Toolkit (Bài 45) giúp quản lý mạng [[Radar — Nền tảng truy cập từ xa UniFi Remote và Hardware KVM của Ubiquiti|Ubiquiti]]. Xtool (Bài 49) cho phép build/deploy ứng dụng [[Radar — Giải pháp Ký Tài liệu Mở & Kiểm tra Tuân thủ Cửa hàng Ứng dụng|iOS]] bằng [[Radar — Công cụ Phát triển & Nền tảng Hệ thống|SwiftPM]] trên Linux/[[Radar — Hệ điều hành & Tương tác người dùng|Windows]]. ZLUDA (Bài 48) tiếp tục duy trì lớp dịch cho phép chạy ứng dụng [[Radar — Tối ưu hóa Mô hình AI, Quantization và Kernel GPU|CUDA]] trên GPU không phải của [[NVIDIA]].
---

## Nguồn (18)
- [[2026-10-22_radar_mifilossless-cut|mifi/lossless-cut]] · [link](https://github.com/mifi/lossless-cut)
- [[2026-10-20_radar_clarationimpactor|claration/impactor]] · [link](https://github.com/claration/impactor)
- [[2026-10-20_radar_NVlabsASPIRE|NVlabs/ASPIRE]] · [link](https://github.com/NVlabs/ASPIRE)
- [[2026-10-20_radar_Kruk2jasna|Kruk2/jasna]] · [link](https://github.com/Kruk2/jasna)
- [[2026-10-18_radar_hmjz100LinkSwift|hmjz100/LinkSwift]] · [link](https://github.com/hmjz100/LinkSwift)
- [[2026-10-18_radar_pollen-roboticsmicroduck|pollen-robotics/microduck]] · [link](https://github.com/pollen-robotics/microduck)
- [[2026-10-17_radar_SegFault42HeliosGen|SegFault42/HeliosGen]] · [link](https://github.com/SegFault42/HeliosGen)
- [[2026-10-17_radar_LibreSparkLibreTV|LibreSpark/LibreTV]] · [link](https://github.com/LibreSpark/LibreTV)
- [[2026-10-17_radar_ErTasselliOpenTerminal|ErTasselli/OpenTerminal]] · [link](https://github.com/ErTasselli/OpenTerminal)
- [[2026-10-17_radar_Crosstalk-Solutionsunifi-toolk|Crosstalk-Solutions/unifi-toolkit]] · [link](https://github.com/Crosstalk-Solutions/unifi-toolkit)
- [[2026-10-16_radar_ntdevlabstiny11builder|ntdevlabs/tiny11builder]] · [link](https://github.com/ntdevlabs/tiny11builder)
- [[2026-10-16_radar_vosenZLUDA|vosen/ZLUDA]] · [link](https://github.com/vosen/ZLUDA)
- [[2026-10-15_radar_xtool-orgxtool|xtool-org/xtool]] · [link](https://github.com/xtool-org/xtool)
- [[2026-10-12_radar_BrandonKowalskislot|BrandonKowalski/slot]] · [link](https://github.com/BrandonKowalski/slot)
- [[2026-10-12_radar_GLinnik21plx-native|GLinnik21/plx-native]] · [link](https://github.com/GLinnik21/plx-native)
- [[2026-10-25_radar_SehajveerSingh2005bloom|SehajveerSingh2005/bloom]] · [link](https://github.com/SehajveerSingh2005/bloom)
- [[2026-10-24_radar_redlib-orgredlib|redlib-org/redlib]] · [link](https://github.com/redlib-org/redlib)
- [[2026-10-17_radar_dimthinkPriceAI|dimthink/PriceAI]] · [link](https://github.com/dimthink/PriceAI)