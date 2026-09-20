---
aliases:
- memcached
source_count: 2
sources: ["2026-06-23_In_praise_of_memcached"]
status: draft
tags:
- type/note
type: note
updated: '2026-07-24'
summary: "Memcached là hệ thống lưu trữ đối tượng bộ nhớ phân tán mã nguồn mở, hiệu năng cao, giúp tăng tốc ứng dụng web động thông qua cơ chế băm khóa phía client."
---

# Memcached

Hệ thống lưu trữ đối tượng bộ nhớ phân tán, hiệu năng cao, mã nguồn mở, được thiết kế để tăng tốc ứng dụng web động thông qua cơ chế phi trạng thái và băm khóa ở phía client.

## Tổng quan và Kiến trúc Hệ thống
Memcached là một hệ thống bộ nhớ đệm đối tượng phân tán (distributed memory object caching system) hoàn toàn miễn phí, mã nguồn mở và đạt hiệu năng cao, với mục đích chính là tăng tốc các ứng dụng web động. Khác với các cơ sở dữ liệu truyền thống, Memcached hoàn toàn không lưu trữ dữ liệu xuống đĩa (does not persist data to disk), từ đó biến nó thành một khối lượng công việc phi trạng thái (stateless workload) điển hình trong các hệ thống hạ tầng [[Infrastructure and Hardware Specifications]].

Nhờ thiết kế tối ưu, người vận hành có thể chạy hàng chục instance của Memcached với kích thước bộ nhớ cache xấp xỉ $64\text{ MB}$ cho mỗi instance mà gần như không phát sinh thêm chi phí phần cứng hay tài nguyên thừa (close to no overhead).

## Cơ chế Phân cụm và Xử lý Lỗi Client
Hệ thống Memcached đạt được tính năng phân cụm (clustering) không phải thông qua tầng server trung tâm phức tạp, mà dựa trên cấu hình ở phía client (client-side configuration) với nhiều URL khác nhau. Trong mô hình này, phía client sẽ chọn instance mục tiêu bằng cách thực hiện băm khóa (hashing the key). 

Về mặt khả năng chịu lỗi và độ bền vững của ứng dụng, các thư viện client (client libraries) thông thường được thiết kế để bỏ qua các ngoại lệ kết nối (ignore connection exceptions). Khi server Memcached gặp sự cố hoặc ngừng hoạt động, client sẽ trả về một giá trị mặc định hoặc không trả gì cả (none), giúp ứng dụng không bị sập dây chuyền.

Liên kết hữu ích trong hệ sinh thái quản lý dữ liệu và lưu trữ: [[Redis]], Memcached, [[Traditional Database]], [[Vector Database]].

## Liên quan
- [[A-MEM (Agentic Memory)]]
- [[Mem0]]
- [[Embedding Cache]]