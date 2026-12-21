---
source_count: 12
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: '2026-07-19'
---

# Ứng dụng AI trong Y tế, Dự báo và Phân tích An toàn — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Ứng dụng AI trong Y tế, Dự báo và Phân tích An toàn]] · 12 nguồn · 🗓 2026-07-06

## Tổng hợp đầy đủ

Dưới đây là bản cập nhật tích hợp toàn bộ thông tin cũ và mới theo đúng các yêu cầu của bạn:

# BẢN CẬP NHẬT TIN CÔNG NGHỆ

- **Y tế, Sinh học và Chẩn đoán hình ảnh**:
  - **NeuroBridge** giải quyết sự tinh vi và không đồng nhất của các thay đổi cấu trúc não do bệnh thoái hóa thần kinh và sa sút trí tuệ gây ra (như Alzheimer, suy giảm nhận thức nhẹ - MCI). Đây là một khung MRI đa tác vụ được hướng dẫn lâm sàng, kết hợp tiền huấn luyện tự giám sát quy mô lớn với các mục tiêu phân đoạn hồi hải mã, phân loại teo hồi hải mã và tái cấu trúc, sau đó tinh chỉnh bằng cơ chế fusion có cổng. Thử nghiệm trên các tập dữ liệu ADNI và OASIS đạt độ chính xác chẩn đoán Alzheimer lần lượt là 88.17% (cho AD vs bình thường trong ADNI) và 82.78% (trong OASIS), đặc biệt hiệu quả trong các thiết lập chẩn đoán hỗn hợp và mở ra khả năng sàng lọc cơ hội dựa trên xác suất thực tế.
  - Trong phân loại ảnh [[Radar — AI đọc ảnh CT, MRI, siêu âm — tổn thương nhỏ, ca cấp cứu, tái tạo ảnh|siêu âm]], việc thiếu tri thức lâm sàng thường làm giảm khả năng ứng dụng thực tế của AI. **Khung hai nhánh hướng dẫn bởi thuộc tính (attribute-guided dual-branch framework)** mới đề xuất tích hợp các thuộc tính y khoa không phụ thuộc vào miền (domain-agnostic) làm tiền đề (thông qua nhánh hướng dẫn thuộc tính), kết hợp với nhánh cơ sở truyền thống (dự đoán danh mục ảnh thông thường) thông qua mô-đun quyết định thích ứng để đưa ra các bằng chứng và manh mối chẩn đoán có thể giải thích được cho con người, đồng thời giúp cải thiện khả năng tổng quát hóa.
  - Đối với nhận diện [[Radar — AI chẩn đoán qua ảnh bệnh học, mắt, răng, tim và tiêu bản máu|ECG]], **mạng tích chập đồ thị (GCN) không gian-thời gian hai luồng có hướng dựa trên tri thức y khoa** tận dụng các điểm mốc PRQST quan trọng để mô phỏng cả chu kỳ nội bộ và liên chu kỳ ECG. Trong đó, đồ thị không gian ghi lại mối quan hệ vị trí giữa các điểm mốc trong một chu kỳ ECG, và đồ thị thời gian mô tả sự phụ thuộc giữa các chu kỳ liền kề. Thử nghiệm trên tập dữ liệu First Chinese ECG Intelligent Competition đạt điểm F1 trung bình là 88.1%, vượt trội so với các mô hình end-to-end truyền thống, đặc biệt giúp cải thiện đáng kể hiệu suất phát hiện các danh mục bệnh lý hiếm gặp (F1 đạt 76.3%).
  - **Mở rộng tri thức y khoa hiếm**: Đề xuất khung mô hình ngôn ngữ nhỏ ([[Radar — Phương pháp trích xuất chứng cứ và tối ưu hóa LLM trong phân tích dữ liệu y tế|SLM]]) tăng cường truy xuất sử dụng Phân tích Khái niệm Hình thức (FCA) làm vòng lặp xác minh ký hiệu để mở rộng tri thức. Trong bối cảnh nghiên cứu bệnh thất điều (ataxia) hiếm gặp sử dụng tài nguyên Orphadata, FCA đề xuất các hàm ý cấu trúc, sau đó một oracle SLM dựa trên truy xuất sẽ xác thực hoặc đưa ra phản ví dụ, giúp cải thiện điểm F1 của các quan hệ được chấp nhận.

