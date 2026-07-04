---
source_count: 7
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: '2026-07-04'
---

# Hệ điều hành, Lập trình & Công cụ phát triển phần mềm — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Hệ điều hành, Lập trình & Công cụ phát triển phần mềm]] · 7 nguồn · 🗓 2026-07-01

## Tổng hợp đầy đủ

- **Webernetes - Kubernetes trên trình duyệt**: Một nhà phát triển đã phát hành "webernetes", một bản chuyển đổi (port) một phần của Kubernetes sang TypeScript để chạy các cụm (cluster) trực tiếp trong trình duyệt web mà không cần biên dịch sang WebAssembly. Dự án mất 2 tháng thực hiện với gần 100.000 dòng mã, 552 commit trên 629 tệp, mô phỏng đầy đủ vòng đời pod, DNS cụm, mạng, thu gom rác container và cấp phát IP.
- **ScarfBench của IBM**: IBM Research giới thiệu ScarfBench (Self-Contained Application Refactoring Benchmark), một bộ công cụ benchmark mã nguồn mở trên GitHub nhằm đánh giá năng lực của các AI Agent trong việc di chuyển (migration) các ứng dụng Java doanh nghiệp qua các framework khác nhau, đòi hỏi bảo toàn hành vi, điều chỉnh hệ thống build và xử lý các phụ thuộc runtime.
- **WSL Containers trên Windows**: Microsoft công bố bản xem trước công khai (public preview) của WSL containers. Tính năng này bổ sung công cụ dòng lệnh `wslc.exe` (hoặc alias `container.exe`) và API cho phép các ứng dụng Windows chạy các container Linux trực tiếp như một phần logic của ứng dụng mà không cần các công cụ bên thứ ba như Docker.
- **Thất bại của thử nghiệm Arm64 Desktop**: Kỹ sư xây dựng hệ thống của Red Hat, Marcin Juszkiewicz, đã công bố kết thúc thử nghiệm chạy máy tính để bàn Arm64 (xây dựng quanh chip Ampere Altra trị giá 1.800 Euro) làm máy làm việc hàng ngày. Kết luận cho thấy hệ thống Arm64 hoạt động chậm chạp và đắt đỏ, thậm chí chip AMD Ryzen 5 3600 (6 nhân, giá 199 USD từ năm 2019) còn cho hiệu năng vượt trội hơn cấu hình Arm64 80 nhân này.
- **Oracle ngừng hỗ trợ Java trên Mac Intel**: Oracle sẽ ngừng duy trì cổng macOS/x64 của Java Development Kit (JDK) bắt đầu từ phiên bản 27 (dự kiến ra mắt tháng 9/2026). Quyết định này diễn ra trong bối cảnh Apple xác nhận hệ điều hành macOS 27 "Golden Gate" sẽ không còn hỗ trợ các dòng máy Mac dùng chip Intel và sẽ là phiên bản cuối cùng tích hợp lớp tương thích Rosetta 2. Các dự án lớn khác như Rust và Python cũng đã hạ cấp hỗ trợ cho Mac Intel xuống Tier 2.
- **Cập nhật Raspberry Pi OS**: Hệ điều hành Raspberry Pi OS nhận bản cập nhật nhân (kernel) mới từ phiên bản 6.12.75 lên 6.18.34 (phát hành tháng 11), tuy nhiên số phiên bản hệ điều hành hiển thị trên màn hình chào vẫn giữ nguyên là 6.2. Ngoài ra, công cụ ghi thẻ Raspberry Pi Imager phiên bản 2.0.10 mới đã nâng yêu cầu hệ thống tối thiểu lên macOS 13 trở lên.
- **TinyRetroPad**: Cựu kỹ sư Microsoft Dave Plummer đã tự viết lại trình soạn thảo Notepad từ đầu bằng hợp ngữ (assembly) với dung lượng chỉ 2.5 KB mang tên TinyRetroPad (fork từ dự án Dave's Tiny Editor của Matt Power). Dự án này nhằm phản đối việc Microsoft liên tục nhồi nhét các tính năng không cần thiết (như Copilot) làm phình to Notepad hiện đại.

---

## Nguồn (7)
- [[2026-07-01_radar_I_ported_Kubernetes_to_the_bro|I ported Kubernetes to the browser]] · [link](https://ngrok.com/blog/i-ported-kubernetes-to-the-browser) · 📅 Tue, 30 Jun 2026 20:48:36 +0000
- [[2026-07-01_radar_ScarfBench_Benchmarking_AI_Age|ScarfBench: Benchmarking AI Agents for Enterprise Java Framework Migration]] · [link](https://huggingface.co/blog/ibm-research/scarfbench) · 📅 Tue, 30 Jun 2026 18:32:50 GMT
- [[2026-07-01_radar_Microsoft_previews_Linux_conta|Microsoft previews Linux containers that run in Windows]] · [link](https://www.theregister.com/virtualization/2026/06/30/microsoft-previews-linux-containers-that-run-in-windows/5264468) · 📅 Tue, 30 Jun 2026 17:18:00 +0200
- [[2026-07-01_radar_Arm64_on_the_desktop_Its_spend|Arm64 on the desktop? It’s spendy and it’s sluggish]] · [link](https://www.theregister.com/personal-tech/2026/06/30/arm64-on-the-desktop-its-spendy-and-its-sluggish/5264407) · 📅 Tue, 30 Jun 2026 16:30:00 +0200
- [[2026-07-01_radar_Former_Microsoft_engineer_shri|Former Microsoft engineer shrinks Notepad down to size]] · [link](https://www.theregister.com/os-platforms/2026/06/30/former-microsoft-engineer-shrinks-notepad-down-to-size/5264319) · 📅 Tue, 30 Jun 2026 14:14:00 +0200
- [[2026-07-01_radar_Raspberry_Pi_OS_gets_a_new_ker|Raspberry Pi OS gets a new kernel but apparently not a new version number]] · [link](https://www.theregister.com/os-platforms/2026/06/30/raspberry-pi-os-gets-a-new-kernel-but-apparently-not-a-new-version-number/5263609) · 📅 Tue, 30 Jun 2026 12:45:00 +0200
- [[2026-07-01_radar_No_more_Java_refills_for_Intel|No more Java refills for Intel Macs after JDK 27, says Oracle]] · [link](https://www.theregister.com/software/2026/06/30/no-more-java-refills-for-intel-macs-after-jdk-27-says-oracle/5263667) · 📅 Tue, 30 Jun 2026 12:00:00 +0200

## Liên quan
- [[Radar — Công cụ Lập trình & Hệ sinh thái Phát triển Phần mềm]]
- [[Radar — Phát triển Phần mềm và Lập trình Đồ họa]]