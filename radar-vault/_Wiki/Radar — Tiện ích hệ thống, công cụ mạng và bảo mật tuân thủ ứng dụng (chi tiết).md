---
type: note
tags: [type/radar, domain/tech, radar-kind/thông-tin, radar-detail]
updated: 2026-12-03
status: draft
source_count: 12
---

# Tiện ích hệ thống, công cụ mạng và bảo mật tuân thủ ứng dụng — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Tiện ích hệ thống, công cụ mạng và bảo mật tuân thủ ứng dụng]] · 12 nguồn · 🗓 2026-12-03

## Tổng hợp đầy đủ

Các dự án mã nguồn mở phục vụ hạ tầng, tiện ích máy tính và mạng bao gồm:
**Hạ tầng phần mềm & Mạng:**
- **Nền tảng cốt lõi:** Apache Airflow cung cấp giải pháp lập lịch và giám sát quy trình công việc (DAGs) bằng mã nguồn. NGINX tiếp tục là máy chủ web, cân bằng tải và Reverse Proxy phổ biến.
- **Nghiên cứu Mạng & Proxy:** Dự án experimental AIVPN kết hợp mã hóa đường hầm UDP với kỹ thuật giả lập ngụy trang gói tin (như STUN/QUIC) để nghiên cứu khả năng vô hình trước kiểm tra gói tin sâu (DPI). Dự án honk xây dựng engine transparent-proxy thử nghiệm cho Linux bằng Rust, tích hợp [[Radar — Hạ tầng mạng, Giám sát & Bảo mật doanh nghiệp|eBPF]] và API tương thích Clash.
**Tiện ích hệ thống & Ứng dụng Desktop:**
- **Tối ưu máy tính:** [[Radar — Tiện ích hệ thống, công cụ mạng và bảo mật tuân thủ ứng dụng|BleachBit]] hỗ trợ dọn dẹp tập tin rác để giải phóng dung lượng ổ cứng trên Windows và Linux. Vorssaint tích hợp hơn một tá tiện ích hệ thống (điều chỉnh âm lượng từng app, quản lý clipboard, phân cửa sổ) vào một biểu tượng menu bar duy nhất trên macOS.
- **Trình duyệt & Giải trí:** Ardia mang lại trải nghiệm trình duyệt Chromium trên Mac với thanh bên tương tự Arc Browser và tích hợp sẵn chặn quảng cáo uBlock Origin. BongoCat cung cấp thú cưng Live2D tương tác trên màn hình desktop tương thích Windows và macOS. CS2-Bot-Improver là plugin nâng cao trí tuệ nhân tạo (ngắm, di chuyển, chiến thuật) cho bot trong game [[Radar — Plugin Nâng cấp Trí tuệ Nhân tạo cho Bot Game|Counter-Strike 2]].
**Tuân thủ quy định & Tự động hóa:**
- **[[Radar — Giải pháp Ký Tài liệu Mở & Kiểm tra Tuân thủ Cửa hàng Ứng dụng|App Store Compliance Playbook]]:** Cung cấp cơ sở dữ liệu gồm 117 dạng mẫu từ chối ứng dụng phổ biến trên App Store và [[Radar — Giải pháp Ký Tài liệu Mở & Kiểm tra Tuân thủ Cửa hàng Ứng dụng|Google Play]], tích hợp công cụ quét tự động và kiểm tra các đạo luật pháp lý (EU AI Act, DSA, COPPA).
- **Microsoft Rewards Script:** Kịch bản tự động hóa viết bằng TypeScript và Playwright giúp thực hiện các tác vụ tìm kiếm, điểm danh và nhận điểm thưởng hàng ngày trên hệ thống Microsoft Rewards.
Tổng hợp các [[Radar — Hệ điều hành, Lập trình & Công cụ phát triển phần mềm|công cụ phát triển phần mềm]], quản lý mạng và tiện ích hệ thống đáng chú ý:
- **Hạ tầng & Workflow**: `NGINX` tiếp tục duy trì vị thế máy chủ web/reverse proxy phổ biến mã nguồn mở dưới giấy phép BSD 2-clause; `Apache Airflow` giải quyết bài toán lập lịch, quản lý và giám sát quy trình xử lý dữ liệu tự động dưới dạng mã nguồn (DAGs).
- **Công cụ Mạng & Bảo mật Mạng**: `AIVPN` nghiên cứu bảo vệ dữ liệu truyền tải bằng cách mã hóa đường ống UDP và ngụy trang gói tin (STUN/QUIC) để chống lại các thuật toán kiểm tra gói tin sâu (DPI); `honk` triển khai proxy trong suốt hiệu năng cao trên Linux bằng Rust dựa trên thiết kế eBPF của dae và sing-box.
- **Trình duyệt & Tiện ích Desktop**: `Ardia` tái cấu trúc trải nghiệm trình duyệt Chromium trên macOS với thanh bên dạng Arc, tích hợp sẵn uBlock Origin; `Vorssaint Utils` tích hợp nhiều tiện ích hệ thống (điều chỉnh âm lượng từng app, quản lý clipboard, chụp cửa sổ) vào một biểu tượng menu bar duy nhất; `BleachBit` hỗ trợ dọn dẹp bộ nhớ đệm và bảo vệ riêng tư cho Windows/Linux; `BongoCat` cung cấp mô hình Live2D phản hồi theo bàn phím/chuột.
- **Học tập AI & Game Modding**: `AI Engineering Hub` tổng hợp 93+ dự án thực tế từ cơ bản đến nâng cao về RAG, OCR và LLM agent; `CS2-Bot-Improver` là plugin cải thiện trí tuệ nhân tạo (ngắm, di chuyển, ném bom, quản lý kinh tế) cho bot trong [[Radar — Plugin Nâng cấp Trí tuệ Nhân tạo cho Bot Game|Counter-Strike 2]].

