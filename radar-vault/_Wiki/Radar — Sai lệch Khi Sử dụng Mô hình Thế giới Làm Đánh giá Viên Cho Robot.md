---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-summary
aliases:
- TwinTrial
- Ego-100k
- World Models
- Robot Policy Evaluation
- False Failures
- Offline Evaluation
updated: '2026-12-21'
status: draft
source_count: 1
---

# Sai lệch Khi Sử dụng Mô hình Thế giới Làm Đánh giá Viên Cho Robot

> ⚠️ Vấn đề · 1 nguồn · 🗓 🆕 Mới 2026-12-18

## Vấn đề

- Mô hình thế giới có thể đạt tương quan xếp hạng tổng thể hoàn hảo ($\tau=1$) với thực tế nhưng vẫn đưa ra nhận định sai ở 46% lượt thử nghiệm lẻ và đánh giá thấp tỷ lệ thành công của robot tới 43 điểm phần trăm. · 🗓 2026-12-18
- Gần như tất cả các lỗi của mô hình thế giới khi làm bộ đánh giá đều thuộc dạng "từ chối nhầm": các thao tác thực tế robot làm thành công lại được mô hình thế giới dựng thành các thất bại rõ rệt. · 🗓 2026-12-18
- Ngay cả trên các chuyển động đã được đo đạc chuẩn, mô hình thế giới chỉ tái tạo được từ 39% đến 61% kết quả thực tế, cho thấy các báo cáo lạc quan trước đây về việc dùng mô hình thế giới thay thế thử nghiệm thực là chưa đáng tin cậy. · 🗓 2026-12-18

## Điểm chính

- Đề xuất giao thức đối chiếu cặp TwinTrial trên tay máy Franka DROID với 419 lượt dùng thử thực tế.
- Xây dựng mô hình Ego-100k được tiền huấn luyện trên 100,000 video góc nhìn người dùng mà không cần hiệu chỉnh camera.
- Khẳng định chỉ số tương quan thống kê (correlation) không đồng nghĩa với độ đồng thuận chi tiết (agreement) trong đánh giá chính sách robot.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Sai lệch Khi Sử dụng Mô hình Thế giới Làm Đánh giá Viên Cho Robot (chi tiết)|Sai lệch Khi Sử dụng Mô hình Thế giới Làm Đánh giá Viên Cho Robot — chi tiết]]

## Nguồn (1)
- [[2026-12-18_radar_Correlation_Is_Not_Agreement_R|Correlation Is Not Agreement: Rethinking World Models as Robot Policy Evaluators]] · [link](https://arxiv.org/abs/2612.26425) · 📅 Thu, 17 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Tối ưu hoá chính sách chuyển hướng robot bằng Test-Time Training]]
- [[Radar — Khung thế giới và mô hình hành động thế giới trong robot]]
- [[Radar — Mô hình thế giới trong dự đoán động lực học robot]]