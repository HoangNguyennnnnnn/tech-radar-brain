---
type: concept
tags:
- type/concept
sources:
- 2026-10-04_arxiv_260803244_UniNav_A_Unified_World-Action_
updated: '2026-12-06'
status: draft
source_count: 1
aliases: ["UniNav Fast", "UniNav-Fast Inference Mode"]
summary: "UniNav-Fast tối ưu tốc độ của UniNav bằng cách bỏ token hình ảnh tương lai và dùng attention bất đối xứng để tăng tốc suy luận."
---

# UniNav-Fast

Biến thể tối ưu tốc độ của [[UniNav]] thông qua việc loại bỏ các token hình ảnh tương lai và sử dụng attention bất đối xứng để tăng tốc suy luận mà không làm giảm độ chính xác quỹ đạo.

## Cơ chế Attention bất đối xứng và Tối ưu hóa Suy luận

**UniNav-Fast** được thiết kế để đạt hiệu suất suy luận nhanh hơn bằng cách loại bỏ các token hình ảnh tương lai (future image tokens) trong giai đoạn kiểm thử. Trong quá trình huấn luyện, mô hình sử dụng một mặt nạ chú ý bất đối xứng (asymmetric attention mask) để ngăn chặn tất cả các non-future tokens truy cập vào các noisy future-video tokens. 

Cấu trúc attention bất đối xứng này cho phép hệ thống tách biệt quá trình dự đoán [[Waypoint tokens]] ra khỏi các token ảnh nhiễu. Trong thời gian suy luận (inference), UniNav-Fast thực hiện các tối ưu hóa sau:
*   Loại bỏ hoàn toàn các future-video tokens.
*   Trực tiếp lấy mẫu quỹ đạo waypoint (waypoint trajectory).
*   Tránh việc thực hiện khử nhiễu (denoising) cho future-video và giải mã VAE, giúp giảm thiểu đáng kể khối lượng tính toán.

## Hiệu suất thực nghiệm và So sánh

So với phiên bản [[UniNav-Full]], UniNav-Fast duy trì được độ chính xác quỹ đạo tương đương nhưng với độ trễ thấp hơn nhiều. Với bộ lấy mẫu 2 bước mặc định, UniNav-Fast giảm độ trễ từ $0.389$ s (của [[UniNav-Full]]) xuống còn $0.212$ s nhờ việc lược bỏ các token hình ảnh tương lai và quá trình giải mã video.

Dưới đây là bảng so sánh hiệu suất của UniNav-Fast dựa trên số lượng bước khử nhiễu (Number of Function Evaluations - NFE):

| Biến thể | Số bước (NFE) | ATE | RPE | Độ trễ (giây) |
| :--- | :---: | :---: | :---: | :---: |
| UniNav-Fast (1 step) | 1 | 0.318 | 0.123 | 0.109 |
| UniNav-Fast (2 steps) | 2 | 0.316 | 0.122 | 0.212 |

Các chỉ số thực nghiệm cho thấy ngay cả với cấu hình 1 bước denoising, UniNav-Fast vẫn đạt được tốc độ xử lý ấn tượng (0.109 giây) trong khi vẫn đảm bảo các sai số quỹ đạo (ATE và RPE) ở mức thấp, tối ưu cho các tác vụ điều hướng thời gian thực.