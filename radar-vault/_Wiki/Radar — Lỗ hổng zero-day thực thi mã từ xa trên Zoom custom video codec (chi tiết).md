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

# Lỗ hổng zero-day thực thi mã từ xa trên Zoom custom video codec — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Lỗ hổng zero-day thực thi mã từ xa trên Zoom custom video codec]] · 1 nguồn · 🗓 2026-12-08

## Tổng hợp đầy đủ

Sau khi xuất hiện thông tin AI tìm ra lỗ hổng [[Radar — Lỗ hổng zero-day thực thi mã từ xa trên Zoom custom video codec|zero-day]] trên [[Radar — Lỗ hổng zero-day thực thi mã từ xa trên Zoom custom video codec|Zoom]] trong dưới 24 giờ, một nhà nghiên cứu bảo mật độc lập đã thực hiện thử thách phân tích thủ công để so sánh thời gian. Tác giả tiến hành tải file binary Zoom hệ điều hành Linux vào công cụ IDA Pro; tuy nhiên tập tin này là dạng đơn khối (monolithic) với dung lượng hơn 300 MB, chứa hơn 500.000 hàm và mất hơn 3 giờ chỉ để tải xong. Để tối ưu thời gian, nhà nghiên cứu chuyển sang bóc tách các bản cài đặt Zoom trên Windows, macOS và Android. Các phiên bản này được thiết kế dạng mô-đun, cho phép trích xuất 70.000 tên và vị trí hàm được xuất ra qua 148 file thư viện. Sau 4 ngày làm việc liên tục (tổng cộng 60–70 giờ), nhà nghiên cứu đã xác định thành công lỗ hổng RCE [[Radar — Lỗ hổng zero-day thực thi mã từ xa trên Zoom custom video codec|zero-day]] nằm trong phần [[Radar — Lỗ hổng zero-day thực thi mã từ xa trên Zoom custom video codec|custom video codec]] của [[Radar — Lỗ hổng zero-day thực thi mã từ xa trên Zoom custom video codec|Zoom]] và xác nhận [[Radar — Lỗ hổng và sự cố an ninh mạng — kernel Linux, 1Password, GL.iNet, Check Point|lỗ hổng]] này hiện vẫn chưa được phía nhà sản xuất vá.

---

## Nguồn (1)
- [[2026-12-08_radar_Finding_a_zero-day_RCE_in_Zoom|Finding a zero-day RCE in Zoom's custom video codec]] · [link](https://mrbruh.com/zoom/) · 📅 Tue, 08 Dec 2026 01:32:55 +0000