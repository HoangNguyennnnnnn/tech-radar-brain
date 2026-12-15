---
source_count: 6
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-detail
type: note
updated: 2026-07-17
---

# Rủi ro hạ tầng, Phần cứng & Hệ điều hành — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Rủi ro hạ tầng, Phần cứng & Hệ điều hành]] · 6 nguồn · 🗓 2026-07-17

## Tổng hợp đầy đủ

- **Phản đối [[Radar — Hạ tầng dữ liệu và phần cứng AI|trung tâm dữ liệu]] tại Hà Lan**: Nhóm hoạt động khí hậu Extinction Rebellion đã nhận trách nhiệm về vụ phá hoại công trường xây dựng trung tâm dữ liệu của Pure Data Centres Group (phục vụ Microsoft) tại Amsterdam. Họ đã ném các quả bóng nước chứa hỗn hợp hydro peroxide, axit axetic, muối và sơn acrylic nhằm ăn mòn bê tông và cốt thép, với lý do các trung tâm dữ liệu AI đang làm trầm trọng thêm khủng hoảng khí hậu.
- **Sự hoài nghi về siêu dự án của TSMC**: Mặc dù TSMC công bố kế hoạch tăng quy mô đầu tư tại Mỹ lên 265 tỷ USD cho 12 nhà máy sản xuất chip (fabs), giới phân tích cảnh báo đây mới chỉ là kế hoạch trên giấy. Thực tế lịch sử cho thấy Intel từng công bố các khoản đầu tư hàng chục tỷ USD tại Đức, Israel và Ohio nhưng hầu hết đều bị hủy bỏ hoặc trì hoãn vô thời hạn.
- **[[Radar — An ninh mạng- Sự cố Rò rỉ, Mã độc & Tội phạm Công nghệ|Mã độc]] ClickLock Stealer trên [[Radar — Công Cụ Tối Ưu Hệ Điều Hành, Mạng & Tối Ưu Máy Tính|macOS]]**: Hãng bảo mật Group-IB phát hiện dòng [[Radar — An ninh mạng- Sự cố Rò rỉ, Mã độc & Tội phạm Công nghệ|mã độc]] mới chuyên đánh cắp thông tin (mật khẩu, ví tiền điện tử, dữ liệu trình duyệt) trên macOS hoạt động từ tháng 5/2026. Mã độc này không khai thác lỗ hổng phần mềm mà lừa người dùng tự chạy một lệnh shell script trong Terminal thông qua trang xác minh giả mạo (kỹ thuật ClickFix).
- **Khủng hoảng bảo mật Windows 10**: Thống kê từ Lansweeper cho thấy Windows 10 vẫn chiếm 16,9% số thiết bị Windows được giám sát (khoảng 1 trên 6 máy), đặc biệt cao trong ngành y tế (23%) và bán lẻ (22,7%). Một thiết bị Windows 10 trung bình mang tới 1.903 lỗ hổng bảo mật (CVE) đang hoạt động, trong khi chương trình cập nhật bảo mật mở rộng (ESU) trả phí sẽ kết thúc hoàn toàn vào năm 2028.
- **Sự cố AWS CloudFront**: AWS gặp sự cố kỹ thuật liên quan đến phân hệ xử lý gói tin định tuyến của tính năng VPC Origins (tính năng kết nối an toàn CloudFront với các bộ cân bằng tải nội bộ). Sự cố bắt đầu từ 01:45 PDT gây ra hàng loạt lỗi 5xx, làm gián đoạn nhiều trang web và dịch vụ trực tuyến trên toàn cầu.
- **OpenCore Legacy Patcher (OCLP)**: Công cụ hỗ trợ cài đặt các phiên bản macOS mới trên máy Mac chip Intel cũ đã cập nhật lên phiên bản 2.4.1 (hỗ trợ macOS 15 Sequoia). Tuy nhiên, OCLP hiện vẫn chưa thể hỗ trợ hệ điều hành macOS 26 "Tahoe" sắp tới - phiên bản được Apple xác nhận là hệ điều hành cuối cùng còn hỗ trợ kiến trúc x86.

---

## Nguồn (6)
- [[2026-07-17_radar_Amsterdam_activists_throw_acid|Amsterdam activists throw acid at Microsoft datacenter project]] · [link](https://www.theregister.com/ai-and-ml/2026/07/16/amsterdam-activists-throw-acid-at-microsoft-datacenter-project/5273943) · 📅 Thu, 16 Jul 2026 23:04:35 +0200
- [[2026-07-17_radar_TSMCs_265B_US_fab_pledge_is_th|TSMC's $265B US fab pledge is the outline of a concept of a plan]] · [link](https://www.theregister.com/systems/2026/07/16/tsmcs-265b-us-fab-pledge-is-the-outline-of-a-concept-of-a-plan/5273903) · 📅 Thu, 16 Jul 2026 21:54:51 +0200
- [[2026-07-17_radar_Cmon_just_copy_this_text_strin|C'mon, just copy this text string and paste it into your macOS Terminal – it'll fix your computer, honest]] · [link](https://www.theregister.com/cyber-crime/2026/07/16/cmon-just-copy-this-text-string-and-paste-it-into-your-macos-terminal-itll-fix-your-computer-honest/5273701) · 📅 Thu, 16 Jul 2026 17:33:01 +0200
- [[2026-07-17_radar_Windows_10_refuses_to_die_and_|Windows 10 refuses to die, and the security bill is coming due]] · [link](https://www.theregister.com/os-platforms/2026/07/16/windows-10-refuses-to-die-and-the-security-bill-is-coming-due/5271987) · 📅 Thu, 16 Jul 2026 13:25:20 +0200
- [[2026-07-17_radar_AWS_CloudFront_outage_serves_e|AWS CloudFront outage serves errors instead of websites]] · [link](https://www.theregister.com/off-prem/2026/07/16/aws-cloudfront-outage-serves-errors-instead-of-websites/5272421) · 📅 Thu, 16 Jul 2026 12:54:42 +0200
- [[2026-07-17_radar_How_to_teach_an_old_Intel_Mac_|How to teach an old Intel Mac new tricks with OpenCore Legacy Patcher]] · [link](https://www.theregister.com/software/2026/07/16/how-to-teach-an-old-intel-mac-new-tricks-with-opencore-legacy-patcher/5271880) · 📅 Thu, 16 Jul 2026 10:30:00 +0200