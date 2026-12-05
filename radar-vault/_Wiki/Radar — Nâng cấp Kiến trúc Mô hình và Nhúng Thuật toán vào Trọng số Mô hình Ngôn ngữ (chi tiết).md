---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-12-05
status: draft
source_count: 4
---

# Nâng cấp Kiến trúc Mô hình và Nhúng Thuật toán vào Trọng số Mô hình Ngôn ngữ — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Nâng cấp Kiến trúc Mô hình và Nhúng Thuật toán vào Trọng số Mô hình Ngôn ngữ]] · 4 nguồn · 🗓 2026-12-05

## Tổng hợp đầy đủ

Các cải tiến về kiến trúc mô hình tập trung vào tối ưu hóa chi phí tính toán và mở rộng khả năng thực thi. Đối với mô hình ngôn ngữ lặp (Looped LLMs), bài báo số 2 chỉ ra việc tăng số vòng lặp mang lại hiệu quả giảm dần khi mô hình lớn hơn. Nhóm nghiên cứu đề xuất Final-Loop Mixture, chạy hai nhánh song song ở vòng lặp cuối cùng cùng với một cổng học (learned gate). Phương pháp này giúp mô hình đạt hiệu suất cao hơn trên tất cả 6 tác vụ out-of-distribution và tiết kiệm 14–29% thời gian tạo mỗi token ở batch size 1 so với việc tăng thêm một vòng lặp độ sâu.

Trong bài báo số 7, phương pháp Hybrid-Recast chuyển đổi mô hình Transformer thuần túy Qwen3-8B thành mô hình lai giữa Grouped-Query Attention (GQA) và Mamba2 (thay thế 17/36 lớp bằng Mamba2). Chỉ với 15 tỷ token huấn luyện phục hồi (0,042% dữ liệu gốc), mô hình Qwen3-Hybrid-Mamba2-8B giữ được >97,5% điểm số GSM8K và MMLU-Redux, đồng thời giảm chi phí bộ nhớ cache từ 35,0% (ở 1.024 token) đến 45,7% (ở 8.192 token). 

Ở góc độ nhúng chương trình trực tiếp, kỹ thuật Dominant-Beacon Orthogonal Preemption (bài 36) tận dụng các chuyên gia không hoạt động (calibration-cold experts) trong mô hình MoE để nén các chương trình định hình và liên tục (như tính toán lượng tử, lan truyền ngược trong trọng số, engine game 3D) bằng công thức đóng không dùng gradient. Các thuật toán này kích hoạt qua tín hiệu định tuyến định hướng mà không gây ảnh hưởng đến năng lực gốc của mô hình. Cuối cùng, nghiên cứu số 48 thực hiện can thiệp kiến trúc lên chiều ẩn và các đầu chú ý (attention heads) của LLM, chứng minh rằng việc cắt giảm đầu chú ý làm giảm năng lực hiểu các câu quá tải bộ nhớ làm việc, khiến hành vi suy giảm của LLM trở nên giống với giới hạn bộ nhớ làm việc của con người.

---

## Nguồn (4)
- [[2026-12-05_radar_Loop_Deeper_or_Branch_Wider_Fi|Loop Deeper or Branch Wider? Final-Loop Mixtures for Looped Language Models]] · [link](https://arxiv.org/abs/2612.04683) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-05_radar_Hybrid-Recast_Converting_Qwen3|Hybrid-Recast: Converting Qwen3 to a GQA-Mamba2 Hybrid]] · [link](https://arxiv.org/abs/2612.04818) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-05_radar_Compiling_Deterministic_and_Co|Compiling Deterministic and Continuous Programs into Pretrained Transformer Weights]] · [link](https://arxiv.org/abs/2612.04520) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-05_radar_Architectural_Limits_on_Workin|Architectural Limits on Working Memory Make LLMs More Human-Like]] · [link](https://arxiv.org/abs/2612.04579) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
