---
source_count: 15
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-07-22
---

# AI trong Công nghiệp, Y tế & Khoa học — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — AI trong Công nghiệp, Y tế & Khoa học]] · 15 nguồn · 🗓 2026-07-22

## Tổng hợp đầy đủ

- **[[Radar — AI trong Công nghiệp, Y tế & Khoa học|Sila]] gọi vốn 300 triệu USD mở rộng sản xuất cực dương silicon:** Startup vật liệu [[Radar — Ứng dụng AI trong thiết kế và phát minh vật liệu mới|pin]] [[Radar — AI trong Công nghiệp, Y tế & Khoa học|Sila]] đã huy động thành công 300 triệu USD để mở rộng nhà máy tại bang Washington nhằm sản xuất đủ vật liệu cực dương cho hơn 100,000 xe điện. Vật liệu cực dương gốc silicon của Sila có thể lưu trữ nhiều hơn tới 40% năng lượng so với cực dương graphite truyền thống và sạc nhanh hơn. Đây là giải pháp thay thế quan trọng cho graphite Trung Quốc (vốn chiếm 3/4 chuỗi cung ứng toàn cầu), giúp các nhà sản xuất ô tô ngoài Trung Quốc tránh được các hàng rào thuế quan. Sila hiện đã ký hợp đồng cung cấp cho Mercedes và Panasonic.
- **Vai trò của mô phỏng trong [[Radar — AI vật lý, Robot học và Mô hình Thế giới (World-Action Models)|AI vật lý]] ([[Radar — AI trong Công nghiệp, Y tế & Khoa học|Physical AI]]):** Các tác giả từ [[NVIDIA]] nhấn mạnh rằng thách thức lớn nhất của [[Radar — AI vật lý, Robot học và Mô hình Thế giới (World-Action Models)|AI vật lý]] và robot là tính sẵn có của dữ liệu. Khác với LLM có thể học từ Internet, robot cần học từ các tương tác vật lý thực tế (như khi cốc bị trượt, dây cáp bị uốn cong). Việc thu thập dữ liệu này trong thế giới thực rất chậm, đắt đỏ và nguy hiểm. Mô phỏng cung cấp một cầu nối bằng cách tạo ra lượng lớn dữ liệu chân thực về mặt hình ảnh và chuẩn xác về mặt vật lý để huấn luyện và đánh giá các chính sách điều khiển robot.
- **FUSAR-R1 - Mô hình lập luận giải thích ảnh SAR:** Ảnh radar khẩu độ tổng hợp (SAR) thường bị ảnh hưởng bởi nhiễu đốm (speckle noise), đặc tính tán xạ phức tạp và ghép cặp mục tiêu-nền, khiến việc giải thích rất khó khăn. FUSAR-R1 giải quyết vấn đề này bằng cách xây dựng dữ liệu lập luận chuỗi suy nghĩ (CoT) rõ ràng mô phỏng quá trình phân tích của các chuyên gia con người, kết hợp với chiến lược [[Học tăng cường]] (RL) để tối ưu hóa đầu ra dựa trên kết quả suy luận, mang lại khả năng tự sửa lỗi và phán đoán logic cho mô hình.
- **NeoST - [[Radar — Chuỗi thời gian và luồng dữ liệu — mô hình nền, drift, autoscaling|Mô hình nền]] tảng không-thời gian từ [[Radar — Dữ liệu huấn luyện — chọn bằng mô hình proxy, prompt tổng hợp, gán nhãn có AI|dữ liệu tổng hợp]]:** NeoST là [[Radar — Chuỗi thời gian và luồng dữ liệu — mô hình nền, drift, autoscaling|mô hình nền]] tảng không-thời gian đầu tiên được huấn luyện hoàn toàn trên các hệ thống tổng hợp được tạo ra theo quy trình (procedurally generated synthetic systems). NeoST giới thiệu một kiến trúc lập luận không gian ẩn giúp tạo và tinh chỉnh lặp đi lặp lại nhiều quỹ đạo tương lai mà không bị tích tụ sai số tuần tự, đồng thời sử dụng các mục tiêu không gian ẩn tập trung vào động lực cấu trúc để cho phép hiệu chỉnh tại thời điểm suy luận dưới sự dịch chuyển phân phối.
- **Building2Building (B2B) - Benchmark học tăng cường cho HVAC:** B2B là một bộ môi trường điều khiển Hệ thống sưởi, thông gió và điều hòa không khí (HVAC) thực tế quy mô lớn được xây dựng trên EnergyPlus (trình mô phỏng tòa nhà tiên tiến). B2B tương thích hoàn toàn với giao diện Gymnasium và tích hợp bộ tạo tòa nhà tham số, cho phép tạo ra các cấu hình tòa nhà đa dạng với không gian quan sát và hành động không đồng nhất để nghiên cứu các thách thức về thích ứng mục tiêu, thích ứng động lực học và chuyển giao chéo miền trong học tăng cường.
- **Các nghiên cứu ứng dụng chuyên ngành khác:**
  - *MFGNet-Gear:* Bộ dữ liệu 3D tổng hợp gồm 24,000 lưới đa giác và đám mây điểm được ghép cặp trên 12 thiết kế bánh răng và 4 lớp chất lượng để phục vụ kiểm định chất lượng sản xuất thông qua học sâu.
  - *AdaSurvMamba:* Khung thích ứng cho phân tích sinh tồn đa phương thức (kết hợp ảnh slide mô bệnh học toàn tấm WSI và hồ sơ bộ gen) sử dụng mô hình Mamba. Khung tích hợp mô-đun DSIR để điều chỉnh động cường độ tương tác chéo phương thức và mô-đun SAS để tái tổ chức các token rời rạc thành các chuỗi liên tục về mặt ngữ nghĩa.
  - *DiffARFNO:* Khung hai giai đoạn kết hợp Fourier-MIONet tự hồi quy (dự đoán thô) với bộ hiệu chỉnh mô hình khuếch tán ẩn khử nhiễu điều kiện (DDIM) để dự đoán chính xác sự tiến hóa của giọt phun trong công nghệ in phun (IJP) dài hạn.
  - *RL-NSGA-II-GRC:* Thuật toán di truyền phân loại không chi phối II được dẫn dắt bởi học tăng cường và tăng cường bằng hệ số quan hệ xám (GRC) để tối ưu hóa danh mục đầu tư NASDAQ (giảm thiểu rủi ro và tối đa hóa lợi nhuận), đạt tỷ lệ Sharpe hàng năm là 1.92.
  - *Độ cong Ricci rời rạc phân loại nếp gấp protein:* Sử dụng độ cong Ollivier-Ricci và Forman-Ricci trên đồ thị tiếp xúc Calpha làm bộ mô tả cấu trúc siêu nhẹ (chỉ 22 chiều) để phân loại nếp gấp protein, đạt macro-F1 0.71 trên CATH, vượt trội hơn các embedding ESM-2 (150M) được trung bình hóa.
  - *Depth-Regularized JEPA World Models:* Tích hợp giám sát độ sâu như một tiền nghiệm hình học kết hợp với bộ điều hòa ẩn đẳng hướng (SIGReg) để huấn luyện mô hình thế giới JEPA trên video từ robot nông nghiệp thực tế ngoài trời, giúp giảm 33% lỗi ước tính vị trí trực quan (visual odometry).
  - *Deep Learning-based Filtering (DLF) cho mã hóa video:* Khảo sát phần cứng toàn diện về các kỹ thuật lọc dựa trên học sâu để giảm thiểu các hiện tượng giả do nén trong các tiêu chuẩn HEVC/H.265 và VVC/H.266 trên các thiết bị điện tử tiêu dùng bị giới hạn về băng thông bộ nhớ và điện năng tiêu thụ.
  - *Dual-Domain Self-Supervised Artifact Removal cho PACT:* Khung loại bỏ nhiễu ảnh tự giám sát cho Chụp ảnh cắt lớp vi tính quang âm (PACT) sử dụng mạng nơ-ron Siamese siêu nhẹ và hàm mất mát tích hợp độ trung thực chéo miền và tính nhất quán trọng số bất định.
  - *Phát hiện drone bằng CNN gọn nhẹ:* Chuyển đổi các mẫu tín hiệu tần số vô tuyến (RF) thu được từ drone thành các hình ảnh miền thời gian được raster hóa, sau đó sử dụng các mạng CNN siêu nhẹ tích hợp vào chuỗi xử lý tín hiệu GNU Radio để phát hiện drone theo thời gian thực mà không cần tiền xử lý miền tần số (spectrogram).
  - *RouteCost:* Khung đa giai đoạn ước tính chi phí vận chuyển trước khi đặt hàng trong thương mại điện tử bằng cách phân rã bài toán thành dự báo nhu cầu theo thời gian, định giá cơ sở dựa trên thẻ phí, hiệu chỉnh phần dư giai đoạn 2 và suy luận gom hộp dựa trên proxy.