- **Dự báo năng lượng, An toàn công cộng, Hệ thống và Điều khiển**:
  - **UniWind** giải quyết thách thức trong dự báo điện gió khi dữ liệu thực tế thường bị nhiễu bởi các trạng thái vận hành như dừng hoạt động hoặc cắt giảm công suất. Bằng cách kết hợp bộ ước lượng vật lý (đường cong công suất chia sẻ) và bộ mã hóa trạng thái ẩn, UniWind định tuyến thông tin qua một bộ hiệu chỉnh chuyên gia để đưa ra dự báo chính xác trước một ngày trên hơn 20 tập dữ liệu thực tế.
  - **Hệ thống phân tích an toàn đường sắt đa phương thức** đề xuất một quy trình/đường ống bằng chứng (proof-of-concept pipeline) sử dụng mô hình ngôn ngữ-thị giác (VLM) nhỏ gọn được tinh chỉnh để đánh giá mức độ an toàn tại các điểm giao cắt đường sắt. Hệ thống tiếp nhận dữ liệu đa phương thức gồm hình ảnh thực tế tại điểm giao cắt và dữ liệu cấu trúc (báo cáo tai nạn lịch sử của Cục Đường sắt Liên bang Mỹ - FRA) để chấm điểm rủi ro an toàn (đạt độ tương quan 0.492 với đánh giá của chuyên gia thực tế), phân loại các điểm giao cắt có nguy cơ cao/thấp (đạt điểm F1 vĩ mô 0.757) và ước lượng điểm số an toàn FRA với sai số RMSE là 0.078.
  - **Nhân quả thực tế trong cây lỗi**: Nghiên cứu phân tích cây lỗi (fault trees) – mô hình rủi ro phổ biến trong các hệ thống phức tạp – dưới góc độ lý thuyết nhân quả thực tế (actual causality) của Halpern & Pearl. Nghiên cứu đưa ra phân loại hoàn chỉnh cho các khái niệm nhân quả thực tế dựa trên cấu trúc đồ thị và cấu trúc logic của cây lỗi, đồng thời chỉ ra cách các tập cắt tối thiểu (minimal cut sets) tạo ra các nguyên nhân thực tế phục vụ cho chẩn đoán hỏng hóc.
  - **Điều khiển máy bay không người lái thích ứng gió**: Nghiên cứu giới thiệu quy trình học máy hai giai đoạn cho máy bay [[Radar — Robot điều khiển và Điều hướng tự hành|quadrotor]] nhỏ hoạt động trong tầng biên khí quyển. Giai đoạn đầu sử dụng mạng hồi quy cổng tích hợp cơ chế chú ý (attention-augmented GRN) để ước lượng vectơ gió ngang từ động học và động lực học trên bo mạch. Giai đoạn hai sử dụng bộ điều khiển [[Học tăng cường]] (PPO) nhận thông tin từ bộ ước lượng gió để giảm 48% sai số bám quỹ đạo ngang so với bộ điều khiển PD thông thường trong điều kiện gió từ 4 m/s đến 12 m/s.

- **[[Thị giác Máy tính]] và Mô hình tạo sinh**:
  - **Phát hiện vật thể ngụy trang với CamoNAS**: Đề xuất CamoNAS, một khung tìm kiếm kiến trúc thần kinh (NAS) đa độ phân giải nhận biết tần số dành cho bài toán phát hiện vật thể ngụy trang (COD). CamoNAS tự động tìm kiếm cả các hoạt động ở cấp độ tế bào và các đường dẫn giảm mẫu ở cấp độ mạng, kết hợp kiến trúc hai luồng RGB và luồng tần số sử dụng phép biến đổi wavelet có thể học được, đạt hiệu năng vượt trội trên 4 bộ chuẩn COD (CAMO, COD10K, NC4K, CHAMELEON).
  - **Kiểu hình thực vật 3D siêu tốc**: Nghiên cứu ứng dụng Mô hình nền tảng 3D (3DFMs) để tối ưu hóa và đẩy nhanh quy trình kiểu hình thực vật 3D (3D plant phenotyping). Khung đề xuất thay thế bước khởi tạo thưa thớt kiểu COLMAP bằng phục hồi hình học feed-forward dựa trên 3DFM, kết hợp thuật toán [[Gaussian Splatting|3D Gaussian Splatting]] ràng buộc hình học để tái tạo dày đặc, giúp giảm thời gian tái tạo trung bình từ 6.52 phút xuống còn 1.58 giây trên 26 chuỗi thực vật.
  - **Chuẩn đánh giá tạo ảnh đa đối tượng MIBE**: Giới thiệu MIBE (Multi-subject Interaction Benchmark and Evaluator) để giải quyết các lỗi phổ biến của mô hình tạo ảnh cá nhân hóa đa đối tượng (như bỏ sót chủ thể, sai lệch ngoại hình, gán sai tương tác). MIBE gồm bộ chuẩn MIB (chứa tập dữ liệu Silver Set 60K cặp được dán nhãn bằng VLM và Gold Set 4K cặp đánh giá mù bởi con người) và bộ đánh giá MIE gọn nhẹ được huấn luyện trên Silver Set với mục tiêu xếp hạng và chẩn đoán hai đầu, đạt độ tương đồng cao với đánh giá của con người.

