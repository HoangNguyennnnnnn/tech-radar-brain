---
source_count: 16
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-12-03
---

# Tiện ích hệ thống, công cụ mạng và bảo mật tuân thủ ứng dụng — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Tiện ích hệ thống, công cụ mạng và bảo mật tuân thủ ứng dụng]] · 16 nguồn · 🗓 2026-12-03

## Tổng hợp đầy đủ

Các dự án mã nguồn mở phục vụ hạ tầng, tiện ích máy tính và mạng bao gồm:
**Hạ tầng phần mềm & Mạng:**
- **Nền tảng cốt lõi:** Apache Airflow cung cấp giải pháp lập lịch và giám sát quy trình công việc (DAGs) bằng mã nguồn. NGINX tiếp tục là máy chủ web, cân bằng tải và Reverse Proxy phổ biến.
- **Nghiên cứu Mạng & Proxy:** Dự án experimental AIVPN kết hợp mã hóa đường hầm UDP với kỹ thuật giả lập ngụy trang gói tin (như STUN/QUIC) để nghiên cứu khả năng vô hình trước kiểm tra gói tin sâu (DPI). Dự án honk xây dựng engine transparent-proxy thử nghiệm cho Linux bằng Rust, tích hợp [[Radar — Hạ tầng mạng, Giám sát & Bảo mật doanh nghiệp|eBPF]] và API tương thích Clash.
**Tiện ích hệ thống & Ứng dụng Desktop:**
- **Tối ưu máy tính:** [[Radar — Tiện ích hệ thống, công cụ mạng và bảo mật tuân thủ ứng dụng|BleachBit]] hỗ trợ dọn dẹp tập tin rác để giải phóng dung lượng ổ cứng trên Windows và Linux. Vorssaint tích hợp hơn một tá tiện ích hệ thống (điều chỉnh âm lượng từng app, quản lý clipboard, phân cửa sổ) vào một biểu tượng menu bar duy nhất trên macOS.
- **Trình duyệt & Giải trí:** Ardia mang lại trải nghiệm trình duyệt Chromium trên Mac với thanh bên tương tự Arc Browser và tích hợp sẵn chặn quảng cáo uBlock Origin. BongoCat cung cấp thú cưng Live2D tương tác trên màn hình desktop tương thích Windows và macOS. CS2-Bot-Improver là plugin nâng cao trí tuệ nhân tạo (ngắm, di chuyển, chiến thuật) cho bot trong game [[Radar — Plugin Nâng cấp Trí tuệ Nhân tạo cho Bot Game|Counter-Strike 2]].
**Tuân thủ [[Radar — Quản trị và an toàn AI|quy định]] & Tự động hóa:**
- **[[Radar — Giải pháp Ký Tài liệu Mở & Kiểm tra Tuân thủ Cửa hàng Ứng dụng|App Store Compliance Playbook]]:** Cung cấp cơ sở dữ liệu gồm 117 dạng mẫu từ chối ứng dụng phổ biến trên App Store và [[Radar — Giải pháp Ký Tài liệu Mở & Kiểm tra Tuân thủ Cửa hàng Ứng dụng|Google Play]], tích hợp công cụ quét tự động và kiểm tra các đạo luật pháp lý (EU AI Act, DSA, COPPA).
- **Microsoft Rewards Script:** Kịch bản tự động hóa viết bằng TypeScript và Playwright giúp thực hiện các tác vụ tìm kiếm, điểm danh và nhận điểm thưởng hàng ngày trên hệ thống Microsoft Rewards.
Tổng hợp các [[Radar — Hệ điều hành, Lập trình & Công cụ phát triển phần mềm|công cụ phát triển phần mềm]], quản lý mạng và tiện ích hệ thống đáng chú ý:
- **Hạ tầng & Workflow**: `NGINX` tiếp tục duy trì vị thế máy chủ web/reverse proxy phổ biến mã nguồn mở dưới giấy phép BSD 2-clause; `Apache Airflow` giải quyết bài toán lập lịch, quản lý và giám sát quy trình xử lý dữ liệu tự động dưới dạng mã nguồn (DAGs).
- **Công cụ Mạng & Bảo mật Mạng**: `AIVPN` nghiên cứu bảo vệ dữ liệu truyền tải bằng cách mã hóa đường ống UDP và ngụy trang gói tin (STUN/QUIC) để chống lại các thuật toán kiểm tra gói tin sâu (DPI); `honk` triển khai proxy trong suốt hiệu năng cao trên Linux bằng Rust dựa trên thiết kế eBPF của dae và sing-box.
- **Trình duyệt & Tiện ích Desktop**: `Ardia` tái cấu trúc trải nghiệm trình duyệt Chromium trên macOS với thanh bên dạng Arc, tích hợp sẵn uBlock Origin; `Vorssaint Utils` tích hợp nhiều tiện ích hệ thống (điều chỉnh âm lượng từng app, quản lý clipboard, chụp cửa sổ) vào một biểu tượng menu bar duy nhất; `BleachBit` hỗ trợ dọn dẹp bộ nhớ đệm và bảo vệ riêng tư cho Windows/Linux; `BongoCat` cung cấp mô hình Live2D phản hồi theo bàn phím/chuột.
- **Học tập AI & Game Modding**: `AI Engineering Hub` tổng hợp 93+ dự án thực tế từ cơ bản đến nâng cao về RAG, OCR và LLM agent; `CS2-Bot-Improver` là plugin cải thiện trí tuệ nhân tạo (ngắm, di chuyển, ném bom, quản lý kinh tế) cho bot trong [[Radar — Plugin Nâng cấp Trí tuệ Nhân tạo cho Bot Game|Counter-Strike 2]].
Mảng tiện ích hệ thống và hạ tầng ghi nhận nhiều công cụ quan trọng. Ở cấp độ hạ tầng doanh nghiệp, NGINX (Bài 8) duy trì vị thế bộ cân bằng tải và API Gateway phổ biến nhất, trong khi Apache Airflow (Bài 14) cập nhật nền tảng lập trình và giám sát luồng công việc (DAGs) bằng mã nguồn.
Về tuân thủ pháp lý và phát triển ứng dụng di động: App Store Compliance (Bài 9) cung cấp tài liệu hướng dẫn và công cụ tự động quét ứng dụng nhằm tránh 117 nguyên nhân bị Apple/Google từ chối xuất bản, đồng thời theo dõi 95 mốc hạn định pháp lý như Luật AI của EU (EU AI Act) hay COPPA.
Trong không gian ứng dụng người dùng cá nhân: Vorssaint Utils (Bài 38) tích hợp hàng loạt tiện ích thanh menu (volume mixer, window snapping, clipboard) cho macOS; Ardia (Bài 59) ra mắt trình duyệt dựa trên Chromium với thanh điều hướng dọc Arc và tính năng chặn quảng cáo tích hợp sẵn; BleachBit (Bài 33) cập nhật công cụ dọn dẹp hệ thống và bảo vệ riêng tư trên Windows/Linux; và Microsoft Rewards Script (Bài 34) tự động hóa việc tích điểm phần thưởng qua Playwright.
Về mạng và bảo mật: honk (Bài 50) là engine proxy định tuyến minh bạch viết bằng Rust sử dụng eBPF cho Linux; AIVPN (Bài 46) nghiên cứu phương thức ngụy trang lưu lượng UDP để chống lại các hệ thống phân tích gói tin sâu (DPI); và bộ sưu tập jailbreaks (Bài 41) tổng hợp 32 prompt thử nghiệm khả năng đề kháng instruction injection trên 26 mô hình AI. Cuối cùng, CS2-Bot-Improver (Bài 55) là plugin cải thiện kỹ năng ngắm bắn, di chuyển và phối hợp chiến thuật cho bot trong game CS2.
Tổng hợp các phần mềm hệ thống, công cụ tiện ích và giải trí:
- **NGINX & Apache Airflow**: Cập nhật thông tin mã nguồn mở cho máy chủ web NGINX và nền tảng lập lịch quy trình công việc Apache Airflow (phiên bản 3.x).
- **Concat**: Phần mềm dựng video mã nguồn mở, chạy local (thay thế CapCut) hỗ trợ tạo phụ đề tự động, chuyển văn bản thành giọng nói, xóa nền và xuất video 4K. Tích hợp giao thức JSON-RPC API và MCP.
- **OpenScreen**: Dự án quay màn hình mã nguồn mở thay thế Screen Studio giúp tạo video demo sản phẩm (hiện chuyển sang trạng thái lưu trữ - archive).
- **NyaTerm**: Môi trường terminal từ xa (SSH, Telnet, Serial, RDP, VNC, SFTP) xây dựng bằng GPUI, tích hợp bảng trợ lý AI cho phép giải thích lỗi, sinh lệnh và thực hiện chuỗi thao tác tự động.
- **Mạng & Bảo mật**:
  - *AIVPN*: Dự án nghiên cứu kết hợp mã hóa đường ống UDP và ngụy trang lưu lượng (traffic masking) nhằm ẩn dữ liệu trước các kỹ thuật kiểm tra gói sâu (DPI).
  - *honk*: Engine proxy ẩn danh thử nghiệm trên Linux viết bằng Rust, tận dụng công nghệ TC eBPF và cú pháp cấu hình của dae/sing-box.