---

## Nguồn (15)
- [[2026-07-21_radar_The_State_of_Simulation_for_Ph|The State of Simulation for Physical AI: An Overview]] · [link](https://huggingface.co/blog/nvidia/state-of-simulation-for-physical-ai) · 📅 Tue, 21 Jul 2026 20:00:27 GMT
- [[2026-07-21_radar_Bucking_EV_slowdown_Sila_raise|Bucking EV slowdown, Sila raises $300M to expand battery materials factory]] · [link](https://techcrunch.com/2026/07/21/bucking-ev-slowdown-sila-raises-300m-to-expand-battery-materials-factory/) · 📅 Tue, 21 Jul 2026 19:36:35 +0000
- [[2026-07-21_radar_A_Synthetic_3D_Gear_Dataset_fo|A Synthetic 3D Gear Dataset for Manufacturing Quality Inspection (MFGNet-Gear)]] · [link](https://arxiv.org/abs/2607.16288) · 📅 Tue, 21 Jul 2026 00:00:00 -0400
- [[2026-07-21_radar_A_Shared_Latent_for_Partially-|A Shared Latent for Partially-Labeled Multi-Task Facial Affect Recognition]] · [link](https://arxiv.org/abs/2607.16285) · 📅 Tue, 21 Jul 2026 00:00:00 -0400
- [[2026-07-21_radar_Diffusion-corrected_Autoregres|Diffusion-corrected Autoregressive Fourier Neural Operator for Droplet Evolution Prediction]] · [link](https://arxiv.org/abs/2607.16238) · 📅 Tue, 21 Jul 2026 00:00:00 -0400
- [[2026-07-21_radar_AdaSurvMamba_Dynamic_Fusion_an|AdaSurvMamba: Dynamic Fusion and Semantic Scanning for Multimodal Survival Analysis]] · [link](https://arxiv.org/abs/2607.16260) · 📅 Tue, 21 Jul 2026 00:00:00 -0400
- [[2026-07-21_radar_Reinforcement_Learning-Guided_|Reinforcement Learning-Guided NSGA-II Enhanced with Gray Relational Coefficient for Multi-Objective Optimization: Application to NASDAQ Portfolio Optimization]] · [link](https://arxiv.org/abs/2607.16194) · 📅 Tue, 21 Jul 2026 00:00:00 -0400
- [[2026-07-21_radar_Discrete_Ricci_Curvature_on_Pr|Discrete Ricci Curvature on Protein Contact Graphs for Lightweight Fold Classification]] · [link](https://arxiv.org/abs/2607.16553) · 📅 Tue, 21 Jul 2026 00:00:00 -0400
- [[2026-07-21_radar_Depth-Regularized_JEPA_World_M|Depth-Regularized JEPA World Models Learn More Transferable Representations from Real Outdoor Robot Data]] · [link](https://arxiv.org/abs/2607.16314) · 📅 Tue, 21 Jul 2026 00:00:00 -0400
- [[2026-07-21_radar_FUSAR-R1_A_Large-Scale_Reasoni|FUSAR-R1: A Large-Scale Reasoning Model for Intelligent Interpretation of SAR Images]] · [link](https://arxiv.org/abs/2607.16819) · 📅 Tue, 21 Jul 2026 00:00:00 -0400
- [[2026-07-21_radar_Learning_Spatio-Temporal_Found|Learning Spatio-Temporal Foundation Models from Pure Synthetic Data]] · [link](https://arxiv.org/abs/2607.16251) · 📅 Tue, 21 Jul 2026 00:00:00 -0400
- [[2026-07-21_radar_Deep_Learning-based_Filtering_|Deep Learning-based Filtering for Video Coding: A Survey on Architectures, Algorithms, and Complexity Analysis]] · [link](https://arxiv.org/abs/2607.16319) · 📅 Tue, 21 Jul 2026 00:00:00 -0400
- [[2026-07-21_radar_Building2Building_A_Large_Scal|Building2Building: A Large Scale Benchmark for Generalizable Real-World Reinforcement Learning]] · [link](https://arxiv.org/abs/2607.16534) · 📅 Tue, 21 Jul 2026 00:00:00 -0400
- [[2026-07-21_radar_Dual-Domain_Self-Supervised_Ar|Dual-Domain Self-Supervised Artifact Removal Framework for Photoacoustic Computed Tomography]] · [link](https://arxiv.org/abs/2607.16304) · 📅 Tue, 21 Jul 2026 00:00:00 -0400
- [[2026-07-21_radar_Compact_convolutional_neural_n|Compact convolutional neural networks for AI-based drone detection system]] · [link](https://arxiv.org/abs/2607.16455) · 📅 Tue, 21 Jul 2026 00:00:00 -0400