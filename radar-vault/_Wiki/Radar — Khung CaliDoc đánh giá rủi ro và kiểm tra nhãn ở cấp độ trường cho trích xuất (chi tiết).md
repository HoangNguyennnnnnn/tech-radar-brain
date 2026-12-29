---
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-29
---

# Khung CaliDoc đánh giá rủi ro và kiểm tra nhãn ở cấp độ trường cho trích xuất — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Khung CaliDoc đánh giá rủi ro và kiểm tra nhãn ở cấp độ trường cho trích xuất]] · 1 nguồn · 🗓 2026-12-29

## Tổng hợp đầy đủ

Đánh giá độ tin cậy trong trích xuất thông tin tài liệu thường đo lường ở cấp độ token. Tuy nhiên, bài báo (arXiv:2612.17853v1) chỉ ra một "điểm mù" nguy hiểm: trên tập dữ liệu hóa đơn SROIE, bộ gán nhãn LayoutLMv3-Large đạt độ phủ token 90%, nhưng tỷ lệ bao phủ trọn vẹn các trường thông tin (như tên công ty, tổng tiền) lại bằng 0% do bị áp đảo bởi các token nền (background class).

Khung làm việc [[Radar — Khung CaliDoc đánh giá rủi ro và kiểm tra nhãn ở cấp độ trường cho trích xuất|CaliDoc]] khắc phục điều này bằng cách lấy "toàn bộ trường thông tin" làm đơn vị đo lường độ tin cậy. Không cần huấn luyện lại mô hình trích xuất, CaliDoc áp dụng cơ chế kiểm soát rủi ro conformal trên các chuỗi span, giúp đảm bảo độ bao phủ trường thực tế và giảm khoảng cách CovGap. Ngoài ra, CaliDoc còn tích hợp bài kiểm tra ranh giới nhãn (boundary-escape test) giúp các nhà phát triển phát hiện các lỗi dán nhãn sai hoặc ranh giới bị lệch trong các bộ dữ liệu huấn luyện.

---

## Nguồn (1)
- [[2026-12-15_radar_CaliDoc_Calibrated_Field-Level|CaliDoc: Calibrated Field-Level Risk and Annotation Auditing for Document Information Extraction]] · [link](https://arxiv.org/abs/2612.17853) · 📅 Mon, 14 Dec 2026 00:00:00 -0500