- **Tiện ích hệ thống & Game**:
  - *BleachBit*: Phần mềm dọn dẹp hệ thống mã nguồn mở giải phóng dung lượng ổ đĩa cho Windows và Linux.
  - *Microsoft-Rewards-Script*: Kịch bản tự động hóa nhận điểm Microsoft Rewards viết bằng TypeScript và Playwright.
  - *vorssaint-utils*: Bộ công cụ menu bar miễn phí cho macOS tích hợp volume mixer, chuyển đổi app, chụp cửa sổ và quản lý clipboard.
  - *CS2-Bot-Improver*: Plugin nâng cấp trí thông minh (ngắm, di chuyển, ném bom, chiến thuật) và tùy biến skin cho bot trong [[Radar — Plugin Nâng cấp Trí tuệ Nhân tạo cho Bot Game|Counter-Strike 2]].

## Nguồn (16)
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
- [[2026-11-01_radar_togg53192-cmdjailbreaks|togg53192-cmd/jailbreaks]] · [link](https://github.com/togg53192-cmd/jailbreaks)
- [[2026-11-03_radar_siddharthvaddemopenscreen|siddharthvaddem/openscreen]] · [link](https://github.com/siddharthvaddem/openscreen)
- [[2026-11-03_radar_jub0tConcat|jub0t/Concat]] · [link](https://github.com/jub0t/Concat)
- [[2026-11-01_radar_nyakangnyaterm|nyakang/nyaterm]] · [link](https://github.com/nyakang/nyaterm)