---
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-12-06
---

# Thách thức nguồn lực trong việc chuyển đổi mã nguồn ESLint sang Rust — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Thách thức nguồn lực trong việc chuyển đổi mã nguồn ESLint sang Rust]] · 1 nguồn · 🗓 2026-12-06

## Tổng hợp đầy đủ

Bối cảnh thảo luận: Trước xu hướng xuất hiện nhiều công cụ kiểm tra mã nguồn (linter) viết bằng Rust với tốc độ vượt trội, cộng đồng phát triển thường đặt câu hỏi tại sao dự án [[Radar — Thách thức nguồn lực trong việc chuyển đổi mã nguồn ESLint sang Rust|ESLint]] không tiến hành viết lại (rewrite) toàn bộ bằng Rust.

Giải thích từ đội ngũ duy trì: Trong thảo luận #21626, đại diện duy trì dự án [[Radar — Thách thức nguồn lực trong việc chuyển đổi mã nguồn ESLint sang Rust|Nicholas C. Zakas]] đã đưa ra các lý do chi tiết về mặt vận hành và nguồn lực mở:
1. Nguồn lực nhân sự: [[Radar — Thách thức nguồn lực trong việc chuyển đổi mã nguồn ESLint sang Rust|ESLint]] vận hành hoàn toàn dựa vào đóng góp tự nguyện. Những thành viên tích cực nhất dành khoảng 10 giờ/tuần cho dự án, trong khi đa số làm việc ít hơn. Dự án chưa từng có kỹ sư làm việc toàn thời gian.
2. Áp lực vận hành: Việc viết lại toàn bộ dự án từ đầu là một khối lượng công việc khổng lồ ngay cả khi có sự hỗ trợ của các công cụ AI. Đội ngũ không có đủ thời lượng trống để vừa duy trì, xử lý lỗi phiên bản hiện tại, vừa thực hiện một dự án chuyển đổi quy mô lớn.
3. Chuyên môn đóng góp: Phần lớn nhóm duy trì và cộng đồng đóng góp hiện tại có thế mạnh về hệ sinh thái [[Radar — Thách thức nguồn lực trong việc chuyển đổi mã nguồn ESLint sang Rust|JavaScript]]/TypeScript. Việc chuyển sang Rust tạo ra khoảng trống lớn về năng lực kỹ thuật của đội ngũ đóng góp mở.

---

## Nguồn (1)
- [[2026-12-06_radar_Why_not_rewrite_ESLint_in_Rust|Why not rewrite ESLint in Rust?]] · [link](https://github.com/eslint/eslint/discussions/21626) · 📅 Sat, 05 Dec 2026 13:19:55 +0000