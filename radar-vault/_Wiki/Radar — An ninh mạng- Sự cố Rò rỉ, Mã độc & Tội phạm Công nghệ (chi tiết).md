---
source_count: 6
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-detail
type: note
updated: '2026-07-16'
---

# An ninh mạng: Sự cố Rò rỉ, Mã độc & Tội phạm Công nghệ — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — An ninh mạng- Sự cố Rò rỉ, Mã độc & Tội phạm Công nghệ]] · 6 nguồn · 🗓 2026-07-13

## Tổng hợp đầy đủ

Dưới đây là bản cập nhật tích hợp toàn bộ thông tin cũ và mới theo đúng các yêu cầu của bạn:

*   **[[Radar — An ninh mạng- Sự cố Rò rỉ, Mã độc & Tội phạm Công nghệ|Sự cố rò rỉ]] và phản ứng của [[Radar — Tấn công Mạng AI và Giải pháp Phòng thủ Mạng tại Mỹ|CISA]]**: Trong một báo cáo hậu sự cố, Cơ quan An ninh mạng và Cơ sở hạ tầng Mỹ (CISA) thừa nhận họ không có sẵn kịch bản ứng phó (playbook) khi xảy ra sự cố bảo mật vào tháng 5. Sự việc bắt nguồn từ việc một nhân viên nhà thầu của CISA vô tình tải/để lộ các khóa, mật khẩu và thông tin đăng nhập nhạy cảm của hệ thống chính phủ Mỹ trên kho lưu trữ GitHub công khai. CISA chỉ biết đến sự việc sau khi nhà báo Brian Krebs cảnh báo, dẫn đến việc họ phải vừa xử lý sự cố vừa xây dựng quy trình ứng phó trong thời gian thực, gây chậm trễ trong phản ứng.
*   **[[Radar — An ninh mạng- Sự cố Rò rỉ, Mã độc & Tội phạm Công nghệ|Mã độc]] hủy diệt GigaWiper**: Microsoft Threat Intelligence phát hiện một loại [[Radar — An ninh mạng- Sự cố Rò rỉ, Mã độc & Tội phạm Công nghệ|mã độc]] [[Radar — Backdoor, watermark và truy nguồn nội dung do AI tạo|backdoor]] mới chạy trên Windows có tên là GigaWiper, được viết bằng ngôn ngữ Golang. Đây là một công cụ phá hoại nguy hiểm kết hợp cả khả năng mã hóa tống tiền ([[Ransomware]]) lẫn các tính năng xóa sạch dữ liệu (wiper) ở cấp độ đĩa cứng vật lý (ghi đè nội dung đĩa thô, xóa siêu dữ liệu phân vùng và buộc khởi động lại hệ thống ngay lập tức), khiến dữ liệu bị phá hủy hoàn toàn và không thể giải mã.
*   **Chuyên gia bảo mật thông đồng với tin tặc**: Angelo Martino (Florida) – một chuyên gia đàm phán mã độc tống tiền làm việc cho một công ty an ninh mạng Mỹ – bị kết án hơn 5 năm tù. Martino cùng hai đồng phạm khác là Kevin Martin và Ryan Goldberg (cũng là các chuyên gia bảo mật) đã thông đồng với nhóm tin tặc BlackCat để triển khai [[Radar — Khủng hoảng An ninh mạng- Ransomware, Backdoor tự hủy và Rò rỉ chuỗi cung ứng|ransomware]] tấn công các doanh nghiệp Mỹ vào năm 2023, sau đó rửa tiền và chia chác số tiền tống tiền thu được (khoảng 1,2 triệu USD trong một vụ thành công). Chính phủ đã tịch thu hơn 10 triệu USD tài sản và tiền mã hóa từ Martino (bao gồm thuyền đánh cá hạng sang và xe bán đồ ăn).
*   **Các vụ rò rỉ dữ liệu doanh nghiệp và y tế**: 
    *   *Nền tảng thương mại điện tử thời trang Miinto (Đan Mạch)* xác nhận một bên thứ ba trái phép đã truy cập vào hệ thống quản lý đơn hàng nội bộ, làm lộ tên, email, địa chỉ vật lý, số điện thoại và phương thức thanh toán của khách hàng (cụ thể là loại thẻ sử dụng, không bao gồm số thẻ hay mã xác thực).
    *   *NHS Forth Valley (Scotland)* đang điều tra sự cố một nhân viên tự ý chuyển bảng tính chứa dữ liệu nhạy cảm của khoảng 150 sản phụ từ hệ thống thai sản nội bộ sang email cá nhân để phục vụ mục đích phân tích.
*   **Boko Haram sử dụng AI**: Một báo cáo mới từ CASP cảnh báo về việc tổ chức khủng bố Boko Haram đang bắt đầu khai thác và ứng dụng các công nghệ/mô hình AI tiên tiến (frontier AI) để hỗ trợ các hoạt động cực đoan của mình, dấy lên mối lo ngại sâu sắc về [[An toàn AI]].

## Nguồn (6)
- [[2026-07-12_radar_US_cybersecurity_agency_CISA_h|US cybersecurity agency CISA had to build its incident playbook during the incident, agency reveals]] · [link](https://techcrunch.com/2026/07/10/us-cyber-agency-cisa-had-to-build-its-incident-playbook-during-the-incident-agency-reveals/) · 📅 Sat, 11 Jul 2026 01:01:28 +0000
- [[2026-07-11_radar_How_the_terrorist_group_Boko_H|How the terrorist group Boko Haram uses frontier AI]] · [link](https://casp.ac/reports/ai-enabled-terrorism) · 📅 Fri, 10 Jul 2026 18:49:26 +0000
- [[2026-07-12_radar_Destructive_Windows_backdoor_s|Destructive Windows backdoor stuffs multiple wipers and ransomware code into a single package]] · [link](https://www.theregister.com/security/2026/07/10/destructive-windows-backdoor-stuffs-multiple-wipers-and-ransomware-code-into-a-single-package/5270053) · 📅 Fri, 10 Jul 2026 19:35:00 +0200
- [[2026-07-11_radar_Florida_ransomware_negotiator_|Florida ransomware negotiator convicted for helping ransomware gang extort US companies]] · [link](https://techcrunch.com/2026/07/10/florida-ransomware-negotiator-convicted-for-helping-ransomware-gang-extort-us-companies/) · 📅 Fri, 10 Jul 2026 14:11:03 +0000
- [[2026-07-12_radar_Fashion_mart_Miinto_unzips_bre|Fashion mart Miinto unzips breach details, warns shoppers to watch for phisherfolk]] · [link](https://www.theregister.com/security/2026/07/10/miinto-fesses-up-to-breach-says-customers-open-to-phishing/5269891) · 📅 Fri, 10 Jul 2026 14:10:41 +0200
- [[2026-07-12_radar_Scot_NHS_Trust_probes_email_st|Scot NHS Trust probes email stuffup involving maternity patients' data]] · [link](https://www.theregister.com/security/2026/07/10/scot-nhs-trust-probes-email-stuffup-involving-maternity-patients-data/5269749) · 📅 Fri, 10 Jul 2026 11:17:54 +0200

## Liên quan
- [[Radar — Các lỗ hổng bảo mật nghiêm trọng và các cuộc tấn công mạng sử dụng AI]]
- [[Radar — Các cuộc tấn công mạng nghiêm trọng và sự cố an ninh hạ tầng]]