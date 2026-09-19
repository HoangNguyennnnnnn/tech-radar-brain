---
aliases:
- Generative Flow Models
source_count: 1
sources:
- '[[2026-07-24_ImprovedMeanFlow|2026-07-24 ImprovedMeanFlow]]'
status: draft
summary: Tổng hợp các mô hình sinh dựa trên dòng chảy và phương trình vi phân nhằm
  tăng tốc suy luận mà không làm giảm chất lượng mẫu.
tags:
- type/concept
type: concept
updated: '2026-07-24'
---

# Flow Matching và Các Biến Thể Tạo Sinh

Tổng hợp các mô hình dựa trên dòng chảy (Flow-based generative models), bao gồm [[Flow Matching]], [[Consistency Models]], [[improved MeanFlow (iMF)]] và các biến thể quỹ đạo thời gian.

## Phân loại các Phương pháp Mô hình Dòng chảy

Các mô hình sinh dựa trên dòng (Flow) và phương trình vi phân đã phát triển qua nhiều hình thái nhằm tăng tốc độ suy luận mà không làm giảm chất lượng mẫu. [[Consistency Models]] định nghĩa quá trình như một cú nhảy từ bước thời gian trung gian trực tiếp đến điểm cuối của quỹ đạo. Trong khi đó, Consistency Trajectory Models hướng đến việc học quỹ đạo giữa bất kỳ hai mốc thời gian nào thông qua việc giải tường minh các phương trình [[ODE/SDE]] trong quá trình huấn luyện. [[Flow Map Matching và Các Phương pháp Tạo sinh Dòng chảy|Flow Map Matching]] thực hiện hồi quy các đạo hàm bậc không và bậc nhất của các trường dòng. Shortcut Models xây dựng dựa trên mối quan hệ giữa hai mốc thời gian và điểm trung điểm của chúng, còn IMM khai thác việc khớp mô men (moment matching) tại các mốc thời gian khác nhau.

## Quan hệ giữa Flow Matching và MeanFlow

[[Flow Matching]] học trường vận tốc kết nối phân phối tiên nghiệm và dữ liệu. Để rút gọn số bước suy luận (NFE), [[MeanFlow]] tham số hóa vận tốc trung bình qua hai mốc thời gian $r$ và $t$. Một số biến thể cải tiến bao gồm AlphaFlow (phân rã mục tiêu [[MeanFlow]] và áp dụng lịch trình nội suy từ [[Flow Matching]] sang [[MeanFlow]]) và Decoupled [[MeanFlow]] (tinh chỉnh các mô hình Flow Matching đã huấn luyện trước thành MeanFlow bằng cách điều kiện hóa các khối cuối vào một mốc thời gian thứ hai). CMT bổ sung giai đoạn huấn luyện trung gian dùng mục tiêu hồi quy tường minh từ mô hình Flow Matching tiền huấn luyện trước khi chuyển sang huấn luyện các mô hình [[Fastforward Generative Models]].

## Liên quan
- [[Công nghệ Tạo sinh]]
- [[Thị giác Máy tính]]
- [[Flow Map Matching và Các Phương pháp Tạo sinh Dòng chảy]]
- [[Cấu hình và Siêu tham số Huấn luyện iMF]]
- [[Tài liệu Tham khảo Các Nghiên cứu Tạo sinh và Thị giác Máy tính]]
- [[ImageNet và Các Tài liệu Tham khảo Liên quan]]
- [[Improved MeanFlow (iMF)]]