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

# MeanFlow

type: concept
summary: Khung mô hình hóa sinh một bước dựa trên việc học trường vận tốc trung bình thông qua danh tính MeanFlow (MeanFlow identity).
aliases: [MeanFlow framework, MF]

MeanFlow (MF) là một framework mô hình hóa thế hệ một bước (one-step generative modeling) bằng cách học trường vận tốc trung bình ($u$) thay vì trường vận tốc tức thời ($v$) như trong Flow Matching.

## Danh tính MeanFlow (MeanFlow Identity)
Để tránh việc tích phân bất khả thi trong quá trình huấn luyện, MeanFlow thiết lập một quan hệ vi phân giữa vận tốc tức thời và vận tốc trung bình:
$$u(zt) = v(zt) - (t - r) \frac{d}{dt}u(zt)$$
Trong đó đạo hàm theo thời gian được tính bằng tích chéo Jacobian-vector (JVP).

## Những hạn chế và hướng cải tiến
Mặc dù đạt kết quả khích lệ, MeanFlow gốc vướng hai nhược điểm lớn: mục tiêu huấn luyện phụ thuộc vào mạng và tỷ lệ hướng dẫn CFG bị cố định. Các phiên bản kế thừa và cải tiến như [[Improved MeanFlow (iMF)]], AlphaFlow, và Decoupled MeanFlow đã ra đời để khắc phục các hạn chế này.