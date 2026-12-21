---
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-detail
type: note
updated: 2026-12-18
---

# Sai lệch Khi Sử dụng Mô hình Thế giới Làm Đánh giá Viên Cho Robot — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Sai lệch Khi Sử dụng Mô hình Thế giới Làm Đánh giá Viên Cho Robot]] · 1 nguồn · 🗓 2026-12-18

## Tổng hợp đầy đủ

Mô hình thế giới ngày càng được dùng nhiều để đánh giá chính sách điều khiển robot mà không cần chạy thực tế. Đơn vị nghiên cứu đã thực hiện một kiểm toán độc lập thông qua giao thức **[[Radar — Sai lệch Khi Sử dụng Mô hình Thế giới Làm Đánh giá Viên Cho Robot|TwinTrial]]** để đo lường độ tin cậy thực sự của các bộ đánh giá này. 
Nghiên cứu phát hiện một sai lệch nguy hiểm: một mô hình thế giới có thể xếp hạng đúng thứ tự từ tốt đến kém của các chính sách, nhưng khi đi vào từng lượt chạy cụ thể, nó lại đoán sai tới gần một nửa số trường hợp. Đáng chú ý, mô hình thế giới bị hiện tượng "bi quan thái quá" khi liên tục biến các thao tác gắp thành công ngoài đời thành các cảnh quay thất bại trong mô phỏng. Kết quả này cảnh báo việc sử dụng mô hình thế giới để chấm điểm robot có thể dẫn đến việc loại bỏ nhầm các chính sách điều khiển tốt.

---

## Nguồn (1)
- [[2026-12-18_radar_Correlation_Is_Not_Agreement_R|Correlation Is Not Agreement: Rethinking World Models as Robot Policy Evaluators]] · [link](https://arxiv.org/abs/2612.26425) · 📅 Thu, 17 Dec 2026 00:00:00 -0500