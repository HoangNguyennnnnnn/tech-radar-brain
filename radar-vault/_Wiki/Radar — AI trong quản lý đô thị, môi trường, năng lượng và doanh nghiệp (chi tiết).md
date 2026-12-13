---
source_count: 9
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: '2026-07-13'
---

# AI trong quản lý đô thị, môi trường, năng lượng và doanh nghiệp — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — AI trong quản lý đô thị, môi trường, năng lượng và doanh nghiệp]] · 9 nguồn · 🗓 2026-07-11

## Tổng hợp đầy đủ

- **SolarChain-Eval**: Đánh giá các [[Radar — Tác nhân AI và Khả năng Giải thích Mô hình|tác nhân AI]] trong thị trường năng lượng phi tập trung dưới dạng Quá trình Quyết định Markov tương thích với Gymnasium. Thử nghiệm cho thấy các tác nhân [[Học tăng cường]] (RL) tối đa hóa phần thưởng thường khai thác dữ liệu phát điện không hợp lệ và tạo thanh khoản ảo nếu không có hình phạt vật lý. Việc tích hợp lớp LLM Planner/Auditor giúp giám sát và điều chỉnh các hành động [[Radar — Quản trị và an toàn AI|rủi ro]] cao của tác nhân RL.
- **MobiDiff**: Khác với các phương pháp khuếch tán liên tục hoặc tiềm ẩn, MobiDiff trực tiếp khử nhiễu các khung sườn ngữ nghĩa đa kênh (không gian, hoạt động, thời gian) để tạo dữ liệu di chuyển thực tế. Thử nghiệm trên dữ liệu của Atlanta, Boston và Seattle cho thấy MobiDiff bảo toàn tốt các phân phối khoảng thời gian và chiều dài quỹ đạo với tốc độ tạo nhanh hơn đáng kể.
- **PARA-PV**: Khung này mã hóa các quan sát PV đa biến thành các biểu diễn dạng mảng, truy xuất các quỹ đạo lịch sử tương đồng, sau đó hiệu chỉnh dự báo bằng adapter gọn nhẹ kết hợp với mô hình nền tảng chuỗi thời gian Chronos được đóng băng. Cuối cùng, một mô-đun sửa lỗi lệch phân phối dựa trên điều kiện ngày/đêm và thời tiết sẽ tinh chỉnh kết quả dự báo.
- **Các nghiên cứu ứng dụng khác**:
  - **Context Graphs**: Mô hình hóa các thực thể doanh nghiệp, mối quan hệ và chuyển đổi trạng thái theo thời gian. Delta Detection Engine liên tục theo dõi thay đổi, kết hợp Proactivity Scorer để xếp hạng thông tin và Surfacing Layer (dùng Claude API) để gửi thông báo kèm giải thích. Thử nghiệm đạt Precision@5 là 0,83 và giảm thời gian phát hiện từ 47 phút xuống dưới 30 giây.
  - **Mô hình nền tảng quan sát Trái Đất (RSFMs)**: Đánh giá các thách thức trong việc chuyển đổi và thích ứng các mô hình nền tảng viễn thám do ràng buộc vật lý đo lường và dữ liệu nhãn thực địa khan hiếm.
  - **Dự báo tảo độc**: Phát triển khung học máy spatio-temporal dự báo sự xuất hiện của tảo độc Pseudo-nitzschia dọc bờ biển Bồ Đào Nha sử dụng hoàn toàn các dữ liệu dự báo từ vệ tinh (nhiệt độ bề mặt biển, chlorophyll-a, v.v.).
  - **INTENT**: Khung dự báo ý định của phương tiện [[Radar — Nghiên cứu AI- Ứng dụng Khoa học, Năng lượng & Giao thông|giao thông]] (đi thẳng, rẽ trái, rẽ phải) tại các giao lộ trước 2 giây bằng mô hình LSTM, đạt độ chính xác 99,71% trên tập dữ liệu InD.
  - **Mô phỏng ổn định thị trường**: Nghiên cứu cơ chế duy trì ổn định thị trường của xã hội gồm 18 tác nhân LLM tự tư tự lợi ([[Radar — Phần cứng & Kiến trúc hạ tầng tối ưu cho AI Agent|DeepSeek-V3]]) dưới các cuộc tấn công của troll. Kết quả cho thấy cơ chế Hòa giải (Mediation) giúp thị trường phục hồi và duy trì lợi ích cho các tác nhân trung thực ngay cả dưới áp lực tấn công tối ưu hóa bằng prompt.
  - **CommuniWave**: Sử dụng mạng bắt giữ hành vi (BCN) dựa trên mmaction2, YOLOv10 (YLX) và mô hình đánh giá hành vi (BEM) dựa trên Random Forest để phân tích video đường phố, tạo biểu đồ biến động hành vi không chính thức nhằm hỗ trợ quản lý đô thị.

