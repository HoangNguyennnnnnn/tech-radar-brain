---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-12-29
status: draft
source_count: 5
---

# Quy hoạch và Tối ưu Thao tác cho Robot — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Quy hoạch và Tối ưu Thao tác cho Robot]] · 5 nguồn · 🗓 2026-12-29

## Tổng hợp đầy đủ

Nghiên cứu về điều khiển robot thao tác phức tạp đang tập trung vào tăng tốc thời gian thực thi và lập kế hoạch tầm xa. Khung Multi-Timescale Coordination (MTC) khắc phục tình trạng thao tác chậm bằng cách kết hợp giám sát thô và mịn, giúp tăng tốc độ thực thi điều khiển 1.62× cho mô hình ACT và 1.45× cho Diffusion Policy. Đối với bài toán thao tác tầm xa, FCP (Future Context Planning) sử dụng Latent World Models tạo ra các subgoal cục bộ khả thi, đưa tỷ lệ thành công từ 48.67% lên 70.67% trong bài kiểm tra Scene2 và đạt 100% trên navigation FourRoom. Fast-MOSAIC giải quyết chi phí tính toán của các kỹ năng phức tạp bằng cách phân tán việc đánh giá chuỗi kỹ năng không tuần tự qua nhiều worker. Đánh giá độ rủi ro va chạm được giải quyết bởi CLAMPS, tạo vùng dự báo chính xác mà không thêm các mode tiếp xúc không hỗ trợ. Ngoài ra, nghiên cứu mô hình Predictive Energy-Based cho thấy chỉ với 514 tham số và một chỉ số ánh sáng đầu vào, hệ thống vẫn duy trì khả năng suy luận trạng thái ẩn chính xác tương đương Bayes filter chuẩn.

## Nguồn (5)
- [[2026-12-16_radar_Beyond_Temporal_Compression_Ac|Beyond Temporal Compression: Accelerating Visuomotor Policy Execution through Multi-Timescale Coordination]] · [link](https://arxiv.org/abs/2612.19693) · 📅 Tue, 15 Dec 2026 00:00:00 -0500
- [[2026-12-15_radar_Imagine_Beyond_Plan_the_Next_F|Imagine Beyond, Plan the Next: Future-Context Planning with Latent World Models]] · [link](https://arxiv.org/abs/2612.18243) · 📅 Mon, 14 Dec 2026 00:00:00 -0500
- [[2026-12-15_radar_Fast-MOSAIC_Parallel_Skill-Cen|Fast-MOSAIC: Parallel Skill-Centric Manipulation Planning via Non-Sequential Search]] · [link](https://arxiv.org/abs/2612.17692) · 📅 Mon, 14 Dec 2026 00:00:00 -0500
- [[2026-12-15_radar_CLAMPS_Trans-Dimensional_Uncer|CLAMPS: Trans-Dimensional Uncertainty Calibration for Contact-Rich Tasks]] · [link](https://arxiv.org/abs/2612.17805) · 📅 Mon, 14 Dec 2026 00:00:00 -0500
- [[2026-12-22_radar_A_Minimal_Action-Conditioned_E|A Minimal Action-Conditioned Energy-Based Predictive Model Learns a Filtering-Sufficient Latent State from a Single Scalar Observation]] · [link](https://arxiv.org/abs/2612.30235) · 📅 Mon, 21 Dec 2026 00:00:00 -0500
