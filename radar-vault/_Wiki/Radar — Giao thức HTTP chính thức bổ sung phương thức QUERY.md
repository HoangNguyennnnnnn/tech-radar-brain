---
aliases:
- QUERY
source_count: 1
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-summary
type: note
updated: '2026-07-14'
---

# Giao thức HTTP chính thức bổ sung phương thức QUERY

> 📄 Thông tin · 1 nguồn · 🗓 🆕 Mới 2026-07-13

## Điểm chính

- Lực lượng Đặc nhiệm Kỹ thuật Internet (IETF) chính thức xuất bản phương thức yêu cầu HTTP mới mang tên QUERY (RFC 10008).
- QUERY được định nghĩa là một phương thức an toàn và có tính "idempotent" (đồng nhất - thực hiện nhiều lần có cùng kết quả như một lần).
- Giải quyết hạn chế lịch sử khi các truy vấn phức tạp, kích thước lớn phải sử dụng phương thức POST (vốn không thể tự động thử lại hoặc lưu bộ nhớ đệm một cách an toàn).
- Cho phép các proxy, CDN và trình duyệt lưu bộ nhớ đệm (cache) các yêu cầu truy vấn có chứa phần thân (body), giúp cải thiện đáng kể hiệu năng mạng.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Giao thức HTTP chính thức bổ sung phương thức QUERY (chi tiết)|Giao thức HTTP chính thức bổ sung phương thức QUERY — chi tiết]]

## Nguồn (1)
- [[2026-07-13_radar_HTTP_gets_a_QUERY_method_so_co|HTTP gets a QUERY method so complex searches can stop pretending to be POST]] · [link](https://www.theregister.com/devops/2026/07/13/http-gets-a-query-method-so-complex-searches-can-stop-pretending-to-be-post/5270192) · 📅 Mon, 13 Jul 2026 13:15:00 +0200

## Liên quan
- [[Radar — Lịch sử phần cứng & Hạ tầng Internet (Hardware History & Internet Infrastructure (chi tiết)]]
- [[Radar — Chính sách Bản quyền và Thu thập Dữ liệu Web (chi tiết)]]
- [[Radar — An ninh mạng, Lỗ hổng Phần mềm & Quyền riêng tư Dữ liệu (chi tiết)]]