---
source_count: 1
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-07-13
---

# Giao thức HTTP chính thức bổ sung phương thức QUERY — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Giao thức HTTP chính thức bổ sung phương thức QUERY]] · 1 nguồn · 🗓 2026-07-13

## Tổng hợp đầy đủ

Sau quá trình phát triển kéo dài từ năm 2021, IETF đã chính thức ban hành RFC 10008, bổ sung phương thức [[Radar — Giao thức HTTP chính thức bổ sung phương thức QUERY|QUERY]] vào danh sách các phương thức HTTP quen thuộc như GET, POST, PUT, PATCH.

Trước đây, các nhà phát triển thường sử dụng phương thức GET cho các thao tác truy vấn dữ liệu vì tính chất an toàn và đồng nhất của nó. Tuy nhiên, GET gặp giới hạn lớn khi dữ liệu truy vấn quá lớn hoặc quá phức tạp để đưa vào chuỗi URI. Để lách luật, các nhà phát triển buộc phải chuyển sang dùng POST. Nhưng POST không được coi là đồng nhất, khiến các cổng trung gian (gateways) và proxy ngược (reverse proxies) không thể tự động thử lại khi yêu cầu thất bại hoặc lưu bộ nhớ đệm một cách an toàn vì lo ngại ảnh hưởng đến trạng thái máy chủ (ví dụ: trùng lặp giao dịch thanh toán).

Phương thức [[Radar — Giao thức HTTP chính thức bổ sung phương thức QUERY|QUERY]] mới giải quyết triệt để vấn đề này bằng cách cho phép gửi một yêu cầu truy vấn có chứa phần thân (body) nhưng vẫn đảm bảo tính chất an toàn và đồng nhất. Nhờ đó, các hệ thống trung gian như CDN, proxy và trình duyệt có thể lưu bộ nhớ đệm các phản hồi truy vấn phức tạp, mang lại bước nhảy vọt về hiệu năng cho các ứng dụng web hiện đại.

---

## Nguồn (1)
- [[2026-07-13_radar_HTTP_gets_a_QUERY_method_so_co|HTTP gets a QUERY method so complex searches can stop pretending to be POST]] · [link](https://www.theregister.com/devops/2026/07/13/http-gets-a-query-method-so-complex-searches-can-stop-pretending-to-be-post/5270192) · 📅 Mon, 13 Jul 2026 13:15:00 +0200