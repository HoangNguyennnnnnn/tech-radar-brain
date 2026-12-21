---
source_count: 15
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-07-14
---

# Nghiên cứu khoa học và các tiến bộ kỹ thuật trong công nghệ AI — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Nghiên cứu khoa học và các tiến bộ kỹ thuật trong công nghệ AI]] · 15 nguồn · 🗓 2026-07-14

## Tổng hợp đầy đủ

- **Nghiên cứu ngôn ngữ của Anthropic (Bài 8)**: Các nhà nghiên cứu đã xác định được 4 trục chính giải thích 15% sự khác biệt trong cách Claude phản hồi qua các ngôn ngữ: Kính trọng vs. Thận trọng; Ấm áp vs. Khắt khe; Chi tiết vs. Ngắn gọn; và Thẳng thắn vs. Thực thi. Anthropic làm rõ trong phần chú thích rằng các dự đoán từ ngữ mang tính thống kê của mô hình không phản ánh việc mô hình thực sự hiểu hay tự thân sở hữu các giá trị đó.
- **Thử thách [[NVIDIA]] Nemotron (Bài 12)**: Cuộc thi đã thu hút hơn 5.000 thành viên tích cực thuộc 4.000 đội trên [[Radar — Khóa Học Đánh Giá Hệ Thống AI Do Google và Kaggle Tổ Chức|Kaggle]] cùng nghiên cứu cách cải thiện độ chính xác suy luận khi chia sẻ chung một [[Radar — Tranh luận kiểm soát AI — mô hình mở, minh bạch của lab, quyền của con người|mô hình mở]], hạ tầng và các ràng buộc đánh giá.
- **Các bài báo khoa học nổi bật ([[Radar — Các nghiên cứu khoa học nổi bật về AI (arXiv)|arXiv]])**:
    - *GRASP (Bài 44)*: Khung học máy tăng cường (RL) giúp các tác nhân (agents) điều phối linh hoạt các công cụ tìm kiếm ngữ nghĩa, từ khóa và đọc đoạn văn trong suy luận đa bước.
    - *YOLO26 trong nông nghiệp (Bài 45)*: Nghiên cứu đánh giá hiệu năng của kiến trúc YOLO26 (suy luận không cần NMS) trên thiết bị biên (Raspberry Pi 5) để phát hiện cá chết trong nuôi trồng thủy sản.
    - *FlashTrie (Bài 47)*: Tối ưu hóa tìm kiếm chùm tia ràng buộc (constrained beam search) trên GPU, giảm độ trễ tìm kiếm trie xuống dưới 3 ms cho thư viện 800 triệu từ khóa.
    - *AgentAbstain (Bài 48)*: Khung đánh giá đầu tiên về khả năng tự nhận biết khi nào "không nên hành động" của các tác nhân LLM dưới các điều kiện mơ hồ hoặc lỗi công cụ. Gemini 3.1 Pro đạt điểm cao nhất nhưng cũng chỉ đạt 59.5% độ chính xác.
    - *CloakDiff (Bài 49)*: Khung bảo vệ quyền riêng tư có thể đảo ngược, chống lại các cuộc tấn công truy vấn dựa trên văn bản của các Mô hình Ngôn ngữ - Thị giác (VLM) bằng cách nhúng ảnh gốc không hao hụt qua mạng khả nghịch.
    - *WiCAT (Bài 51)*: Mô hình đa chủ thể đầu tiên cho hình ảnh canxi diện rộng của não bộ, hỗ trợ giải mã hành vi zero-shot trên các chủ thể chưa từng thấy trước đó.
    - *ABot-AgentOS (Bài 53)*: Hệ điều hành dành cho robot cung cấp lớp tác nhân suy luận, [[Radar — Nghiên cứu AI- Hệ thống Agent, lập kế hoạch và chất lượng mã nguồn|lập kế hoạch]], bộ nhớ đa phương thức trọn đời (Universal Multi-modal Graph [[Radar — Hệ sinh thái AI Agent & Công cụ hỗ trợ|Memory]]) và cơ chế tự tiến hóa dựa trên lỗi.
    - *PhenoEmbed (Bài 54)*: Mô hình nhúng tự giám sát phân tích động lực học theo mùa của tán cây rừng từ chuỗi thời gian ảnh đa phổ UAV.
    - *SMETA-ZSL (Bài 56)*: Khung phân loại mối đe dọa an ninh mạng zero-shot giúp chuyển đổi các báo cáo CTI phi cấu trúc thành các nguyên mẫu ngữ nghĩa.
    - *EMBRACE (Bài 57)*: Khung học sâu đa nhiệm hỗ trợ đánh giá chất lượng phôi giai đoạn phân cắt trong thụ tinh nhân tạo (IVF).
    - *Nghiên cứu truyền tin Agent (Bài 58)*: Khảo sát ảnh hưởng của định dạng thông điệp (JSON, NL, triples, v.v.) qua nhiều bước truyền tin (multi-hop) giữa các tác nhân AI, chỉ ra rằng định dạng JSON giúp chống sai lệch thông tin tốt nhất ở các tác nhân yếu.
    - *Định tuyến đa phương thức trong y tế (Bài 60)*: Khung định tuyến tường minh giúp giải thích, kiểm toán và tăng độ bền vững cho các dự đoán lâm sàng từ dữ liệu bệnh án điện tử ([[Radar — Phương pháp trích xuất chứng cứ và tối ưu hóa LLM trong phân tích dữ liệu y tế|EHR]]) đa phương thức.

