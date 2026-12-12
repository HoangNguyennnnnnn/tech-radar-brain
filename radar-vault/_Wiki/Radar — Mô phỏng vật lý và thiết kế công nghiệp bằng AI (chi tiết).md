---
source_count: 2
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-10
---

# Mô phỏng vật lý và thiết kế công nghiệp bằng AI — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Mô phỏng vật lý và thiết kế công nghiệp bằng AI]] · 2 nguồn · 🗓 2026-12-10

## Tổng hợp đầy đủ

Ứng dụng mạng thần kinh nhân tạo trong thiết kế công nghiệp và mô phỏng vật lý ghi nhận hai cải tiến chính:
1. **Mô phỏng va chạm ô tô ([[Radar — Mô phỏng vật lý và thiết kế công nghiệp bằng AI|DeFormer]])**: Thay thế các phép mô phỏng phần tử hữu hạn (FEA) tốn thời gian, mô hình [[Radar — Mô phỏng vật lý và thiết kế công nghiệp bằng AI|DeFormer]] dự báo hình dạng biến dạng của lưới xe hơi dựa trên tham số thời gian và thuộc tính nút. Bằng cách bọc giai đoạn toàn cục của GeoTransolver trong cơ chế chú ý lân cận và thêm bộ sửa lỗi tiếp xúc, DeFormer giảm 20% sai số vị trí trên tập dữ liệu PX Yaris, triệt tiêu hiện tượng nhiễu bề mặt và va chạm xuyên lưới.
2. **Tạo thiết kế mỹ thuật Komorebi**: Kết hợp mạng thần kinh sâu phân loại ảnh độ sâu với thuật toán tiến hóa để tối ưu hóa tham số thuật toán sinh. Kết quả thử nghiệm cho thấy sự tương quan chặt chẽ giữa hàm tổn thất của mô hình và đánh giá định lượng của con người về hiệu ứng ánh sáng xuyên qua kẽ lá (Komorebi).

---

## Nguồn (2)
- [[2026-12-10_radar_Creation_Method_of_Komorebi_De|Creation Method of Komorebi Design Using Deep Learning and Evolutionary Algorithm]] · [link](https://arxiv.org/abs/2612.14083) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_DeFormer_Deformation_Transform|DeFormer: Deformation Transformers with Contact-Aware Local Corrections for Full-Vehicle Crash Simulation]] · [link](https://arxiv.org/abs/2612.13879) · 📅 Thu, 10 Dec 2026 00:00:00 -0500