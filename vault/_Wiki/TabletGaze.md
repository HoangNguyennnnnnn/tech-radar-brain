---
type: concept
tags:
- type/concept
sources:
- 2026-10-03_arxiv_160605814_Eye_Tracking_for_Everyone
updated: '2026-12-06'
status: draft
source_count: 1
aliases: ["TabletGaze Dataset", "Bộ dữ liệu TabletGaze"]
summary: "TabletGaze là tập dữ liệu chuẩn đánh giá các mô hình Appearance-Based Gaze Estimation trên thiết bị máy tính bảng."
---

# TabletGaze

TabletGaze là một tập dữ liệu chuẩn (benchmark) được thiết kế để đánh giá các mô hình [[Appearance-Based Gaze Estimation]] trên thiết bị máy tính bảng.

## Đặc điểm tập dữ liệu
Tập dữ liệu TabletGaze bao gồm các bản ghi được thu thập từ tổng cộng 51 đối tượng tham gia. Qua quá trình sàng lọc, các nhà nghiên cứu xác định có 40 đối tượng có thể sử dụng được cho các tác vụ huấn luyện và đánh giá mô hình.

## Hiệu năng và So sánh thực nghiệm
Trong các thử nghiệm so sánh, phương pháp kết hợp giữa [[AlexNet]] và SVR đã chứng minh được hiệu quả vượt trội khi vượt qua tất cả các phương pháp state-of-the-art hiện có trên tập dữ liệu TabletGaze. 

Dưới đây là bảng thống kê chi tiết sai số (Error) của các phương pháp và mô hình khác nhau khi thực hiện trên TabletGaze:

| Phương pháp / Mô hình | Error |
| :--- | :--- |
| Center | 7.54 |
| TurkerGaze [41] | 4.77 |
| TabletGaze (implementation) | 4.04 |
| MPIIGaze [43] | 3.63 |
| TabletGaze [13] | 3.17 |
| [[AlexNet]] [20] | 3.09 |
| [[iTracker]] (ours) | 2.58 |

Kết quả thực nghiệm cho thấy mô hình [[iTracker]] (ours) đạt mức sai số thấp nhất ($2.58$), khẳng định độ chính xác cao trong bài toán ước lượng ánh mắt trên môi trường máy tính bảng so với các phương pháp truyền thống và các biến thể khác của [[AlexNet]].

## Liên quan
- [[Gaze Estimation Benchmark Results (MPIIGaze & Gaze360)]]
- [[GazeTR Benchmarks]]
- [[Gaze Estimation Datasets]]
- [[Appearance-Based Gaze Estimation — Bảng số liệu (nguồn)]]
- [[MPIIGaze]]