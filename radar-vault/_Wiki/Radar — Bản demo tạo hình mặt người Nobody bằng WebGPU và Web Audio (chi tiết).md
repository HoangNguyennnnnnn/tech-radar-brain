---
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-12-30
---

# Bản demo tạo hình mặt người Nobody bằng WebGPU và Web Audio — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Bản demo tạo hình mặt người Nobody bằng WebGPU và Web Audio]] · 1 nguồn · 🗓 2026-12-30

## Tổng hợp đầy đủ

Dự án [[Radar — Bản demo tạo hình mặt người Nobody bằng WebGPU và Web Audio|Nobody]] mang đến một thử nghiệm công nghệ [[Radar — Các nghiên cứu và đột phá kỹ thuật mới (AI, Đồ họa, Hệ thống)|đồ họa]] trình duyệt đầy ấn tượng. Người xem có thể tương tác trực tiếp với khuôn mặt của một "người không tồn tại" thông qua các thao tác vật lý như kéo má, tạt nước, thổi tóc hay điều chỉnh độ tuổi từ trẻ con (8 tuổi) đến người già (90 tuổi).

Toàn bộ ứng dụng không hề sử dụng bất kỳ file hình ảnh 2D, mô hình 3D hay tệp âm thanh bổ trợ nào. Tất cả được tính toán quy trình ([[Radar — Bản demo tạo hình mặt người Nobody bằng WebGPU và Web Audio|procedural generation]]) bằng TypeScript, dựng hình qua WebGPU và phát âm thanh qua [[Radar — Bản demo tạo hình mặt người Nobody bằng WebGPU và Web Audio|Web Audio]] hợp nhất trong đúng 1 file HTML duy nhất. Các số liệu hình thái khuôn mặt được trích xuất từ tập ảnh AI và mã hóa thành các bảng dữ liệu số trực tiếp trong code.

---

## Nguồn (1)
- [[2026-12-30_radar_EddizEgenobody|EddizEge/nobody]] · [link](https://github.com/EddizEge/nobody) · 📅 2026-12-27T20:51:38Z