## Nguồn (12)
- [[2026-07-04_radar_Boosting_Ultrasound_Image_Clas|Boosting Ultrasound Image Classification via Attribute-Guided Dual-Branch Framework]] · [link](https://arxiv.org/abs/2607.01648) · 📅 Fri, 03 Jul 2026 00:00:00 -0400
- [[2026-07-04_radar_Wind-Aware_Reinforcement_Learn|Wind-Aware Reinforcement Learning Control of a Small Quadrotor Using Learned Onboard Wind Estimation in Simulated Atmospheric Turbulence]] · [link](https://arxiv.org/abs/2607.01528) · 📅 Fri, 03 Jul 2026 00:00:00 -0400
- [[2026-07-04_radar_Domain_Knowledge_Based_Tempora|Domain Knowledge Based Temporal-Spatial Graph Convolution Network for ECG Recognition]] · [link](https://arxiv.org/abs/2607.01282) · 📅 Fri, 03 Jul 2026 00:00:00 -0400
- [[2026-07-04_radar_NeuroBridge_Bridging_Multi-Tas|NeuroBridge: Bridging Multi-Task MRI Knowledge for Neurodegenerative Disease Diagnosis]] · [link](https://arxiv.org/abs/2607.01401) · 📅 Fri, 03 Jul 2026 00:00:00 -0400
- [[2026-07-04_radar_Multi-modal_Rail_Crossing_Safe|Multi-modal Rail Crossing Safety Analysis]] · [link](https://arxiv.org/abs/2607.01365) · 📅 Fri, 03 Jul 2026 00:00:00 -0400
- [[2026-07-04_radar_Verifiable_Knowledge_Expansion|Verifiable Knowledge Expansion through Retrieval-Grounded Formal Concept Analysis]] · [link](https://arxiv.org/abs/2607.01773) · 📅 Fri, 03 Jul 2026 00:00:00 -0400
- [[2026-07-04_radar_MIBE_Multi-subject_Interaction|MIBE: Multi-subject Interaction Benchmark and Evaluator for Personalized Image Generation]] · [link](https://arxiv.org/abs/2607.01383) · 📅 Fri, 03 Jul 2026 00:00:00 -0400
- [[2026-07-04_radar_CamoNAS_Neural_Architecture_Se|CamoNAS: Neural Architecture Search for Enhanced Camouflaged Object Detection]] · [link](https://arxiv.org/abs/2607.01870) · 📅 Fri, 03 Jul 2026 00:00:00 -0400
- [[2026-07-04_radar_The_Turning_Point_of_3D_Plant_|The Turning Point of 3D Plant Phenotyping: 3D Foundation Models Enable Minute-to-Second Cross-Crop Reconstruction and Beyond]] · [link](https://arxiv.org/abs/2607.01753) · 📅 Fri, 03 Jul 2026 00:00:00 -0400
- [[2026-07-04_radar_Actual_causality_in_fault_tree|Actual causality in fault trees]] · [link](https://arxiv.org/abs/2607.01840) · 📅 Fri, 03 Jul 2026 00:00:00 -0400
- [[2026-07-04_radar_UniWind_Toward_Unified_Day-Ahe|UniWind: Toward Unified Day-Ahead Wind Power Forecasting via Physics-Informed State Routing]] · [link](https://arxiv.org/abs/2607.01670) · 📅 Fri, 03 Jul 2026 00:00:00 -0400
- [[2026-07-04_radar_Itextsuperscript2RiMA_Spectral|I\textsuperscript{2}RiMA: Spectral Riemannian Representation with Temporal Attention for Mental Stress Detection based on EEG Signals]] · [link](https://arxiv.org/abs/2607.01279) · 📅 Fri, 03 Jul 2026 00:00:00 -0400

## Liên quan
- [[Radar — AI trong Khoa học, Y tế và Đời sống]]
- [[Radar — Y tế và Chăm sóc sức khỏe công nghệ cao]]
- [[Radar — Ứng dụng AI và Khoa học- Y tế, Vật lý, Thiên văn, Game và IoT]]