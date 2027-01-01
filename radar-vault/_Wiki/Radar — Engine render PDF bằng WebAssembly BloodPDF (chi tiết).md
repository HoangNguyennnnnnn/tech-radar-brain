---
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-12-29
---

# Engine render PDF bằng WebAssembly BloodPDF — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Engine render PDF bằng WebAssembly BloodPDF]] · 1 nguồn · 🗓 2026-12-29

## Tổng hợp đầy đủ

Dự án [[Radar — Engine render PDF bằng WebAssembly BloodPDF|BloodPDF]] phiên bản v1.2.3 (tài khoản ilyasakin) ra mắt công cụ dựng hình từ văn bản [[Radar — Engine render PDF bằng WebAssembly BloodPDF|HTML5]] và [[Radar — Engine render PDF bằng WebAssembly BloodPDF|CSS3 Paged Media]] sang tài liệu chuẩn [[Radar — Engine render PDF bằng WebAssembly BloodPDF|PDF 1.7]]. Engine này được lập trình hoàn toàn bằng ngôn ngữ Blood, biên dịch sang WebAssembly (`bloodpdf.wasm`) với đặc tính không phụ thuộc vào thư viện C bên ngoài, không chứa các khối mã không an toàn (zero unsafe blocks) và không cần các host import từ môi trường WebAssembly. Người dùng có thể trải nghiệm công cụ trực tiếp trên trình duyệt với tính năng chỉnh sửa và xem trước kết quả lập tức.

Hệ thống đi kèm 13 mẫu cấu hình sẵn phục vụ doanh nghiệp như hóa đơn thương mại, báo cáo tài chính nhiều trang, thẻ lên máy bay, bản mẫu kỹ thuật và catalog sản phẩm. Công cụ hỗ trợ xử lý ký tự UTF-8 đa ngôn ngữ, bao gồm định dạng viết từ phải sang trái (RTL) cho tiếng Ả Rập và Ba Tư, đồng thời vượt qua các bài kiểm thử hiệu năng với các tệp tài liệu lớn từ 50 đến 100 trang.

---

## Nguồn (1)
- [[2026-12-29_radar_ilyasakinbloodpdf|ilyasakin/bloodpdf]] · [link](https://github.com/ilyasakin/bloodpdf) · 📅 2026-12-28T00:48:47Z