---
type: note
aliases:
- VLM Visual KV Compression
- AQPO
- DeCaF EEG
- BenthicSage
- BLIP-Live-MoD
- AnoCalib
- COMET
- CP-CMKD
source_count: 10
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
updated: '2026-12-27'
---

# Mô hình Thị giác-Ngôn ngữ (VLM) và Nhận thức Đa thức

> 🔬 Nghiên cứu · 10 nguồn · 🗓 🆕 Mới 2026-12-21

## Điểm chính

- Nghiên cứu cơ chế [[Radar — VLM cho video và suy luận không gian|suy luận không gian]] của VLM cho phép cắt giảm hơn 70% dung lượng KV cache thị giác mà không làm giảm độ chính xác.
- AQPO tối ưu hóa chính sách chọn truy vấn thị giác cho bài toán phát hiện vật thể tăng tiến (IVLOD), giảm thiểu hiện tượng quên tri thức cũ.
- Mô hình DeCaF sinh dữ liệu sóng não EEG từ hình ảnh nhưng vẫn bảo tồn chính xác thông tin kích thích thị giác để huấn luyện bộ giải mã.
- Mô hình BenthicSage vượt trội hơn các VLM thương mại từ 14 đến 51 điểm phần trăm trong phân tích hình ảnh sinh vật đáy biển chuẩn CATAMI.
- BLIP-Live-MoD cho phép VLM xử lý video dòng chủ động lựa chọn quan sát thêm các phương thức như độ sâu và hướng mắt khi cần.
- AnoCalib tăng cường khả năng phân biệt bất thường công nghiệp zero-shot cho các mô hình thị giác nền tảng (VFM) tại thời điểm test.
- COMET duy trì tính nhất quán không gian cho World Model; SFT-OPD tinh chỉnh mô hình sinh nhiều ảnh đồng nhất; CP-CMKD ngăn chặn thoái hóa lớp khi chưng cất đa thức.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Mô hình Thị giác-Ngôn ngữ (VLM) và Nhận thức Đa thức (chi tiết)|Mô hình Thị giác-Ngôn ngữ (VLM) và Nhận thức Đa thức — chi tiết]]

## Nguồn (10)
- [[2026-12-19_radar_DAL-PCQA_A_Multi-Task_Benchmar|DAL-PCQA++: A Multi-Task Benchmark for Distortion-Level and Language-Driven Point Cloud Quality Assessment]] · [link](https://arxiv.org/abs/2612.27810) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_COMET_Compositional_Memory_for|COMET: Compositional Memory for Temporally Consistent World Models]] · [link](https://arxiv.org/abs/2612.28018) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_Beyond_Object-Centric_Explanat|Beyond Object-Centric Explanations: A Mechanistic View of Spatial Reasoning in Vision-Language Models]] · [link](https://arxiv.org/abs/2612.27517) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_Advantage-Guided_Query_Policy_|Advantage-Guided Query Policy Optimization for Incremental Vision-Language Object Detection]] · [link](https://arxiv.org/abs/2612.27992) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_Dual_Teacher_On-Policy_Correct|Dual Teacher On-Policy Correction for Multi-Image Fine-Tuning]] · [link](https://arxiv.org/abs/2612.23617) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_DeCaF_Decoder-Calibrated_Flow_|DeCaF: Decoder-Calibrated Flow Matching Preserves Stimulus Information in Synthetic Visual EEG]] · [link](https://arxiv.org/abs/2612.23737) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_Class-Preserving_Cross-Modal_K|Class-Preserving Cross-Modal Knowledge Distillation]] · [link](https://arxiv.org/abs/2612.23525) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_CATAMI-aligned_benchmark_and_v|CATAMI-aligned benchmark and vision-language foundation models for benthic image analysis]] · [link](https://arxiv.org/abs/2612.23650) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_BLIP-Live-MoD_Learning_to_See_|BLIP-Live-MoD: Learning to See Modalities on Demand for Proactive Streaming Video Understanding]] · [link](https://arxiv.org/abs/2612.23680) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_AnoCalib_Unified_Anomaly-aware|AnoCalib: Unified Anomaly-aware Feature Calibration for Zero-shot Industrial Anomaly Detection]] · [link](https://arxiv.org/abs/2612.23687) · 📅 Wed, 16 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Theo dõi trạng thái thị giác VSTAT]]
- [[Radar — Biểu diễn và giải mã tri thức đa phương tiện Vision-Language]]
- [[Radar — Sinh ảnh trực tiếp và sửa lỗi trực quan trong mô hình thị giác-ngôn ngữ (VLM)]]
- [[Radar — Giải mã não và ngôn ngữ — MEG, EEG, fMRI]]
- [[Radar — Phân tích Tín hiệu Sinh học, Thị giác-Âm thanh và Nâng cao Chất lượng Ảnh]]