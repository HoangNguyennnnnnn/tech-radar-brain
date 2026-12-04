---
source_count: 6
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: '2026-07-20'
---

# Ứng dụng AI trong Y tế, Sinh học và Sức khỏe Tâm thần — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Ứng dụng AI trong Y tế, Sinh học và Sức khỏe Tâm thần]] · 6 nguồn · 🗓 2026-06-25

## Tổng hợp đầy đủ

AI đang thâm nhập sâu vào các nghiên cứu y sinh và hỗ trợ lâm sàng với độ chính xác ngày càng cao:

- **Học biểu diễn tế bào 3D (arXiv:2606.23964v1):** Nghiên cứu so sánh các bộ tự mã hóa che khuất 2D và 3D (MAE-2D và MAE-3D) trên dữ liệu kính hiển vi huỳnh quang thể tích. Kết quả cho thấy MAE-3D vượt trội hơn hẳn các biến thể 2D trong các tác vụ tế bào đơn lẻ hạ nguồn. Khi liên kết biểu diễn hình ảnh với mô hình ngôn ngữ protein tiền huấn luyện (ESM2), mô hình 3D đạt ROC-AUC 0.865 trong tác vụ tương tác protein-protein và đạt trạng thái tốt nhất (state-of-the-art) về định vị protein với AUC_micro là 0.952.

- **Tự động lập báo cáo ECG với ATRIA (arXiv:2606.24392v1):** Khác với các hệ thống tạo báo cáo ECG truyền thống vốn dễ bị lan truyền lỗi do thiết kế tích hợp đầu-cuối một lần, ATRIA là hệ thống đa tác nhân hoạt động theo quy trình lặp của bác sĩ lâm sàng. Hệ thống liên kết mọi tuyên bố trong báo cáo với bằng chứng hỗ trợ, gắn cờ các tuyên bố thiếu căn cứ, tích hợp ngữ cảnh bổ sung giữa phiên làm việc và cho phép bác sĩ xác minh, sửa đổi từng phát hiện riêng lẻ.

- **Phát hiện ảo giác y tế (arXiv:2606.24115v1):** Nghiên cứu đánh giá 9 phương pháp phát hiện ảo giác trên bộ dữ liệu nội soi tiêu hóa Gut-VLM (4.392 cặp câu hỏi-đáp) qua 5 mô hình VLM. Phương pháp hộp trắng ReXTrust đạt hiệu suất vượt trội với AUC đạt đỉnh 93,0 trên MedGemma-4B, chứng minh việc truy cập trạng thái ẩn (hidden-state) của mô hình mang lại lợi thế trung bình 19,5 điểm AUC so với các phương pháp hộp đen hoặc hộp xám.

- **Chẩn đoán bệnh hiếm với RaDaR (arXiv:2606.24510v1):** RaDaR là mô hình ngôn ngữ lập luận mã nguồn mở (32 tỷ tham số) được huấn luyện trên hơn 49.000 ca bệnh thực tế và hơn 104.000 ca bệnh tổng hợp. RaDaR vượt qua cả DeepSeek-R1 (671B) trên các bài kiểm tra chẩn đoán bệnh hiếm. Trong thử nghiệm lâm sàng ngẫu nhiên, sự hỗ trợ của RaDaR giúp bác sĩ tăng độ chính xác chẩn đoán thêm 21,44% so với việc chỉ tìm kiếm trên Internet.

- **Dự đoán Epitope với SurfBind (arXiv:2606.23830v1):** SurfBind là khung học máy tập trung vào bề mặt phân tử 3D để dự đoán epitope (quyết định kháng nguyên). Bằng cách tích hợp các tín hiệu hình học và hóa lý thông qua [[Kiến trúc Transformer]] và cơ chế chú ý chéo (cross-attention), SurfBind đạt hiệu suất vượt trội trên các bộ dữ liệu SAbDab và DB5.5, giúp hiểu rõ hơn cơ chế tương tác protein-protein.

- **Dự đoán [[Radar — Ứng dụng AI trong Y tế, Sinh học và Sức khỏe Tâm thần|sức khỏe tâm thần]] (arXiv:2606.24047v1):** Nghiên cứu đề xuất mô hình dự đoán lai kết hợp chiến lược lựa chọn [[Radar — Sparse autoencoder và điều khiển mô hình qua đặc trưng nội bộ|đặc trưng]] ensemble (ANOVA và thông tin tương hỗ) cùng hồi quy logistic được tối ưu hóa bằng thuật toán bầy đàn Harris Hawks (HHO). Áp dụng trên dữ liệu của 3.005 nữ lao động tình dục, mô hình đạt độ chính xác 95,78%, xác định chấn thương tâm lý, bạo lực từ khách hàng và các yếu tố nghề nghiệp là những nguyên nhân chính gây trầm cảm.

---

## Nguồn (6)
- [[2026-06-24_radar_3D_Masked_Autoencoders_are_Rob|3D Masked Autoencoders are Robust Learners of Volumetric and Multimodal Cellular Representations for Microscopy]] · [link](https://arxiv.org/abs/2606.23964) · 📅 Wed, 24 Jun 2026 00:00:00 -0400
- [[2026-06-24_radar_ATRIA_Adaptive_Traceable_ECG_R|ATRIA: Adaptive Traceable ECG Reporting with Iterative Agents]] · [link](https://arxiv.org/abs/2606.24392) · 📅 Wed, 24 Jun 2026 00:00:00 -0400
- [[2026-06-24_radar_A_Benchmark_for_Hallucination_|A Benchmark for Hallucination Detection in VLMs for Gastrointestinal Endoscopy]] · [link](https://arxiv.org/abs/2606.24115) · 📅 Wed, 24 Jun 2026 00:00:00 -0400
- [[2026-06-24_radar_A_specialized_reasoning_large_|A specialized reasoning large language model for accelerating rare disease diagnosis: a randomized AI physician assistance trial]] · [link](https://arxiv.org/abs/2606.24510) · 📅 Wed, 24 Jun 2026 00:00:00 -0400
- [[2026-06-24_radar_Deciphering_Fingerprints_of_3D|Deciphering Fingerprints of 3D Molecular Surfaces for Accurate Epitope Prediction]] · [link](https://arxiv.org/abs/2606.23830) · 📅 Wed, 24 Jun 2026 00:00:00 -0400
- [[2026-06-24_radar_Ensemble_Feature_Selection_and|Ensemble Feature Selection and Harris Hawks Optimization for Explainable Mental Health Risk Prediction in Female Sex Workers]] · [link](https://arxiv.org/abs/2606.24047) · 📅 Wed, 24 Jun 2026 00:00:00 -0400

## Liên quan
- [[Radar — AI trong Khoa học, Y tế và Đời sống]]
- [[Radar — AI trong Khoa học, Y tế và Đời sống]]
- [[Radar — Ứng dụng AI và Khoa học- Y tế, Vật lý, Thiên văn, Game và IoT]]
- [[Radar — Công nghệ Tái tạo 3D-4D, Đồ họa Máy tính và Thị giác Máy tính]]
- [[Radar — Ứng dụng AI trong Y tế, Dự báo và Phân tích An toàn]]
- [[Radar — Ứng dụng AI trong Y tế và Chăm sóc Sức khỏe]]
- [[Radar — AI trong Khảo cổ học và Khám phá Khoa học]]
- [[Radar — Ứng dụng AI trong Y tế, Khoa học & Đời sống]]
- [[Radar — Chi phí vận hành AI & Xu hướng Quản lý Ngân sách Token]]
- [[Radar — Công nghệ Tạo và Tái dựng Hình ảnh 3D]]