---
source_count: 1
sources:
- '[[2026-07-24_ImprovedMeanFlow|2026-07-24 ImprovedMeanFlow]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
summary: "Nhóm mô hình sinh tích hợp gia tốc giải phương trình vi phân vào mục tiêu huấn luyện để tạo mẫu trong rất ít bước hoặc 1 bước (1-NFE)."
aliases: []
---

# Fastforward Generative Models

Nhóm mô hình sinh (diffusion/flow-based) tích hợp việc gia tốc giải phương trình vi phân trực tiếp vào mục tiêu huấn luyện để tạo mẫu trong rất ít bước hoặc 1 bước (1-NFE).

Fastforward Generative Models là một lớp các Diffusion and Flow-based Models được thiết kế đặc biệt nhằm gia tốc quá trình giải phương trình vi phân thông thường hoặc ngẫu nhiên (ODE/SDE) để rút ngắn số lần đánh giá hàm (NFEs) xuống còn rất ít hoặc thậm chí 1 bước duy nhất (1-NFE).

## Các phương pháp tiêu biểu
- **[[Consistency Models]]**: Nhảy cóc từ bước thời gian trung gian trực tiếp đến điểm cuối của quỹ đạo.
- **Consistency Trajectory Models**: Học quỹ đạo giữa bất kỳ hai mốc thời gian nào dựa trên tích phân tường minh.
- **[[MeanFlow]] & [[Improved MeanFlow (iMF)]]**: Mô hình hóa trường vận tốc trung bình qua các khoảng thời gian và giải quyết các bài toán về mục tiêu huấn luyện phụ thuộc mạng.
- **Shortcut Models & IMM**: Khai thác mối quan hệ giữa các bước thời gian hoặc khớp moment.

Các mô hình này đóng vai trò là một "standalone paradigm" (mô hình độc lập) mạnh mẽ, giảm thiểu sự phụ thuộc vào các bộ giải số học nhiều bước truyền thống.

## Liên quan
- [[Các Mô hình Quỹ đạo và Dòng chảy Sinh ra Khác]]