---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-12-23
status: draft
source_count: 3
---

# Phương pháp tối ưu hóa bộ kiểm thử và kiểm định an toàn hệ thống ML — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Phương pháp tối ưu hóa bộ kiểm thử và kiểm định an toàn hệ thống ML]] · 3 nguồn · 🗓 2026-12-23

## Tổng hợp đầy đủ

Các phương pháp tiên tiến giúp nâng cao độ tin cậy và tối ưu hóa chi phí kiểm thử cho phần mềm và hệ thống Học máy (ML):
- **Tối ưu bộ test SubmodTSO (Bài 3):** Khác với các phương pháp heuristic ngẫu nhiên, SubmodTSO mô hình hóa việc chọn lọc và sắp xếp ưu tiên bài test thành bài toán tối đa hóa hàm cận mô-đun tăng đơn điệu. Hoạt động hoàn toàn ở chế độ hộp đen (chỉ cần đầu ra test, không cần mã nguồn), thuật toán tham lam gia tốc đem lại độ chuẩn xác cao trên benchmark Defects4J v2.0.
- **Đánh giá an toàn thời gian thực HBVS (Bài 38):** Các hệ thống lái tự động (ADS) thử nghiệm trong môi trường mô phỏng thường gặp các tình huống chưa từng được test khi vận hành thực tế. HBVS chiếu trạng thái ẩn của mô hình thành một không gian vectơ hành vi để phân loại tức thì cửa sổ hoạt động hiện tại thuộc dạng: untested, tested-passing, tested-mixed hay tested-failing, giúp hệ thống nhận diện sớm nguy cơ lệch làn hay lỗi cảm biến.
- **Sửa Grammar tự động cho Fuzzing (Bài 49):** Nhận diện ngữ pháp vừa dùng để phân tích (parsing) vừa dùng để sinh dữ liệu (producing), kỹ thuật sửa đổi 2 pha sử dụng nới lỏng để tăng khả năng parse và thắt chặt để hạn chế sinh mẫu lỗi. Kết hợp với định vị lỗi spectrum-based, phương pháp tạo ra các ngữ pháp chất lượng cao cho các công cụ fuzzing phần mềm.

---

## Nguồn (3)
- [[2026-12-23_radar_SubmodTSO_Effective_Blackbox_T|SubmodTSO: Effective Blackbox Test Suite Optimization using Submodular Objectives]] · [link](https://arxiv.org/abs/2612.33797) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-23_radar_Runtime_Test_Adequacy_for_ML-E|Runtime Test Adequacy for ML-Enabled Systems in Test-Based Behavior Vector Spaces]] · [link](https://arxiv.org/abs/2612.34104) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-23_radar_Repairing_Grammars_for_Parsing|Repairing Grammars for Parsing and Producing]] · [link](https://arxiv.org/abs/2612.32514) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
