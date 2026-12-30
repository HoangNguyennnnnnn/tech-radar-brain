---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-12-30
status: draft
source_count: 1
---

# Mô hình thế giới PhyStory lưu trữ ký ức trình tự thời gian và mô hình hóa — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Mô hình thế giới PhyStory lưu trữ ký ức trình tự thời gian và mô hình hóa]] · 1 nguồn · 🗓 2026-12-30

## Tổng hợp đầy đủ

PhyStory là mô hình thế giới góc nhìn người thứ nhất (egocentric world model) dung lượng 5B tham số, được thiết kế để giải quyết bài toán ghi nhớ sự thay đổi trạng thái của vật thể ngay cả khi chúng đã ra khỏi khung hình. Khác với các mô hình sử dụng cửa sổ trượt (sliding window) làm mất thông tin hành động xen kẽ, PhyStory duy trì toàn bộ lịch sử sự kiện theo trình tự thời gian. Mỗi đoạn video 30 fps có thể xem lại ngữ cảnh tối đa 2.048 khung hình (tương đương 17 phút) được gắn nhãn vị trí camera, bộ khung bàn tay và dấu thời gian.

Mô hình sử dụng mạng backbone lai: lớp FlowDelta chú ý tuyến tính chịu trách nhiệm cập nhật trạng thái liên tục, kết hợp với các lớp block-sparse để truy xuất thông tin chi tiết. Nhờ công nghệ cất nén CausalStream, phiên bản rút gọn 3 bước của PhyStory có thể chạy nhanh hơn thời gian thực ở độ phân giải 480p trên phần cứng B300 hoặc Moore Threads S5000. Kết quả đánh giá cho thấy PhyStory đạt điểm số vượt trội so với Seedance 2.0 trên LotusTea-Bench và chiếm vị trí dẫn đầu tại nhiều bảng xếp hạng về tương tác bàn tay người và bộ nhớ vật thể.

---

## Nguồn (1)
- [[2026-12-30_radar_PhyStory_Technical_Report_Pers|PhyStory Technical Report: Persistent Chronological Memory and Real-Time Egocentric World Modeling]] · [link](https://arxiv.org/abs/2612.42818) · 📅 Tue, 29 Dec 2026 00:00:00 -0500
