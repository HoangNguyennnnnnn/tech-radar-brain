---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-12-21
status: draft
source_count: 10
---

# Mô hình Thị giác-Ngôn ngữ (VLM) và Nhận thức Đa thức — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Mô hình Thị giác-Ngôn ngữ (VLM) và Nhận thức Đa thức]] · 10 nguồn · 🗓 2026-12-21

## Tổng hợp đầy đủ

Các mô hình thị giác-ngôn ngữ (VLM) và đa phương thức đang phát triển mạnh mẽ về cả hiệu năng lẫn khả năng tối ưu tài nguyên. Một nghiên cứu cơ chế sâu vào VLM tiết lộ rằng sự tương tác giữa các token nền (background tokens) cung cấp ngữ cảnh không gian cốt lõi cho suy luận. Bằng cách chỉ giữ ngữ cảnh đầy đủ ở các đầu chú ý chuyên biệt cho nền và nén KV cache ở các đầu khác, dung lượng KV cache thị giác được giải phóng tới 70% mà vẫn duy trì độ chính xác cao.

Trong ứng dụng phát hiện vật thể tăng tiến (IVLOD), phương pháp AQPO (Advantage-guided Query Policy Optimization) coi việc chọn truy vấn trong GroundingDINO như một bài toán tối ưu hóa rời rạc on-policy. AQPO giúp mô hình tiếp thu các lớp đối tượng mới mà không dịch chuyển phân phối truy vấn cũ, khắc phục hiện tượng quên tri thức. Đối với video dòng, BLIP-Live-MoD giới thiệu cơ chế thăm dò chủ động (proactive probes), cho phép mô hình tự quyết định khi nào cần phản hồi và khi nào cần quan sát thêm dữ liệu độ sâu hoặc hướng nhìn, đạt điểm F1 37.0 trên MM-ProBench mà chỉ tốn một nửa số khung hình quan sát.

Trong mảng y sinh và môi trường, DeCaF ứng dụng flow matching được hiệu chỉnh bởi bộ giải mã EEG băng giá để sinh tín hiệu não giữ nguyên thông tin hình ảnh gợi mở. Việc bổ sung dữ liệu DeCaF giúp tăng tỷ lệ truy xuất top-5 trên EEG thực tế từ 71.8% lên 82.6%. Trong nghiên cứu đại dương, mô hình BenthicSage (được tinh chỉnh trên tập dữ liệu Benthic-VLBench chuẩn hóa theo phân loại CATAMI) vượt qua các VLM thương mại tới 14-51% về độ chính xác phân tích thảm sinh vật đáy biển với chi phí suy luận rẻ hơn nhiều.

Đối với các ứng dụng công nghiệp và đồ họa: AnoCalib cung cấp cơ chế hiệu chỉnh đặc trưng test-time không cần nhãn (zero-shot), nâng chỉ số F1 và AUPRO lên tới 22.9% và 11.0% trong phát hiện lỗi sản xuất. Khung COMET tích hợp bộ nhớ thành phần giúp World Model giữ tính nhất quán không gian khi nhân vật quay lại các vùng cảnh cũ trong môi trường Minecraft. Phương pháp tinh chỉnh SFT-OPD kết hợp giáo viên đơn ảnh và đa ảnh để sinh chuỗi hình ảnh giữ nguyên đặc trưng nhân vật. Cuối cùng, CP-CMKD giới thiệu kỹ thuật chưng cất tri thức đa thức bảo tồn cấu trúc lớp, và bộ benchmark DAL-PCQA++ cung cấp 46,046 cặp hỏi đáp để đánh giá chất lượng đám mây điểm.

---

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
