---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-12-04
status: draft
source_count: 9
---

# Học máy Nâng cao, Học Tăng cường và Điều độ Hệ thống — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Học máy Nâng cao, Học Tăng cường và Điều độ Hệ thống]] · 9 nguồn · 🗓 2026-12-04

## Tổng hợp đầy đủ

Các thuật toán học máy chuyên sâu đạt bước tiến lớn trong tối ưu hóa chi phí và thích ứng liên tục:

- **Học Tăng Cường & Tối Ưu Chi Phí**: TMin chứng minh việc luyện RL cho agent dòng lệnh có thể thực hiện trên GPU phổ thông (4x RTX 6000) bằng cách xoay vòng bài tập adaptive pool, đạt hiệu năng tương đương TMax (vốn dùng 64 GPU H100). Đô thị OccRoute xử lý bài toán RL offline liên tục bằng cách lưu trữ thống kê không gian compact thay vì lưu trữ toàn bộ dữ liệu cũ.
- **Thích ứng Hệ thống trong Thực tế**: Hệ thống **SkillTide** tại Tencent quản lý agent nền tảng ML bằng cách thu thập log vận hành thực tế, phân tích nguyên nhân lỗi và tự chỉnh sửa code kỹ năng (skill code), tạo bánh đà dữ liệu cho 30 đội ngũ sử dụng. **SLED-LoRA** giải quyết việc mô hình LLM phải học dữ liệu mới liên tục mà không có metadata bài toán bằng cách đo độ dài mô tả tối thiểu (MDL) để tự quyết định khi nào cần mở thêm adapter LoRA mới.
- **Tối ưu Hóa Công Nghiệp & Vật Lý**: Khung **PACT** giải quyết bài toán lập kế hoạch xưởng sản xuất (Job-Shop Scheduling) dưới 16 kết hợp ràng buộc thời gian khác nhau chỉ bằng một policy duy nhất, vượt 4,01% so với các quy tắc điều độ tốt nhất. **DistillCast** ứng dụng Preference Optimization kết hợp tự chắt lọc từ dữ liệu radar tương lai để dự báo chính xác vị trí mưa cực đoan. **DPSA** khắc phục hiện tượng lệch không gian do dòng chảy (advection) trong các mô hình U-Net dự báo thời tiết và chất lưu bằng cách dùng decoder dự đoán trường dịch chuyển feature map.

## Nguồn (9)
- [[2026-12-04_radar_TMin_Efficiently_Post-Training|TMin: Efficiently Post-Training Terminal Agents Enables Studying Reward Hacking with Academic Compute]] · [link](https://arxiv.org/abs/2612.04874) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_Similarity_Is_Not_Recurrence_S|Similarity Is Not Recurrence: Self-Normalized Occupancy Routing for Continual Offline Navigation]] · [link](https://arxiv.org/abs/2612.05201) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_SLED-LoRA_Streaming_LoRA_Exper|SLED-LoRA: Streaming LoRA Expert Discovery for Metadata-Free Continual Adaptation of Large Language Models]] · [link](https://arxiv.org/abs/2612.05200) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_SKILLTIDE_Managing_the_Tencent|SKILLTIDE: Managing the Tencent Machine Learning Platform Agent with Evolving Skills]] · [link](https://arxiv.org/abs/2612.04441) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_Online_Planning_for_Continuous|Online Planning for Continuous Robust POMDPs with Formal Guarantees]] · [link](https://arxiv.org/abs/2612.05173) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_Learning_a_Unified_Policy_for_|Learning a Unified Policy for Flexible Job-Shop Scheduling With Composable Timing Rules]] · [link](https://arxiv.org/abs/2612.05285) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_DistillCast_On-Policy_Preferen|DistillCast: On-Policy Preference Optimization via Self-Distillation for Precipitation Nowcasting]] · [link](https://arxiv.org/abs/2612.05292) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_Deeper_in_the_Tropics_Transfer|Deeper in the Tropics: Transferable Neural Scheduling on Switched Max-Plus Models]] · [link](https://arxiv.org/abs/2612.04583) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_Decoder-Predicted_Skip_Alignme|Decoder-Predicted Skip Alignment for Multiscale Dynamics with Advection]] · [link](https://arxiv.org/abs/2612.04779) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
