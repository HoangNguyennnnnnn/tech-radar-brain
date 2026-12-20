---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-12-20
status: draft
source_count: 10
---

# Nâng cấp Kiến trúc Mô hình và Nhúng Thuật toán vào Trọng số Mô hình Ngôn ngữ — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Nâng cấp Kiến trúc Mô hình và Nhúng Thuật toán vào Trọng số Mô hình Ngôn ngữ]] · 10 nguồn · 🗓 2026-12-20

## Tổng hợp đầy đủ

Dưới đây là bản ghi chú tổng hợp đã được cập nhật, tích hợp đầy đủ thông tin cũ và mới theo các yêu cầu của bạn:

* **Mô hình ngôn ngữ lặp (Looped LLMs - Bài báo số 2):** Việc tăng số vòng lặp mang lại hiệu quả giảm dần khi mô hình lớn hơn. Giải pháp *Final-Loop Mixture* chạy hai nhánh song song ở vòng lặp cuối cùng cùng với một cổng học (learned gate), giúp mô hình đạt hiệu suất cao hơn trên tất cả 6 tác vụ out-of-distribution và tiết kiệm 14–29% thời gian tạo mỗi token ở batch size 1 so với việc tăng thêm một vòng lặp độ sâu.
* **Phương pháp Hybrid-Recast (Bài báo số 7):** Chuyển đổi mô hình Transformer thuần túy Qwen3-8B thành mô hình lai giữa Grouped-Query Attention (GQA) và Mamba2 (thay thế 17/36 lớp bằng Mamba2). Chỉ với 15 tỷ token huấn luyện phục hồi (0,042% dữ liệu gốc), mô hình Qwen3-Hybrid-Mamba2-8B giữ được >97,5% điểm số GSM8K và MMLU-Redux, đồng thời giảm chi phí bộ nhớ cache từ 35,0% (ở 1.024 token) đến 45,7% (ở 8.192 token).
* **Kỹ thuật Dominant-Beacon Orthogonal Preemption (Bài báo số 36):** Tận dụng các chuyên gia không hoạt động (calibration-cold experts) trong mô hình MoE để nén các chương trình định hình và liên tục (tính toán lượng tử, lan truyền ngược trong trọng số, engine game 3D) bằng công thức đóng không dùng gradient. Thuật toán kích hoạt qua tín hiệu định tuyến định hướng mà không ảnh hưởng đến năng lực gốc của mô hình.
* **Can thiệp kiến trúc lên chiều ẩn và các đầu chú ý (Bài báo số 48):** Việc cắt giảm các đầu chú ý (attention heads) làm giảm năng lực hiểu các câu quá tải bộ nhớ làm việc, khiến hành vi suy giảm của LLM trở nên tương đồng với giới hạn bộ nhớ làm việc của con người.
* **Nén thưa FlexNM:** Giải quyết hạn chế của độ thưa N:M truyền thống bằng cách phân tách đơn vị chức năng thành 2 mặt phẳng thưa N:M bổ sung và phân bổ dung lượng N:M trên toàn mô hình dựa trên gradient tích lũy, giúp tối ưu hiệu năng các bộ nén pruner hiện có trên LLaMA và Qwen.
* **Song song ngữ cảnh (Context Parallelism - CP):** Giải pháp huấn luyện LLM với ngữ cảnh hàng triệu token khi các module (softmax attention, linear attention, vision tower, lookup table) đòi hỏi các cách phân chia dữ liệu khác nhau. Phương pháp hình thành hợp đồng per-module và xây dựng 5 sơ đồ CP chính xác về mặt số học, cho phép kết hợp linh hoạt trong một bước huấn luyện.
* **Giảm Shortcut Learning (LLaDA vs GPT):** Thử nghiệm trên bài toán bAbI cho thấy mô hình khuếch tán ngụy trang (Masked Diffusion - LLaDA) dung lượng 0.66M tham số đạt 99.7% độ chính xác mà không rơi vào bẫy học đường tắt (chép lại vị trí cuối cùng), trong khi các mô hình GPT từ 0.36M–2.14M tham số bị tắc ở mức 45–49%.
* **Học liên tưởng Hebbian lúc suy luận:** Cập nhật trọng số MLP ngay khi có kích hoạt mà không cần tính toán lỗi dự báo, giúp mô hình Qwen2.5-1.5B ghi nhớ 504/512 thực thể mới và nâng độ chính xác thực thi toán tử mới từ 3.0% lên 81.0%.
* **Kiến trúc Graph-Looped Transformer (GLT):** Loại bỏ việc xếp chồng tuyến tính các block decoder truyền thống, thay bằng cấu trúc đồ thị hoàn chỉnh cho phép các block kết nối lẫn nhau và tái sử dụng qua nhiều chu kỳ. Trong môi trường hạn chế dữ liệu (data-constrained), mô hình GLT 180M vượt qua cả baseline tuần tự 1.11B.
* **Phương pháp Coordinate Mortality:** Giải quyết tình trạng các cập nhật trọng số thô làm hỏng ưu tiên đã học khi tiếp tục tinh chỉnh LLM. Kỹ thuật này chiếu gradient cập nhật để loại bỏ các tọa độ có đóng góp xung đột, giúp giữ vững độ chính xác ưu tiên tốt hơn so với các phương pháp chiếu toàn cục (Global Projection).

## Nguồn (10)
- [[2026-12-19_radar_FlexNM_Adaptive_Sparse_Planes_|FlexNM: Adaptive Sparse Planes for Semi-structured LLM Compression]] · [link](https://arxiv.org/abs/2612.28182) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_Composable_and_Exact_Context_P|Composable and Exact Context Parallelism for Million-Token LLM Training]] · [link](https://arxiv.org/abs/2612.28227) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-18_radar_Auxiliary_Tasks_for_Mitigating|Auxiliary Tasks for Mitigating Shortcut Learning in Autoregressive and Diffusion Language Models]] · [link](https://arxiv.org/abs/2612.26432) · 📅 Thu, 17 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_How_Far_Can_Associative_Learni|How Far Can Associative Learning Take a Pretrained Language Model?]] · [link](https://arxiv.org/abs/2612.23547) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_Graph-Looped_Transformer|Graph-Looped Transformer]] · [link](https://arxiv.org/abs/2612.23876) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_Global_Geometry_Hides_Local_Co|Global Geometry Hides Local Conflict: Coordinate-Level Control of Preference Drift Under Continual Learning]] · [link](https://arxiv.org/abs/2612.23314) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-05_radar_Loop_Deeper_or_Branch_Wider_Fi|Loop Deeper or Branch Wider? Final-Loop Mixtures for Looped Language Models]] · [link](https://arxiv.org/abs/2612.04683) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-05_radar_Hybrid-Recast_Converting_Qwen3|Hybrid-Recast: Converting Qwen3 to a GQA-Mamba2 Hybrid]] · [link](https://arxiv.org/abs/2612.04818) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-05_radar_Compiling_Deterministic_and_Co|Compiling Deterministic and Continuous Programs into Pretrained Transformer Weights]] · [link](https://arxiv.org/abs/2612.04520) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-05_radar_Architectural_Limits_on_Workin|Architectural Limits on Working Memory Make LLMs More Human-Like]] · [link](https://arxiv.org/abs/2612.04579) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
