---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- DetailTune4D
- H.266/VVC
- FlyVis
- REEL
- HF-Font
updated: '2026-12-20'
status: draft
source_count: 5
---

# Kỹ thuật nén và xử lý thị giác/video trong học máy

> 🔬 Nghiên cứu · 5 nguồn · 🗓 🆕 Mới 2026-12-20

## Điểm chính

- DetailTune4D cải thiện chi tiết cục bộ cho các mô hình Gaussian 4D động, tăng 0.62 dB PSNR trên toàn ảnh và 1.03 dB ở vùng theo vết.
- Tận dụng tiền tố cảnh (learned scene prior) giúp nén video camera cố định góc dài hạn đạt hiệu quả BD-rate tốt hơn 55.7% so với chuẩn H.266/VVC.
- Mô hình thị giác ruồi FlyVis xác nhận các thay đổi về độ tương phản (contrast modulation) có thể làm đảo ngược ước tính hướng chuyển động quang lưu.
- Khung REEL cải thiện khả năng truy xuất video dựa trên thứ tự sự kiện (tăng 19.2 điểm trên VideoComp) và nội dung cục bộ cho MLLM embedder.
- HF-Font trích xuất tính năng tần số cao thông qua bộ lọc high-pass, giúp tạo font chữ ít mẫu (few-shot) với độ trung thực nét chữ vượt trội.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Kỹ thuật nén và xử lý thị giác-video trong học máy (chi tiết)|Kỹ thuật nén và xử lý thị giác/video trong học máy — chi tiết]]

## Nguồn (5)
- [[2026-12-19_radar_DetailTune4D_A_Plug-in_for_Ref|DetailTune4D: A Plug-in for Refining Local Detail in Dynamic Gaussian Models]] · [link](https://arxiv.org/abs/2612.27945) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_Compress_What_You_Cant_Predict|Compress What You Can't Predict: Compressing Long Fixed-Camera Videos with a Learned Scene Prior]] · [link](https://arxiv.org/abs/2612.27955) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_Can_Contrast_Modulation_Revers|Can Contrast Modulation Reverse the Estimated Direction of Rightward Motion at Two Speeds? Correlation Detectors and the FlyVis Optic Flow Model]] · [link](https://arxiv.org/abs/2612.27825) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_REEL_Learning_a_Video_Retrieve|REEL: Learning a Video Retriever to Match Event Order and Local Content]] · [link](https://arxiv.org/abs/2612.23739) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_HF-Font_Few-Shot_Font_Generati|HF-Font: Few-Shot Font Generation via High-Frequency Style Enhancement and Fusion]] · [link](https://arxiv.org/abs/2612.23702) · 📅 Wed, 16 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Hệ thống truyền video ViRAN tối ưu hóa dung lượng mạng 5G]]
- [[Radar — Thị giác Máy tính, Xử lý Video và Tái tạo Hình ảnh (chi tiết)]]