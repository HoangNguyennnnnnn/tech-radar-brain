---
type: note
tags: [type/radar, domain/tech, radar-kind/vấn-đề, radar-detail]
updated: 2026-12-18
status: draft
source_count: 1
---

# Hạn chế Kiến trúc Xử lý Tách rời trên Robot Xã hội — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Hạn chế Kiến trúc Xử lý Tách rời trên Robot Xã hội]] · 1 nguồn · 🗓 2026-12-18

## Tổng hợp đầy đủ

Một nghiên cứu tổng quan hệ thống về việc tích hợp LLM vào robot xã hội trong giai đoạn 2023–2026 chỉ ra rào cản lớn về kiến trúc tính toán. Mô hình phổ biến hiện nay phân tách chức năng: cảm nhận (perception) xử lý tại robot, trong khi nhận thức (cognition) dựa hoàn toàn vào dịch vụ đám mây qua chuỗi gọi từ xa. 
Do độ trễ là thuộc tính tích lũy của toàn bộ chuỗi kết nối, các thất bại tương tác xảy ra chủ yếu do Robot không kịp phản hồi đúng thời điểm giao tiếp tự nhiên. Mặc dù các kỹ thuật nén mô hình cho phép chạy LLM 13B trên thiết bị với độ trễ 1 giây đã khả thi, các bài báo hệ thống vẫn tiếp tục bỏ qua việc tối ưu phân bổ này. Nghiên cứu đề xuất một khung thiết kế bắt buộc các nhà phát triển phải phân tầng năng lực tính toán và công khai chi phí độ trễ tương ứng cho từng thành phần phần cứng.

---

## Nguồn (1)
- [[2026-12-18_radar_Large_Language_Models_on_Socia|Large Language Models on Social Robots: The Cost of Remote Placement and a Pre-Build Decision Procedure]] · [link](https://arxiv.org/abs/2612.25201) · 📅 Thu, 17 Dec 2026 00:00:00 -0500
