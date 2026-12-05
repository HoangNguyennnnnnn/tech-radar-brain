---
type: concept
tags:
- type/concept
sources:
- 2026-10-03_arxiv_241118064_Lightweight_Gaze_Estimation_Mo
updated: '2026-12-06'
status: draft
source_count: 1
summary: "Res_CBAM là mô-đun chú ý cải tiến từ CBAM tích hợp kết nối residual nhằm tăng tốc độ hội tụ và ngăn chặn triệt tiêu đạo hàm."
aliases: []
---

# Res_CBAM

Mô-đun chú ý cải tiến từ CBAM tích hợp kết nối residual nhằm tăng tốc độ hội tụ và ngăn chặn hiện tượng triệt tiêu đạo hàm.

## Tổng quan
Res_CBAM là một mô-đun được đề xuất cải tiến từ CBAM, được thiết kế để tối ưu hóa khả năng trích xuất đặc trưng thông qua việc kết hợp hai thành phần chú ý chính là [[Attention Mechanism|Spatial Attention]] và [[Channel Attention]]. Điểm cải tiến cốt lõi của Res_CBAM so với CBAM truyền thống là việc bổ sung các kết nối residual (residual connections), giúp tăng tốc độ hội tụ của mô hình và ngăn chặn hiện tượng biến mất gradient (vanishing gradient) hay triệt tiêu đạo hàm trong quá trình huấn luyện.

## Cơ chế hoạt động và Cấu trúc
Quá trình tính toán trong mô-đun Res_CBAM được thực hiện thông qua các kỹ thuật tối ưu hóa sau:
- **Phép toán:** Sử dụng depthwise separable convolution $3\times 3$ và phép nhân từng phần tử (element-wise multiplication).
- **Luồng dữ liệu:** Kết hợp đặc trưng gốc thông qua kết nối residual để đảm bảo tính ổn định của gradient.

Công thức xác định đầu ra của mô-đun được biểu diễn như sau:
\[F_{out}=F_{res}+F^{\prime\prime\prime}\]

Trong đó, $F_{out}$ là kết quả cuối cùng, $F_{res}$ là thành phần residual và $F^{\prime\prime\prime}$ là đặc trưng sau khi đi qua các khối chú ý. Mô-đun này thường được tích hợp trong các kiến trúc như [[FGI-Net (Lightweight Gaze Estimation Model)]] để nâng cao hiệu quả ước lượng ánh nhìn.