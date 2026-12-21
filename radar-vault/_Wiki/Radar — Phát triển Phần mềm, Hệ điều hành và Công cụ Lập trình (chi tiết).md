---
source_count: 7
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-07-13
---

# Phát triển Phần mềm, Hệ điều hành và Công cụ Lập trình — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Phát triển Phần mềm, Hệ điều hành và Công cụ Lập trình]] · 7 nguồn · 🗓 2026-07-13

## Tổng hợp đầy đủ

- **Kỹ thuật nhận diện hệ điều hành qua Math.tanh**: Các nhà nghiên cứu phát hiện ra rằng kể từ phiên bản Chromium 148, hàm toán học `Math.tanh` có thể được sử dụng làm tín hiệu nhận diện thiết bị (fingerprinting) cực kỳ chính xác. Do Chromium chạy trên các hệ điều hành khác nhau sẽ gọi các thư viện toán học khác nhau (glibc trên Linux, libsystem_m trên macOS và UCRT trên Windows), kết quả trả về của phép tính `Math.tanh(0.8)` sẽ có sự khác biệt nhỏ ở những bit cuối cùng (sai lệch khoảng 1 đến 2 ULP - Unit in the Last Place). Điều này cho phép các trang web xác định chính xác hệ điều hành của người dùng mà không cần dựa vào các phương pháp truyền thống như canvas hay font chữ.
- **Tái tạo Apple Lisa bằng FPGA**: Dự án mã nguồn mở "LisaFPGA" trên GitHub đã tái tạo thành công toàn bộ phần cứng của chiếc máy tính cổ điển Apple Lisa (ra mắt lần đầu dưới dạng máy tính thương mại có giao diện đồ họa GUI đầu tiên nhưng thất bại thương mại) trên một bo mạch FPGA. Dự án này thậm chí hỗ trợ kết nối với ổ đĩa mềm gốc và cho phép chạy hệ điều hành Lisa OS (vốn đã được Apple mở nguồn nhân dịp [[Radar — Kỷ niệm và Phát triển cộng đồng lập trình|kỷ niệm]] 40 năm vào năm 2023).
- **Ứng dụng điều khiển bằng cử chỉ đầu**: ScrollPods là một ứng dụng macOS miễn phí được phát triển bởi Ahmed Mohamed (Áo). Ứng dụng này sử dụng cảm biến từ các tai nghe tương thích để cho phép người dùng cuộn trang web hoặc tài liệu bằng cách nghiêng đầu lên hoặc xuống, giúp người dùng rảnh tay khi đọc tài liệu dài hoặc khi đang gõ phím.
- **Cập nhật từ Linux Mint và Red Hat**: 
  * *Trưởng dự án Linux Mint, Clement Lefebvre*, thông báo phiên bản giao diện Cinnamon 6.8 (dự kiến ra mắt cùng Linux Mint 24 vào dịp Giáng sinh năm 2026) sẽ chính thức loại bỏ nhãn "thử nghiệm" và hỗ trợ đầy đủ giao thức hiển thị Wayland thay thế cho X11 cũ.
  * *Red Hat giới thiệu gói dịch vụ hỗ trợ mới mang tên "The Long-Life Add-On" (RHEL forever)*, cung cấp các bản vá bảo mật và sửa lỗi khẩn cấp 24/7 cho các phiên bản hệ điều hành Red Hat Enterprise Linux cũ mà không có ngày kết thúc định sẵn, giúp các doanh nghiệp vận hành hệ thống di sản (legacy) không bị buộc phải nâng cấp theo chu kỳ phần cứng.
- **Hệ sinh thái Ant JS và Nền tảng học lập trình**: 
  * *Tác giả dự án "Ant"* giới thiệu một hệ sinh thái JavaScript mới bao gồm runtime riêng, trình quản lý gói, kho lưu trữ ants.land, nền tảng triển khai ứng dụng và công cụ Ant Desktop (tương tự Electron) để xây dựng ứng dụng desktop bằng công nghệ web.
  * *Nền tảng "Learn by rebuilding"* cung cấp hơn 80 khóa học thực hành miễn phí bằng 9 ngôn ngữ lập trình khác nhau, giúp người học tự xây dựng lại các hệ thống thực tế từ con số không như [[Radar — Sự cố rò rỉ dữ liệu sao lưu tại Redis|Redis]], Git, cơ sở dữ liệu, nhân hệ điều hành (OS Kernel), trình duyệt 3D, v.v.

---

## Nguồn (7)
- [[2026-07-13_radar_Since_Chromium_148_Mathtanh_is|Since Chromium 148, Math.tanh is now fingerprintable to link underlying OS]] · [link](https://scrapfly.dev/posts/browser-math-os-fingerprint/) · 📅 Sun, 12 Jul 2026 21:12:11 +0000
- [[2026-07-12_radar_Show_HN_Ant_A_JavaScript_runti|Show HN: Ant – A JavaScript runtime and ecosystem]] · [link](https://antjs.org) · 📅 Sat, 11 Jul 2026 20:07:18 +0000
- [[2026-07-12_radar_Show_HN_Learn_by_rebuilding_Re|Show HN: Learn by rebuilding Redis, Git, a database from scratch]] · [link](https://shipthatcode.com) · 📅 Sat, 11 Jul 2026 13:40:27 +0000
- [[2026-07-12_radar_Slothful_summer_app_lets_you_s|Slothful summer app lets you scroll simply by tilting your head]] · [link](https://www.theregister.com/personal-tech/2026/07/10/slothful-summer-app-lets-you-scroll-simply-by-tilting-your-head/5270096) · 📅 Fri, 10 Jul 2026 22:32:53 +0200
- [[2026-07-12_radar_LisaFPGA_brings_Apples_magnifi|LisaFPGA brings Apple's magnificent misfire back in programmable logic]] · [link](https://www.theregister.com/personal-tech/2026/07/10/lisafpga-brings-apples-magnificent-misfire-back-in-programmable-logic/5269951) · 📅 Fri, 10 Jul 2026 19:12:00 +0200
- [[2026-07-12_radar_Cinnamon_68_will_support_Wayla|Cinnamon 6.8 will support Wayland – if you want it]] · [link](https://www.theregister.com/os-platforms/2026/07/10/cinnamon-68-will-support-wayland-if-you-want-it/5269354) · 📅 Fri, 10 Jul 2026 12:00:00 +0200
- [[2026-07-12_radar_Red_Hat_offers_RHEL_support_fo|Red Hat offers RHEL support ‘forever’ for those who need to lock in to legacy tech]] · [link](https://www.theregister.com/os-platforms/2026/07/10/red-hat-offers-rhel-support-forever-for-those-who-need-to-lock-in-to-legacy-tech/5269640) · 📅 Fri, 10 Jul 2026 06:46:49 +0200