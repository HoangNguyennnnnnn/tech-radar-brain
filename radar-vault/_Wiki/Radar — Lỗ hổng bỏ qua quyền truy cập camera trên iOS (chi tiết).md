---
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-detail
type: note
updated: 2026-12-17
---

# Lỗ hổng bỏ qua quyền truy cập camera trên iOS — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Lỗ hổng bỏ qua quyền truy cập camera trên iOS]] · 1 nguồn · 🗓 2026-12-17

## Tổng hợp đầy đủ

Một nghiên cứu an ninh mạng công bố bằng chứng thực nghiệm (PoC) về lỗ hổng nghiêm trọng trong cơ chế quản lý quyền riêng tư camera trên hệ điều hành iOS. Khi người dùng mở một ứng dụng và chọn "Don't Allow" trước yêu cầu truy cập camera, hệ thống ghi nhận ứng dụng bị từ chối quyền. Tuy nhiên, ứng dụng PoC này vẫn có thể hiển thị luồng hình ảnh camera trực tiếp ngay sau đó.

Nguyên nhân đến từ kiến trúc quản lý nguồn quay video ([[Radar — Lỗ hổng bỏ qua quyền truy cập camera trên iOS|Fig Capture Source]]) của hệ thống. Khi một ứng dụng hợp lệ của Apple (như Measure/Đo) mở camera, daemon camera tạo ra các `sourceToken` kèm theo quyền truy cập đã được duyệt của Measure. Tiến trình daemon duy trì một danh sách nguồn chung cho tất cả ứng dụng nhưng lại không xác minh xem ứng dụng gửi yêu cầu `sourceToken` có phải là đơn vị sở hữu token đó hay không. Ứng dụng độc hại chỉ cần tạo một nguồn phụ để lấy mốc token A, khởi động ứng dụng Measure để lấy mốc B, sau đó duyệt quét các token nằm giữa A và B để chiếm đoạt luồng camera của Measure.

---

## Nguồn (1)
- [[2026-12-17_radar_Tapping_Dont_Allow_did_not_sto|Tapping Don't Allow did not stop an app from accessing camera in iOS]] · [link](https://dbg.re/posts/cve-2026-86990-cmcapture-camera-permission-bypass/) · 📅 Wed, 16 Dec 2026 19:19:40 +0000