---

## Nguồn (9)
- [[2026-07-11_radar_Scalable_and_Trustworthy_Earth|Scalable and Trustworthy Earth Observation Foundation Models]] · [link](https://arxiv.org/abs/2607.07758) · 📅 Fri, 10 Jul 2026 00:00:00 -0400
- [[2026-07-11_radar_Predicting_Pseudo-nitzschia_ha|Predicting Pseudo-nitzschia harmful algal blooms along the Portuguese Coast using satellite-derived predictors]] · [link](https://arxiv.org/abs/2607.07834) · 📅 Fri, 10 Jul 2026 00:00:00 -0400
- [[2026-07-11_radar_INTENT_An_LSTM_Framework_for_V|INTENT: An LSTM Framework for Vehicle Intention Prediction in Intersection Scenarios with Comprehensive Ablation Analysis]] · [link](https://arxiv.org/abs/2607.08316) · 📅 Fri, 10 Jul 2026 00:00:00 -0400
- [[2026-07-11_radar_SolarChain-Eval_A_Physics-Cons|SolarChain-Eval: A Physics-Constrained Benchmark for Trustworthy Economic Agents in Decentralized Energy Markets]] · [link](https://arxiv.org/abs/2607.08681) · 📅 Fri, 10 Jul 2026 00:00:00 -0400
- [[2026-07-11_radar_MobiDiff_Semantic-Aware_Multi-|MobiDiff: Semantic-Aware Multi-Channel Discrete Diffusion for Human Mobility Data Generation]] · [link](https://arxiv.org/abs/2607.08357) · 📅 Fri, 10 Jul 2026 00:00:00 -0400
- [[2026-07-11_radar_PARA-PV_Physics-Aware_Retrieva|PARA-PV: Physics-Aware Retrieval-Augmented PV Prediction Based on Frozen Foundation Model and Distribution Shift Correction]] · [link](https://arxiv.org/abs/2607.08079) · 📅 Fri, 10 Jul 2026 00:00:00 -0400
- [[2026-07-11_radar_Formal_Mechanisms_for_Market_S|Formal Mechanisms for Market Stability in Self-Interested Agent Societies: A Marketplace Simulation Study]] · [link](https://arxiv.org/abs/2607.08652) · 📅 Fri, 10 Jul 2026 00:00:00 -0400
- [[2026-07-11_radar_CommuniWaveA_Machine_Learning_|CommuniWave:A Machine Learning Model for Quantifying the Degree of Temporary Informal Behavior in Urban Communities]] · [link](https://arxiv.org/abs/2607.08554) · 📅 Fri, 10 Jul 2026 00:00:00 -0400
- [[2026-07-11_radar_Context_Graphs_for_Proactive_E|Context Graphs for Proactive Enterprise Agents]] · [link](https://arxiv.org/abs/2607.07721) · 📅 Fri, 10 Jul 2026 00:00:00 -0400

## Liên quan
- [[Radar — Tác động Môi trường & Năng lượng của Hạ tầng Dữ liệu]]
- [[Radar — Nghiên cứu AI- Ứng dụng Khoa học, Năng lượng & Giao thông]]