---

## Nguồn (15)
- [[2026-07-14_radar_If_you_want_Claude_to_speak_ni|If you want Claude to speak nicely to you, try Hindi or Arabic]] · [link](https://www.theregister.com/ai-and-ml/2026/07/14/if-you-want-claude-to-speak-nicely-to-you-try-hindi-or-arabic/5271409) · 📅 Tue, 14 Jul 2026 21:39:50 +0200
- [[2026-07-14_radar_Lessons_From_the_Leaderboard_W|Lessons From the Leaderboard: What 5,000+ Kagglers Taught Us About Improving AI Reasoning]] · [link](https://developer.nvidia.com/blog/lessons-from-the-leaderboard-what-5000-kagglers-taught-us-about-improving-ai-reasoning/feed/) · 📅 2026-07-14T18:20:44Z
- [[2026-07-14_radar_GRASP_GRanularity-Aware_Search|GRASP: GRanularity-Aware Search Policy for Agentic RAG]] · [link](https://arxiv.org/abs/2607.10463) · 📅 Tue, 14 Jul 2026 00:00:00 -0400
- [[2026-07-14_radar_Does_YOLO26_Truly_Offer_Advant|Does YOLO26 Truly Offer Advantages Over Its Predecessors for Edge Deployment? A Benchmark Study in Aquaculture]] · [link](https://arxiv.org/abs/2607.09835) · 📅 Tue, 14 Jul 2026 00:00:00 -0400
- [[2026-07-14_radar_Dynamic_Agent_Skills_A_Lifecyc|Dynamic Agent Skills: A Lifecycle Survey and Taxonomy of Evolving Skill Libraries]] · [link](https://arxiv.org/abs/2607.10113) · 📅 Tue, 14 Jul 2026 00:00:00 -0400
- [[2026-07-14_radar_FlashTrie_A_GPU-Accelerated_Co|FlashTrie: A GPU-Accelerated Constrained Beam Search for Generative Retrieval]] · [link](https://arxiv.org/abs/2607.10044) · 📅 Tue, 14 Jul 2026 00:00:00 -0400
- [[2026-07-14_radar_AgentAbstain_Do_LLM_Agents_Kno|AgentAbstain: Do LLM Agents Know When Not to Act?]] · [link](https://arxiv.org/abs/2607.10059) · 📅 Tue, 14 Jul 2026 00:00:00 -0400
- [[2026-07-14_radar_Imperceptible_and_Reversible_A|Imperceptible and Reversible Adversarial Examples against Vision-Language Models for Privacy Protection]] · [link](https://arxiv.org/abs/2607.10329) · 📅 Tue, 14 Jul 2026 00:00:00 -0400
- [[2026-07-14_radar_Metadata-Free_Meta-Reweighted_|Metadata-Free Meta-Reweighted Direct Preference Optimization under Noisy Preference Labels]] · [link](https://arxiv.org/abs/2607.09796) · 📅 Tue, 14 Jul 2026 00:00:00 -0400
- [[2026-07-14_radar_Cross-Subject_Modeling_for_Wid|Cross-Subject Modeling for Widefield Calcium Imaging via Atlas-Aligned Spatiotemporal Tokenization]] · [link](https://arxiv.org/abs/2607.09754) · 📅 Tue, 14 Jul 2026 00:00:00 -0400
- [[2026-07-14_radar_ABot-AgentOS_A_General_Robotic|ABot-AgentOS: A General Robotic Agent OS with Lifelong Multi-modal Memory]] · [link](https://arxiv.org/abs/2607.10350) · 📅 Tue, 14 Jul 2026 00:00:00 -0400
- [[2026-07-14_radar_PhenoEmbed_Self-Supervised_Mul|PhenoEmbed: Self-Supervised Multispectral UAV Time-Series Embeddings for Individual Tree Crown Phenology]] · [link](https://arxiv.org/abs/2607.10231) · 📅 Tue, 14 Jul 2026 00:00:00 -0400
- [[2026-07-14_radar_Distance-Preserving_Embeddings|Distance-Preserving Embeddings in Inhomogeneous Random Graphs]] · [link](https://arxiv.org/abs/2607.10074) · 📅 Tue, 14 Jul 2026 00:00:00 -0400
- [[2026-07-14_radar_SMETA-ZSLSemantic_Meta-Alignme|SMETA-ZSL:Semantic Meta-Alignment for Zero-Shot Threat Classification]] · [link](https://arxiv.org/abs/2607.09936) · 📅 Tue, 14 Jul 2026 00:00:00 -0400
- [[2026-07-14_radar_EMBRACE_A_Multi-task_Framework|EMBRACE: A Multi-task Framework for Comprehensive Quality Assessment in Cleavage-stage Embryo]] · [link](https://arxiv.org/abs/2607.10093) · 📅 Tue, 14 Jul 2026 00:00:00 -0400