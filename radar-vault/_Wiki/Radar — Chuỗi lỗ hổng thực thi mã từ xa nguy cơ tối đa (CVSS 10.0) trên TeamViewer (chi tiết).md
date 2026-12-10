---
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-detail
type: note
updated: 2026-12-08
---

# Chuỗi lỗ hổng thực thi mã từ xa nguy cơ tối đa (CVSS 10.0) trên TeamViewer — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Chuỗi lỗ hổng thực thi mã từ xa nguy cơ tối đa (CVSS 10.0) trên TeamViewer]] · 1 nguồn · 🗓 2026-12-08

## Tổng hợp đầy đủ

Hãng phần mềm kết nối máy tính từ xa [[Radar — Chuỗi lỗ hổng thực thi mã từ xa nguy cơ tối đa (CVSS 10.0) trên TeamViewer|TeamViewer]] vừa cảnh báo người dùng cập nhật gấp phiên bản mới để vá chuỗi lỗ hổng nghiêm trọng [[Radar — Chuỗi lỗ hổng thực thi mã từ xa nguy cơ tối đa (CVSS 10.0) trên TeamViewer|CVE-2026-125690]]. Điểm CVSS của sự cố đạt mức tối đa 10.0 do khả năng cho phép kẻ tấn công kích hoạt thực thi mã từ xa qua mạng mà không cần tương tác phức tạp. Nhằm ngăn chặn nguy cơ bị khai thác diện rộng trước khi người dùng kịp nâng cấp, [[Radar — Chuỗi lỗ hổng thực thi mã từ xa nguy cơ tối đa (CVSS 10.0) trên TeamViewer|TeamViewer]] quyết định chưa công khai chi tiết kỹ thuật. Đơn vị này cũng bổ sung một lớp phòng thủ phía máy chủ: các thiết bị chạy bản phần mềm cũ sẽ từ chối toàn bộ kết nối mới từ các đối tác chưa từng thiết nối thành công trong quá khứ. Tuy nhiên, nhà sản xuất nhấn mạnh giải pháp máy chủ chỉ là tạm thời và yêu cầu tất cả người dùng phải tải bản cập nhật mới nhất trên mọi hệ điều hành.

---

## Nguồn (1)
- [[2026-12-08_radar_Critical_Vulnerability_Chain_i|Critical Vulnerability Chain in TeamViewer Clients]] · [link](https://www.teamviewer.com/en/resources/trust-center/security-bulletins/tv-2026-1017/) · 📅 Mon, 07 Dec 2026 11:35:17 +0000