## Nguồn (12)
- [[2026-11-21_radar_apacheairflow|apache/airflow]] · [link](https://github.com/apache/airflow)
- [[2026-11-21_radar_mjmirzaapp-store-compliance|mjmirza/app-store-compliance]] · [link](https://github.com/mjmirza/app-store-compliance)
- [[2026-11-21_radar_nginxnginx|nginx/nginx]] · [link](https://github.com/nginx/nginx)
- [[2026-11-03_radar_bleachbitbleachbit|bleachbit/bleachbit]] · [link](https://github.com/bleachbit/bleachbit)
- [[2026-11-03_radar_TheNetskyMicrosoft-Rewards-Scr|TheNetsky/Microsoft-Rewards-Script]] · [link](https://github.com/TheNetsky/Microsoft-Rewards-Script)
- [[2026-11-02_radar_vorssaintvorssaint-utils|vorssaint/vorssaint-utils]] · [link](https://github.com/vorssaint/vorssaint-utils)
- [[2026-11-01_radar_daeuniversehonk|daeuniverse/honk]] · [link](https://github.com/daeuniverse/honk)
- [[2026-11-01_radar_infosave2007aivpn|infosave2007/aivpn]] · [link](https://github.com/infosave2007/aivpn)
- [[2026-10-28_radar_ed0ardCS2-Bot-Improver|ed0ard/CS2-Bot-Improver]] · [link](https://github.com/ed0ard/CS2-Bot-Improver)
- [[2026-10-27_radar_mantrakp04ardia|mantrakp04/ardia]] · [link](https://github.com/mantrakp04/ardia)
- [[2026-10-27_radar_ayangwebBongoCat|ayangweb/BongoCat]] · [link](https://github.com/ayangweb/BongoCat)
- [[2026-11-03_radar_patchy631ai-engineering-hub|patchy631/ai-engineering-hub]] · [link](https://github.com/patchy631/ai-engineering-hub)
