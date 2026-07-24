---
source_count: 1
sources:
- '[[2026-07-24_ImprovedMeanFlow|2026-07-24 ImprovedMeanFlow]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
---

# Improved MeanFlow (iMF)

type: concept
summary: Framework mô hình hóa thế hệ một bước (one-step generative modeling) cải tiến từ MeanFlow, đạt 1.72 FID trên ImageNet 256x256 mà không cần chưng cất hay mô hình pre-trained.
aliases: [iMF, Improved MeanFlow, Improved Mean Flows]

Improved MeanFlow (iMF) là phiên bản nâng cấp của [[MeanFlow]] nhằm khắc phục các điểm yếu cốt lõi trong mục tiêu huấn luyện và cơ chế hướng dẫn (guidance), cho phép tạo ảnh một bước (1-NFE) với chất lượng cao, đạt 1.72 FID trên ImageNet 256×256 khi huấn luyện từ đầu (trained from scratch).

## Các vấn đề cốt lõi của MeanFlow gốc và giải pháp của iMF
1. **Mục tiêu huấn luyện phụ thuộc vào mạng (Network-dependent target)**: [[MeanFlow]] gốc sử dụng mục tiêu giả dựa vào chính dự đoán của mạng $u_\theta$, dẫn đến bài toán hồi quy phi chuẩn. iMF cải tiến bằng cách tái cấu trúc thành bài toán hồi quy dựa trên vận tốc tức thời (instantaneous velocity $v$) và tái tham số hóa qua dự đoán vận tốc trung bình $u$, giúp ổn định hóa quá trình huấn luyện.
2. **Cố định thang đo hướng dẫn (Fixed Guidance Scale)**: [[MeanFlow]] gốc cố định hệ số hướng dẫn phân loại tự do (CFG) ngay từ trước khi huấn luyện, làm giảm tính linh hoạt tại thời điểm suy luận (inference). iMF chuyển đổi hướng dẫn thành các biến điều kiện (conditioning variables) rõ ràng, cho phép thay đổi linh hoạt cả khi huấn luyện lẫn suy luận.

## Kiến trúc và Hiệu năng
iMF áp dụng cơ chế điều kiện hóa trong ngữ cảnh (in-context conditioning) để xử lý nhiều loại điều kiện khác nhau một cách gọn nhẹ, nâng cao hiệu suất mà không cần dùng đến các kỹ thuật chưng cất (distillation) phức tạp. Phương pháp này thu hẹp đáng kể khoảng cách giữa các mô hình một bước và mô hình đa bước trong lĩnh vực Diffusion and Flow-based Models.

Xem thêm: [[MeanFlow]], Flow Matching, [[Consistency Models]], [[Fastforward Generative Models]].