---
source_count: 15
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: '2026-10-24'
---

# Các tiến bộ kỹ thuật, tối ưu hóa hệ thống và thuật toán AI mới — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Các tiến bộ kỹ thuật, tối ưu hóa hệ thống và thuật toán AI mới]] · 15 nguồn · 🗓 2026-06-28

## Tổng hợp đầy đủ

- **[[Radar — Nghiên cứu AI- Tối ưu hóa hiệu năng, nén token và phục vụ mô hình (LLM Serving &|Tối ưu hóa hiệu năng]] và tài nguyên**:
  - *DSpark*: Tài liệu từ DeepSeek-ai giới thiệu phương pháp giải mã suy đoán giúp tăng tốc độ suy luận của LLM.
  - *ContextForge*: Hệ thống tái chế ngữ cảnh giúp duy trì thông tin qua các lượt hội thoại dài bằng cách kết hợp tạo truy vấn cấu trúc và truy xuất bộ nhớ ngoài, giảm thiểu lượng token tiêu thụ mà không cần nạp lại toàn bộ lịch sử chat.
  - *JERP*: Khung học đồng thời quy tắc trải nghiệm và chính sách cho agent, giúp cập nhật kho quy tắc từ các quỹ đạo tương tác thực tế, giữ cho quy tắc luôn đồng bộ với chính sách đang tiến hóa của mô hình.
  - *ReTeX*: Khung khôi phục hiệu năng của các chuyên gia tác vụ riêng lẻ từ một mô hình đã hợp nhất (merged model) bằng cách dự đoán các sai lệch tham số dưới dạng biến đổi affine, đạt tỷ lệ khôi phục hơn 95% hiệu năng gốc.
- **Mô hình thế giới và Agent tự tiến hóa**:
  - *Einstein World Models (EWM)*: Đóng vai trò như một hệ thống lập luận trực quan, cho phép LLM gọi một mô-đun thế giới để tạo ra các đoạn mô phỏng hình ảnh ngắn về các kịch bản giả định, giúp LLM kiểm chứng giả thuyết trực quan trước khi đưa ra kết luận bằng văn bản.
  - *[[Radar — Khung phát triển (Framework) & Đánh giá (Benchmark) AI Agent|AgentX]]*: Hệ thống đa agent tự tiến hóa áp dụng cho các hệ thống gợi ý công nghiệp, tự động hóa toàn bộ chu trình từ lên ý tưởng, viết mã nguồn, triển khai thử nghiệm A/B trực tuyến đến tích lũy tri thức từ thất bại/thành công mà không cần kỹ sư con người can thiệp trực tiếp.
  - *LiMoDE*: Kiến trúc hỗn hợp chuyên gia động (MoE) hai giai đoạn dành cho robot thao tác liên tục, giúp học kỹ năng mới và chuyển giao tri thức mà không bị [[Radar — Chưng cất tri thức, học liên tục và dữ liệu pretraining|quên]] các kỹ năng đã học trước đó.
- **AI biên ([[Radar — Edge AI — kính AI, tinyML, suy luận trên Jetson|Edge AI]]) và [[Radar — Ứng dụng LLM theo ngành — IoT, nhà thông minh, logistics, công nghiệp|IoT]]**:
  - *Dot-Flik*: Hệ thống giám sát côn trùng phân tán sử dụng thuật toán lọc khung hình dựa trên phân tích mật độ chuyển động tại biên, giảm 60-80% lượng khung hình cần truyền tải và tiết kiệm 22.6% năng lượng trên phần cứng giá rẻ.
  - *VMTAD*: Mô hình Transformer video kèm bộ nhớ không giám sát, giúp robot nông nghiệp Grillion phát hiện vật cản nằm dưới tán cây (nơi LiDAR không quét được) bằng cách học các mô hình thị giác bình thường của môi trường mà không cần nhãn dữ liệu.
  - *NEST-V1*: Khung dịch từ giọng nói tiếng Nepal sang avatar ngôn ngữ ký hiệu biểu cảm cảm xúc với kiến trúc siêu nhẹ chỉ 22.1 triệu tham số, đạt độ chính xác nhận dạng giọng nói 81.1% và nhận dạng cảm xúc 79.21%.
- **Lý thuyết quản trị và mạng lưới**:
  - *Thuyết đảo ngược quản trị (Governance Inversion Hypothesis - GIH)*: Lập luận rằng khi các quy định pháp lý về AI ngày càng dày đặc và phức tạp, các tổ chức có xu hướng tập trung vào việc tuân thủ thủ tục mang tính hình thức, dẫn đến việc suy giảm khả năng kiểm soát kỹ thuật thực tế và khả năng can thiệp trực tiếp vào các hạ tầng AI trung gian vốn rất mơ hồ.
  - *AURORA-AI*: Khung điều phối tài nguyên thích ứng kết hợp lý thuyết điều khiển phản hồi Hamilton-Jacobi-Bellman và giám sát độ ổn định Lyapunov để phân bổ động ngân sách tính toán cho các mô hình AI, giúp hệ thống phục hồi ngay lập tức trước các biến động lớn (sự kiện thiên nga đen) so với mức trễ 88 bước của các phương pháp tĩnh.
  - *Geo-FairFed*: Hệ thống định tuyến công bằng hình học cho mạng biên 6G, tích hợp mạng thần kinh đồ hyperbolic (HGNN) để tối ưu hóa hiệu suất định tuyến đồng đều giữa các nút mạng, giảm 20% độ trễ trung bình và 17% năng lượng tiêu thụ.

## Nguồn (15)
- [[2026-06-28_radar_DSpark_Speculative_decoding_ac|DSpark: Speculative decoding accelerates LLM inference [pdf]]] · [link](https://github.com/deepseek-ai/DeepSpec/blob/main/DSpark_paper.pdf) · 📅 [[Radar — Tối ưu hoá và lập kế hoạch — tổ hợp, Bayes, LLM sinh heuristic|Sat]], 27 Jun 2026 09:18:52 +0000
- [[2026-06-28_radar_AgentX_Towards_Agent-Driven_Se|AgentX: Towards Agent-Driven Self-Iteration of Industrial Recommender Systems]] · [link](https://arxiv.org/abs/2606.26859) · 📅 [[Radar — Tối ưu hoá và lập kế hoạch — tổ hợp, Bayes, LLM sinh heuristic|Sat]], 27 Jun 2026 00:00:00 -0400
- [[2026-06-28_radar_LCAi_Life_Cycle_Assessment_wit|LCAi: Life Cycle Assessment with big data fusion and retrieval-augmented generation-assisted interpretation]] · [link](https://arxiv.org/abs/2606.26857) · 📅 Sat, 27 Jun 2026 00:00:00 -0400
- [[2026-06-28_radar_EO-WM_A_Physically_Informed_Wo|EO-WM: A Physically Informed World Model for Probabilistic Earth Observation Forecasting]] · [link](https://arxiv.org/abs/2606.27277) · 📅 Sat, 27 Jun 2026 00:00:00 -0400
- [[2026-06-28_radar_Look-Before-Move_Narrative-Gro|Look-Before-Move: Narrative-Grounded World Visual Attention in Dynamic 3D Story Worlds]] · [link](https://arxiv.org/abs/2606.26964) · 📅 Sat, 27 Jun 2026 00:00:00 -0400
- [[2026-06-28_radar_Lacuna_A_Research_Map_for_Mach|Lacuna: A Research Map for Machine Learning]] · [link](https://arxiv.org/abs/2606.26246) · 📅 Sat, 27 Jun 2026 00:00:00 -0400
- [[2026-06-28_radar_How_to_evaluate_clustering_wit|How to evaluate clustering with ground truth?]] · [link](https://arxiv.org/abs/2606.27061) · 📅 Sat, 27 Jun 2026 00:00:00 -0400
- [[2026-06-28_radar_Vulnerability_of_Natural_Langu|Vulnerability of Natural Language Classifiers to Evolutionary Generated Adversarial Text]] · [link](https://arxiv.org/abs/2606.27215) · 📅 Sat, 27 Jun 2026 00:00:00 -0400
- [[2026-06-28_radar_Reducing_Conversational_Escala|Reducing Conversational Escalation in Large Language Model Dialogue with Nonviolent Communication Constraints]] · [link](https://arxiv.org/abs/2606.26106) · 📅 Sat, 27 Jun 2026 00:00:00 -0400
- [[2026-06-28_radar_Thinking_Like_a_Scientist_A_St|Thinking Like a Scientist? A Structural Study of LLM-Generated Research Methods]] · [link](https://arxiv.org/abs/2606.26130) · 📅 Sat, 27 Jun 2026 00:00:00 -0400
- [[2026-06-28_radar_Multiscale_Exit-Join_Dynamics_|Multiscale Exit-Join Dynamics: Tactical Consensus and Strategic Coalition Formation]] · [link](https://arxiv.org/abs/2606.26139) · 📅 [[Radar — Tối ưu hoá và lập kế hoạch — tổ hợp, Bayes, LLM sinh heuristic|Sat]], 27 Jun 2026 00:00:00 -0400
- [[2026-06-28_radar_A_Multi-Layer_AI_Framework_for|A Multi-Layer AI Framework for Information Landscape Analysis]] · [link](https://arxiv.org/abs/2606.26115) · 📅 [[Radar — Tối ưu hoá và lập kế hoạch — tổ hợp, Bayes, LLM sinh heuristic|Sat]], 27 Jun 2026 00:00:00 -0400
- [[2026-06-28_radar_Privacy-Aware_Agent_Collaborat|Privacy-Aware Agent Collaboration for Dynamic VR Slice Management in 6G SD-RAN]] · [link](https://arxiv.org/abs/2606.26123) · 📅 Sat, 27 Jun 2026 00:00:00 -0400
- [[2026-06-28_radar_Joint_Learning_of_Experiential|Joint Learning of Experiential Rules and Policies for Large Language Model Agents]] · [link](https://arxiv.org/abs/2606.27136) · 📅 Sat, 27 Jun 2026 00:00:00 -0400
- [[2026-06-28_radar_Context_Recycling_for_Long-Hor|Context Recycling for Long-Horizon LLM Inference]] · [link](https://arxiv.org/abs/2606.26105) · 📅 Sat, 27 Jun 2026 00:00:00 -0400

## Liên quan
- [[Radar — Tối ưu Context & Quản lý Mã nguồn Cho LLM]]
- [[Radar — Tối ưu hóa và Mô hình AI chuyên biệt]]
- [[Radar — Thư viện và Mô hình AI chuyên biệt cho Tính toán Hiệu năng cao (Specialized AI]]
- [[Radar — Tài liệu, Giáo trình & Học tập Công nghệ]]
- [[Radar — Đánh giá, Benchmark và Đo lường Năng lực LLM-MLLM]]
- [[Radar — Tác nhân AI và Hệ thống Tìm kiếm-RAG]]
- [[Radar — Nghiên cứu học thuật & Kỹ thuật tối ưu hóa AI]]
- [[Radar — Nghiên cứu AI- Tối ưu hóa hiệu năng, nén token và phục vụ mô hình (LLM Serving &]]