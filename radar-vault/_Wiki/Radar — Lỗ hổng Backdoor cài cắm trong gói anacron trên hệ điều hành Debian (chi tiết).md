---
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-detail
type: note
updated: 2026-12-25
---

# Lỗ hổng Backdoor cài cắm trong gói anacron trên hệ điều hành Debian — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Lỗ hổng Backdoor cài cắm trong gói anacron trên hệ điều hành Debian]] · 1 nguồn · 🗓 2026-12-25

## Tổng hợp đầy đủ

Một đợt kiểm toán an ninh đối với các gói phần mềm [[Radar — Lỗ hổng Backdoor cài cắm trong gói anacron trên hệ điều hành Debian|Debian]] do các chuyên gia Google thực hiện đã phát hiện một lỗ hổng backdoor nguy hiểm tồn tại hơn một năm qua trong gói `anacron`. Thủ phạm đã sử dụng thủ đoạn tinh vi: tự gửi một báo cáo lỗi về việc kiểm tra hash của tệp tin, sau đó tự gửi bản commit sửa lỗi. Trong đoạn mã sửa lỗi bổ sung tại `readtab.c`, kẻ tấn công đã cài ngầm một danh sách thông báo lỗi giả mạo chứa chuỗi mã hóa. Chuỗi này thực chất là cơ chế kích hoạt payload 4KB chạy dưới quyền root. Sự cố báo động về rủi ro tấn công chuỗi cung ứng mã nguồn mở cấp hạ tầng hệ điều hành.

---

## Nguồn (1)
- [[2026-12-25_radar_Backdoor_in_upstream_anacron_s|Backdoor in upstream anacron since Dec 2025]] · [link](https://www.openwall.com/lists/oss-security/2026/12/24/12) · 📅 Thu, 24 Dec 2026 19:48:05 +0000