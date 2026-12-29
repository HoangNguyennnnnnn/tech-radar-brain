---
aliases:
- CaliDoc
- Conformal Prediction
- Document Information Extraction
- Field-Level Calibration
- LayoutLMv3
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
type: note
updated: 2026-12-29
---

# Khung CaliDoc đánh giá rủi ro và kiểm tra nhãn ở cấp độ trường cho trích xuất

> 🔬 Nghiên cứu · 1 nguồn · 🗓 🆕 Mới 2026-12-29

## Điểm chính

- Chỉ ra hạn chế của phương pháp Conformal Prediction cấp token trong trích xuất tài liệu: mô hình LayoutLMv3-Large đạt 90% độ phủ token trên SROIE nhưng không phủ nổi một trường hoàn chỉnh nào.
- CaliDoc chuyển đơn vị hiệu chỉnh và tin cậy từ cấp token sang cấp toàn bộ trường (complete-field level).
- Áp dụng kiểm soát rủi ro chuẩn dạng (conformal risk control) trên điểm số span token tối đa để giới hạn tỷ lệ trường bị bỏ lỡ.
- Đóng vai trò như một công cụ [[Radar — Công bằng, thiên kiến và kiểm duyệt nội dung bằng AI|kiểm toán]] nhãn, giúp phát hiện lỗi ranh giới nhãn và định vị sai sót [[Radar — Dữ liệu huấn luyện — chọn bằng mô hình proxy, prompt tổng hợp, gán nhãn có AI|gán nhãn]] thủ công.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Khung CaliDoc đánh giá rủi ro và kiểm tra nhãn ở cấp độ trường cho trích xuất (chi tiết)|Khung CaliDoc đánh giá rủi ro và kiểm tra nhãn ở cấp độ trường cho trích xuất — chi tiết]]

## Nguồn (1)
- [[2026-12-15_radar_CaliDoc_Calibrated_Field-Level|CaliDoc: Calibrated Field-Level Risk and Annotation Auditing for Document Information Extraction]] · [link](https://arxiv.org/abs/2612.17853) · 📅 Mon, 14 Dec 2026 00:00:00 -0500