---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
updated: '2026-12-27'
status: draft
source_count: 4
---

# Phát hiện gian lận và xác thực thông tin sai lệch đa phương thức — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Phát hiện gian lận và xác thực thông tin sai lệch đa phương thức]] · 4 nguồn · 🗓 2026-12-20

## Tổng hợp đầy đủ

Nhóm các bài báo tập trung vào việc đánh giá tính chân thực, phát hiện gian lận và bản quyền trong truyền thông đa phương thức:

- **Tin giả dạng tái định kiến (IMDisBench):** IMDisBench đánh giá 9 mô hình MLLM nguồn mở trước 10,000 cặp ảnh-văn bản tin tức bị chỉnh sửa tinh vi để lồng ghép 4 ý đồ độc hại. Kết quả cho thấy các mô hình có xu hướng mặc định tin rằng thông tin không bị thao túng; việc nhập cả hình ảnh lẫn văn bản thậm chí khiến 6 mô hình hoạt động kém hơn so với chỉ nhập văn bản, do tính mạch lạc giữa 2 phương thức bị kẻ xấu dùng làm "lớp ngụy trang".
- **Phát hiện đạo nhái chuyển động máy ảnh (CineGuard / CineFlow++):** Chuyển động máy ảnh trong video AI sinh ra từ prompt hiện có thể bị sao chép dễ dàng. CineGuard nâng cấp định nghĩa đạo nhái nghiêm ngặt hơn (tính đến hướng, tốc độ và quỹ đạo), kết hợp độ xoáy (vorticity) và độ phân kỳ (divergence) trên tập dữ liệu CineFlow++, cho phép định vị chính xác khoảng thời gian video tái sử dụng chuyển động trái phép.
- **Phát hiện văn bản giả mạo trong tài liệu quan trọng (HiTRI):** Tập dữ liệu HiTRI cung cấp 388,000+ hình ảnh (280,000+ ảnh sinh từ 14 mô hình AI và 108,000 ảnh thực) thuộc các lĩnh vực hợp đồng, chứng từ, giao dịch. Các công cụ phát hiện ảnh AI hiện tại chỉ đạt 62.9% độ chính xác trên HiTRI, nhưng khi được huấn luyện trực tiếp trên HiTRI, độ chính xác tăng vọt lên 94.4%.
- **Đánh giá nén mô hình kiểm duyệt gian lận (Queue Fidelity):** Khi nén các mô hình boosted tree để giảm chi phí dự đoán tài chính, dù chỉ số AUC hoặc label agreement vẫn giữ ở mức 98.7%, chỉ số QF chỉ ra có tới 52% (lần chia 1) và 68% (lần chia 2) các giao dịch gian lận thực tế trong hàng đợi kiểm duyệt bị thay đổi. Việc bổ sung QF vào quy trình chọn mô hình giúp giữ lại nhiều hơn các ca gian lận cần xem xét.

---

## Nguồn (4)
- [[2026-12-19_radar_Coherent_but_Misleading_Benchm|Coherent but Misleading: Benchmarking Harmful Intent Reasoning in Reframed Multimodal News]] · [link](https://arxiv.org/abs/2612.28186) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_Beyond_Motion_Style_Similarity|Beyond Motion Style Similarity: Camera Motion Plagiarism Detection and Localization in Generative Videos]] · [link](https://arxiv.org/abs/2612.27918) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_A_Benchmark_for_Detecting_AI-G|A Benchmark for Detecting AI-Generated Text-Rich Images in High-Stakes Applications]] · [link](https://arxiv.org/abs/2612.28031) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_Global_Fidelity_Hides_Queue_Ch|Global Fidelity Hides Queue Churn: Evaluating Compressed Tree Ensembles for Retrospective Fraud Review]] · [link](https://arxiv.org/abs/2612.23208) · 📅 Wed, 16 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Bộ dữ liệu MGFake phục vụ phát hiện tin giả do LLM tạo]]