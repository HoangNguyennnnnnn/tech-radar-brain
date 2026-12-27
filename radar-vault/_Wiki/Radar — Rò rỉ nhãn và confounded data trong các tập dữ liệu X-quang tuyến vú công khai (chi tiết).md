---
type: note
tags: [type/radar, domain/tech, radar-kind/vấn-đề, radar-detail]
updated: 2026-12-27
status: draft
source_count: 1
---

# Rò rỉ nhãn và confounded data trong các tập dữ liệu X-quang tuyến vú công khai — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Rò rỉ nhãn và confounded data trong các tập dữ liệu X-quang tuyến vú công khai]] · 1 nguồn · 🗓 2026-12-27

## Tổng hợp đầy đủ

Nghiên cứu thử nghiệm kiểm soát tiền huấn luyện (chỉ nhìn vào hình học ảnh, kết cấu chung, hoặc mã định danh tệp) trên 6 tập dữ liệu X-quang tuyến vú công khai để kiểm tra hiện tượng rò rỉ nhãn. Kết quả cho thấy mô hình thu được hiệu suất cao nhưng không mang giá trị chẩn đoán:
- Tại tập KAU-BCMD, yếu tố hình học ảnh tiên đoán lớp BI-RADS đạt AUC tuyệt đối 1.0000; sau khi đổi kích thước, kết cấu ảnh vẫn đạt AUC 0.847.
- Tại CMMD, mã tiền tố bộ sưu tập đạt AUC 0.7753, và thứ tự định danh đạt AUC 0.9926.
Các tác giả đã phát hành mã nguồn và bảng dữ liệu dẫn xuất nhằm thiết lập cổng kiểm soát chất lượng dữ liệu y tế trước khi huấn luyện.

---

## Nguồn (1)
- [[2026-12-27_radar_Label_leakage_through_file_hea|Label leakage through file headers: geometry and batch confounds in public mammography datasets, and a pre-training acceptance gate]] · [link](https://arxiv.org/abs/2611.32899) · 📅 Sat, 26 Dec 2026 00:00:00 -0500
