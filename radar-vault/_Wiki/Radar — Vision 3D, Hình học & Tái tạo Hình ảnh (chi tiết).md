---
type: note
tags: [type/radar, domain/tech, radar-kind/thông-tin, radar-detail]
updated: 2026-12-04
status: draft
source_count: 5
---

# Vision 3D, Hình học & Tái tạo Hình ảnh — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Vision 3D, Hình học & Tái tạo Hình ảnh]] · 5 nguồn · 🗓 2026-12-04

## Tổng hợp đầy đủ

Lĩnh vực thị giác máy tính 3D có nhiều bước tiến về độ chính xác và tính ổn định hình học. Trong kỹ thuật 3DGS, CalibGS đánh giá các vùng ứng viên có sai số cao bằng bằng chứng hình học đa góc nhìn (độ nhất quán chiếu lại, cấu trúc mặt phẳng...) để đưa ra 3 quyết định: lan truyền Gaussian, ràng buộc bề mặt, hoặc từ chối, giúp tránh tạo ra các hạt trôi nổi (floaters) ở vùng thiếu dữ liệu. H-MoGe đưa thông tin lưới người (human mesh) làm mốc kích thước vật lý, kết hợp loss HCAC để giữ tính nhất quán giữa người và cảnh vật xung quanh, giảm tỷ lệ bất thường kích thước người từ 41,54% xuống 2,27%. Trong y tế/pháp y, khung C2F-GCR tái tạo khuôn mặt từ sọ người qua 2 giai đoạn: khôi phục cấu trúc thô bằng module trộn tính năng tự điều biến và tinh chỉnh chi tiết kết cấu thông qua loss tối ưu hóa đa miền. Đối với phân đoạn đám mây điểm, HDBA kết hợp sự tham gia của con người (Human-in-the-loop) với hai nhánh xử lý độc lập cho lớp cũ và lớp mới nhằm giảm nhiễu lẫn nhau. Cuối cùng, nghiên cứu dự báo hình học 3D thưa theo ROI đề xuất mô hình 67k tham số cải thiện chỉ số ADE/FDE nhờ huấn luyện nhận biết vật thể rắn (rigid-aware).

---

## Nguồn (5)
- [[2026-12-04_radar_Human-in-the-Loop_Dual-Branch_|Human-in-the-Loop Dual-Branch Adaptation for Point Cloud Semantic Segmentation Under Domain Shift and Class Mismatch]] · [link](https://arxiv.org/abs/2612.03265) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_H-MoGe_Leveraging_Human-Scale_|H-MoGe: Leveraging Human-Scale Cues for Metric Monocular Geometry]] · [link](https://arxiv.org/abs/2612.03132) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_Forecasting_ROI-Local_Sparse_3|Forecasting ROI-Local Sparse 3D Geometry with Rigid Annotation Proxies]] · [link](https://arxiv.org/abs/2612.03161) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_CalibGS_Calibrated_Selective_G|CalibGS: Calibrated Selective Geometric Completion for 3D Gaussian Splatting]] · [link](https://arxiv.org/abs/2612.03163) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_C2F-GCR_A_Coarse-to-Fine_Two-S|C2F-GCR: A "Coarse-to-Fine" Two-Stage Generative Method for Craniofacial Reconstruction]] · [link](https://arxiv.org/abs/2612.03283) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
