---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-12-29
status: draft
source_count: 1
---

# Ảnh hưởng của thay đổi ngữ cảnh huấn luyện đến khả năng ghi nhớ sự kiện cá nhân — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Ảnh hưởng của thay đổi ngữ cảnh huấn luyện đến khả năng ghi nhớ sự kiện cá nhân]] · 1 nguồn · 🗓 2026-12-29

## Tổng hợp đầy đủ

Bài báo (arXiv:2612.17816v1) nghiên cứu câu hỏi: liệu việc kéo dài ngữ cảnh huấn luyện có giúp mô hình ngôn ngữ phân biệt chính xác dữ liệu nào thuộc về thực thể nào hay không. Thử nghiệm sử dụng các tiểu sử hư cấu huấn luyện trên bộ giải mã kích thước 12M, 353M và 1B tham số với hai thiết lập độ dài chuỗi 64 và 256 token.

Kết quả thăm dò cho thấy, ngữ cảnh huấn luyện dài giúp giảm đáng kể loss của câu trả lời đúng (từ 1,8 đến 1,9 bit), nhưng phần lớn mức cải thiện này xuất phát từ việc mô hình "đoán mò" tốt hơn trên mặt chữ chung chứ không hẳn do nhận diện đúng chủ thể. Ưu thế ghi nhớ chuẩn xác thực thể chỉ thể hiện rõ ở mô hình nhỏ (12M), trong khi ở mô hình 353M và 1B sự khác biệt không quá rõ ràng. Ngoài ra, nghiên cứu xác nhận việc giữ nguyên thứ tự tài liệu gốc tạo lợi thế ghi nhớ cao hơn việc xáo trộn hoặc chèn đoạn văn nhiễu (filler context).

---

## Nguồn (1)
- [[2026-12-15_radar_Answer_likelihood_and_person-s|Answer likelihood and person-specific recall after a training context change]] · [link](https://arxiv.org/abs/2612.17816) · 📅 Mon, 14 Dec 2026 00:00:00 -0500
