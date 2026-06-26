---
source_count: 8
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: '2026-06-26'
---

# Mô hình Đa phương tiện và Thị giác Máy tính — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Mô hình Đa phương tiện và Thị giác Máy tính]] · 8 nguồn · 🗓 2026-06-25

## Tổng hợp đầy đủ

Các nghiên cứu mới trong lĩnh vực thị giác máy tính và xử lý đa phương thức tập trung vào việc tối ưu hóa hiệu suất, độ chính xác và tính đa dạng dữ liệu:

- **Mô hình đếm đối tượng ABACUS (arXiv:2606.23835v1):** ABACUS xử lý đồng thời các tác vụ đếm đối tượng, đếm đám đông, đếm theo biểu thức tham chiếu và tạo ảnh tuân thủ số lượng. Mô hình tích hợp ba cải tiến: thu phóng thích ứng theo mật độ bằng bản đồ đối tượng; chính sách đếm ranh giới thông qua GRPO để loại bỏ lỗi cắt biên; và chiến lược GRPO nhất quán chu kỳ (cycle-consistent) giúp nhánh hiểu tự phê bình kết quả nhánh tạo. ABACUS đạt kết quả vượt trội trên 7 bộ dữ liệu chuẩn.

- **Tăng tốc MLLM với PriorTR (arXiv:2606.24156v1):** Các phương pháp cắt giảm token thị giác trước đây thường dựa trên điểm chú ý (attention scores), nhưng điểm này dễ bị chi phối bởi định kiến vùng chú ý không liên quan đến hướng dẫn của mô hình. PriorTR tách biệt sự chú ý có điều kiện tác vụ khỏi định kiến này bằng cách đưa vào một "token rỗng" (null token) đóng vai trò như một đầu dò không phụ thuộc vào hướng dẫn trong khối chú ý, giúp tính toán cả hai thành phần trong một lượt truyền xuôi duy nhất mà không cần huấn luyện lại.

- **Định vị tài liệu chính xác với PreciseDoc (arXiv:2606.24118v1):** Nhằm giải quyết việc định vị kém trong các tài liệu giàu văn bản, PreciseDoc được huấn luyện trên dữ liệu chất lượng cao chứa tọa độ chi tiết (bao gồm cả tài liệu viết tay giả lập có hiệu ứng camera). Mô hình áp dụng cơ chế học tăng cường giám sát chung cả tác vụ định vị và lập luận để nâng cao chất lượng minh chứng.

- **Phát hiện xe vượt từ xe đạp (arXiv:2606.23699v1):** Hệ thống sử dụng một camera duy nhất gắn phía sau xe đạp, kết hợp mô hình phát hiện đối tượng RT-DETR và thuật toán theo dõi ByteTrack cùng mô-đun xác thực hình học ba giai đoạn. Thử nghiệm trên 315 sự kiện thực tế tại Ann Arbor, Michigan đạt tỷ lệ thu hồi 97,8% và không có báo động giả, nhận diện ý định vượt trước trung bình 2,44 giây.

- **Bộ dữ liệu Bengal-HP_RU (arXiv:2606.24122v1):** Khắc phục sự thiếu hụt dữ liệu của người Nam Á trong các bộ dữ liệu tư thế đầu (vốn chủ yếu là người phương Tây hoặc Đông Á), bộ dữ liệu này cung cấp 12.894 ảnh chân dung người Bengal được gán nhãn liên tục các góc yaw, pitch, roll, thu thập từ Wikimedia Commons và được hiệu chỉnh thủ công.

- **Đồng thiết kế cảm biến lái xe tự động (arXiv:2606.24096v1):** Sử dụng một đường ống RAW-to-task khả vi, nghiên cứu chỉ ra rằng việc học trọng số mảng lọc màu (CFA) 2x2 là đòn bẩy thống trị giúp cải thiện mIoU thêm +0.017 (trên KITTI-360) và +0.023 (trên ACDC). Ngược lại, việc đồng thiết kế hàm truyền điểm sáng (optics PSF) lại mang lại kết quả tiêu cực do định luật bất đẳng thức xử lý dữ liệu.

