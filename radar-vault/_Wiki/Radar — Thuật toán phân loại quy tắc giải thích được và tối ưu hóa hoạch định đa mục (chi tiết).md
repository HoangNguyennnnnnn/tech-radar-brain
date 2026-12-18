---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-12-18
status: draft
source_count: 2
---

# Thuật toán phân loại quy tắc giải thích được và tối ưu hóa hoạch định đa mục — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Thuật toán phân loại quy tắc giải thích được và tối ưu hóa hoạch định đa mục]] · 2 nguồn · 🗓 2026-12-18

## Tổng hợp đầy đủ

Tối ưu hóa đa mục tiêu và tính giải thích được là hai yêu cầu quan trọng trong trí tuệ nhân tạo và lập kế hoạch robot. Trong hoạch định robot (robot planning), việc tìm kiếm toàn bộ mặt đầu Pareto (Pareto front) để cân bằng các mục tiêu xung đột thường vượt quá khả năng tính toán. Khung lấy mẫu WM scalarization đề xuất thiết lập các giới hạn trên/dưới toàn cục cho chi phí WM, giúp tạo ra tập mẫu đại diện có độ phủ không gian mục tiêu vượt trội và hiệu quả mẫu cao. Trong mảng học máy giải thích được (interpretable ML), các tập quy tắc Boolean (Boolean rule sets) mang lại khả năng diễn giải cao nhưng việc tìm kiếm trên không gian quy tắc lũy thừa rất tốn kém. Phương pháp BRBP kết hợp hai tiếp cận định giá exact pricing (tìm kiếm generator cho dữ liệu Boolean và mô hình lập trình ràng buộc dựa trên DNFCover cho các ngưỡng tham số), đạt mức tăng tốc trung bình 173 lần trên các benchmark CP4IM và xếp hạng hàng đầu về độ chính xác so với các mô hình học giải thích được khác.

## Nguồn (2)
- [[2026-12-18_radar_Sample-Efficient_Coverage_of_P|Sample-Efficient Coverage of Pareto Fronts for Multi-Objective Robot Planning]] · [link](https://arxiv.org/abs/2612.25613) · 📅 Thu, 17 Dec 2026 00:00:00 -0500
- [[2026-12-18_radar_Optimal_Boolean_Rule_Sets_via_|Optimal Boolean Rule Sets via Cover-Based Branch-and-Price]] · [link](https://arxiv.org/abs/2612.26409) · 📅 Thu, 17 Dec 2026 00:00:00 -0500
