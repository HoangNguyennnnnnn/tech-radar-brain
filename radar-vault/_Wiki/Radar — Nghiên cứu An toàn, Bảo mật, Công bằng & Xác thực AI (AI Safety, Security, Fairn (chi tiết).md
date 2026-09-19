---
source_count: 6
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: '2026-07-10'
---

# Nghiên cứu An toàn, Bảo mật, Công bằng & Xác thực AI (AI Safety, Security, Fairn — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Nghiên cứu An toàn, Bảo mật, Công bằng & Xác thực AI (AI Safety, Security, Fairn]] · 6 nguồn · 🗓 2026-06-30

## Tổng hợp đầy đủ

- **USAD (Bài 39)**: Đề xuất phương pháp phát hiện tấn công đối nghịch thống kê nhận biết độ bất định (USAD). Phương pháp này sử dụng hai thống kê mới là Sai lệch Phương sai (VD) để đo lường sự khác biệt về độ lan tỏa đặc trưng toàn cục, và Sai lệch Hiệp phương sai dựa trên Nhiễu (PCD) để nắm bắt độ bất định cục bộ dưới các tác động nhiễu Gaussian, mang lại hiệu suất phát hiện vượt trội trước nhiều loại tấn công đối nghịch.
- **A3 (Bài 41)**: Giới thiệu Activation Amplification and Attenuation (A3), một mô-đun plug-in siêu nhẹ giúp tăng cường độ bền bỉ đối nghịch của mạng thần kinh bằng cách đồng thời khuếch đại và làm suy giảm các tín hiệu kích hoạt thông qua một mặt nạ có thể học và hệ số tỷ lệ động, không làm tăng đáng kể chi phí tính toán.
- **TruEye (Bài 50)**: Giới thiệu TruEye, mô hình phát hiện và định vị chi tiết các đối tượng người hoặc cảnh quan do AI tạo ra hoặc chỉnh sửa. TruEye là mô hình đầu tiên phân biệt được 5 danh mục nội dung tổng hợp khác nhau (bao gồm cả trường hợp ghép người thật vào cảnh thật mà họ chưa từng xuất hiện). Nhờ [[Kiến trúc Transformer]] hai luồng điều kiện mặt nạ, TruEye chạy nhanh hơn 100 lần so với các đối thủ cạnh tranh dựa trên LLM mà không cần gọi mô hình ngôn ngữ lớn để giải thích kết quả.
- **NormAct (Bài 53)**: Công bố [[Radar — Đánh giá hiệu năng và Bảo mật cho AI Agent doanh nghiệp|benchmark]] NormAct đánh giá khả năng tuân thủ các chuẩn mực xã hội ẩn của các mô hình [[Radar — Đánh giá, Benchmark và Đo lường Năng lực LLM-MLLM|MLLM]] khi [[Radar — Nghiên cứu AI- Hệ thống Agent, lập kế hoạch và chất lượng mã nguồn|lập kế hoạch]] hành động trong môi trường góc nhìn thứ nhất (egocentric). Thử nghiệm với các mô hình hàng đầu (GPT-5.4, Claude Opus 4.7, Gemini 3 Pro) cho thấy một khoảng cách lớn: các mô hình đạt mục tiêu rõ ràng trong 67.3% trường hợp nhưng chỉ tuân thủ chuẩn mực ẩn trong 26.4% trường hợp. Nhóm tác giả đề xuất giải pháp NormPerceptor giúp tăng tỷ lệ thành công chung từ 24.2% lên 46.7%.
- **Đo lường sự công bằng bảo mật quyền riêng tư tại LinkedIn (Bài 56)**: Nghiên cứu trình bày phương pháp Ước lượng Chủng tộc/Sắc tộc Xác suất Bảo toàn Quyền riêng tư (PPRE) áp dụng trên nền tảng LinkedIn tại Mỹ. PPRE kết hợp các công nghệ mã hóa bảo mật (tính toán hai bên an toàn, bảo mật vi sai và mã hóa đồng cấu cộng) trên hai nguồn tín hiệu nhân khẩu học để đo lường sự [[Radar — Nghiên cứu An toàn, Bảo mật, Công bằng & Xác thực AI (AI Safety, Security, Fairn|công bằng]] đối với ứng viên và người xem mà không vi phạm các ràng buộc pháp lý và quyền riêng tư nhạy cảm.
- **Tree of Evidence (Bài 58)**: Đề xuất Tree of Evidence (ToE), khung lập luận chứng cứ phân cấp cho tác vụ xác thực tin tức giả mạo tự động. ToE mô hình hóa mỗi tuyên bố dưới dạng một cây lập luận mở rộng động, kết hợp đại lý truy xuất đa nguồn dựa trên [[Học tăng cường]] để chống lại các nội dung độc hại được tối ưu hóa công cụ tìm kiếm tạo sinh (GEO poisoning).

---

## Nguồn (6)
- [[2026-06-30_radar_USAD_Uncertainty-aware_Statist|USAD: Uncertainty-aware Statistical Adversarial Detection]] · [link](https://arxiv.org/abs/2606.27832) · 📅 Mon, 29 Jun 2026 00:00:00 -0400
- [[2026-06-30_radar_Improving_Adversarial_Robustne|Improving Adversarial Robustness via Activation Amplification and Attenuation]] · [link](https://arxiv.org/abs/2606.27784) · 📅 Mon, 29 Jun 2026 00:00:00 -0400
- [[2026-06-30_radar_TruEye_Fine-Grained_Detection_|TruEye: Fine-Grained Detection of AI-Generated Human Subjects in Images]] · [link](https://arxiv.org/abs/2606.27505) · 📅 Mon, 29 Jun 2026 00:00:00 -0400
- [[2026-06-30_radar_NormAct_A_Benchmark_for_Hidden|NormAct: A Benchmark for Hidden Social Norm Compliance in Embodied Planning]] · [link](https://arxiv.org/abs/2606.27826) · 📅 Mon, 29 Jun 2026 00:00:00 -0400
- [[2026-06-30_radar_Productionized_Fairness_Measur|Productionized Fairness Measurement Under Privacy Constraints]] · [link](https://arxiv.org/abs/2606.27558) · 📅 Mon, 29 Jun 2026 00:00:00 -0400
- [[2026-06-30_radar_ToE_A_Hierarchical_and_Explain|ToE: A Hierarchical and Explainable Claim Verification Framework with Dynamic Multi-source Evidence Retrieval and Aggregation]] · [link](https://arxiv.org/abs/2606.27736) · 📅 Mon, 29 Jun 2026 00:00:00 -0400

## Liên quan
- [[Radar — Nghiên cứu và Ứng dụng AI]]
- [[Radar — Hạ tầng đám mây, Trung tâm dữ liệu và Thách thức về năng lượng, bảo mật]]
- [[Radar — Công nghệ Lái xe Tự động và Hệ thống VLA]]
- [[Radar — Nghiên cứu Thuật toán, Biểu diễn Tri thức & Ứng dụng Kỹ thuật (Algorithms, Knowl]]