- **Chuyển giao bộ mã hóa trong ASR luồng (arXiv:2606.24169v1):** Thử nghiệm quét trên mô hình FastConformer 0,6 tỷ tham số ở 8 ngôn ngữ châu Âu cho thấy: lợi thế của việc khởi tạo bộ mã hóa đa ngôn ngữ (ML) so với bộ mã hóa chỉ tiếng Anh (EN) sẽ giảm dần khi quy mô dữ liệu ngôn ngữ đích tăng lên (khoảng cách WER trung bình giảm từ +4,21% ở quy mô 100 giờ xuống còn +0.20% ở quy mô 2500 giờ), bất kể mức độ trễ của luồng truyền dữ liệu hay việc lượng hóa mô hình 4-bit.

- **Khử nhiễu moiré trên vải (arXiv:2606.24072v1):** Nhiễu moiré trên vải phức tạp hơn nhiễu trên màn hình do cấu trúc dệt bán tuần hoàn và dải tần rộng. Nghiên cứu giới thiệu khung tổng hợp vật lý và bộ dữ liệu chuẩn đầu tiên gồm 16.050 cặp ảnh vải đa độ phân giải có mức độ nhiễu kiểm soát được, đi kèm một mô hình cơ sở được tùy chỉnh cho tác vụ này.

---

## Nguồn (8)
- [[2026-06-24_radar_ABACUS_Adapting_Unified_Founda|ABACUS: Adapting Unified Foundation Model for Bridging Image Count Understanding and Generation]] · [link](https://arxiv.org/abs/2606.23835) · 📅 Wed, 24 Jun 2026 00:00:00 -0400
- [[2026-06-24_radar_Accelerating_Multimodal_Large_|Accelerating Multimodal Large Language Models with Prior-Corrected Token Reduction]] · [link](https://arxiv.org/abs/2606.24156) · 📅 Wed, 24 Jun 2026 00:00:00 -0400
- [[2026-06-24_radar_An_LMM_for_Precisely_Grounding|An LMM for Precisely Grounding Elements in Documents]] · [link](https://arxiv.org/abs/2606.24118) · 📅 Wed, 24 Jun 2026 00:00:00 -0400
- [[2026-06-24_radar_A_Geometry-Informed_Computer_V|A Geometry-Informed Computer Vision Method for Detecting and Examining Overtaking Vehicles From A Bicycle]] · [link](https://arxiv.org/abs/2606.23699) · 📅 Wed, 24 Jun 2026 00:00:00 -0400
- [[2026-06-24_radar_Bengal-HP_RU_A_Dataset_of_Beng|Bengal-HP_RU: A Dataset of Bengal People For Head Pose Estimation]] · [link](https://arxiv.org/abs/2606.24122) · 📅 Wed, 24 Jun 2026 00:00:00 -0400
- [[2026-06-24_radar_Beyond_Bayer_Task-Optimal_Sens|Beyond Bayer: Task-Optimal Sensor Co-Design for Robust Autonomous-Driving Segmentation]] · [link](https://arxiv.org/abs/2606.24096) · 📅 Wed, 24 Jun 2026 00:00:00 -0400
- [[2026-06-24_radar_Data_Scale_Not_Latency_Shapes_|Data Scale, Not Latency, Shapes Cross-Lingual Encoder Transfer in Streaming ASR]] · [link](https://arxiv.org/abs/2606.24169) · 📅 Wed, 24 Jun 2026 00:00:00 -0400
- [[2026-06-24_radar_Fabric_Image_Demoireing_Benchm|Fabric Image Demoir\'eing Benchmark from Synthesis to Restoration]] · [link](https://arxiv.org/abs/2606.24072) · 📅 Wed, 24 Jun 2026 00:00:00 -0400

## Liên quan
- [[Radar — Cạnh tranh thị trường LLM, Tác động lao động và Giám sát từ Chính phủ]]
- [[Radar — Công nghệ Lái xe Tự động và Hệ thống VLA]]
- [[Radar — Công nghệ Tạo sinh và Chỉnh sửa Hình ảnh-Video]]