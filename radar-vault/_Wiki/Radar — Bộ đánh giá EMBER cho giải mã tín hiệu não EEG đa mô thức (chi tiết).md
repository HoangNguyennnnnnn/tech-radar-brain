---
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-30
---

# Bộ đánh giá EMBER cho giải mã tín hiệu não EEG đa mô thức — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Bộ đánh giá EMBER cho giải mã tín hiệu não EEG đa mô thức]] · 1 nguồn · 🗓 2026-12-30

## Tổng hợp đầy đủ

Lĩnh vực giải mã tín hiệu điện não đồ (EEG) sang các dạng dữ liệu đa mô thức (hình ảnh, video, văn bản) lâu nay gặp khó khăn do thiếu quy tắc đánh giá nhất quán và chịu ảnh hưởng quá lớn bởi các generative prior. [[Radar — Bộ đánh giá EMBER cho giải mã tín hiệu não EEG đa mô thức|EMBER]] ra đời như một khung benchmark chuẩn hóa nhằm đánh giá khả năng chuyển giao biểu diễn của các mô hình EEG.

[[Radar — Bộ đánh giá EMBER cho giải mã tín hiệu não EEG đa mô thức|EMBER]] tập hợp 468 giờ dữ liệu ghi EEG từ 11 tập dữ liệu mở, chia thành 6 nhiệm vụ truy xuất và tái tạo. Hệ thống thực hiện so sánh 16 kiến trúc mô hình và 3 mô hình nền tảng sóng não thông qua một bộ chuyển đổi tuyến tính dùng chung (shared linear adapter) và bộ tạo đóng nén (frozen generators). Việc đưa vào các nhóm đối chứng chuẩn giúp [[Radar — Bộ đánh giá EMBER cho giải mã tín hiệu não EEG đa mô thức|EMBER]] phân tách rõ ràng năng lực biểu diễn thực sự của [[Radar — Bộ đánh giá EMBER cho giải mã tín hiệu não EEG đa mô thức|tín hiệu EEG]] so với năng lực tự sinh của các mô hình generative.

---

## Nguồn (1)
- [[2026-12-30_radar_EMBER_Benchmarking_EEG-to-Mult|EMBER: Benchmarking EEG-to-Multimodal Retrieval and Reconstruction]] · [link](https://arxiv.org/abs/2612.43585) · 📅 Tue, 29 Dec 2026 00:00:00 -0500