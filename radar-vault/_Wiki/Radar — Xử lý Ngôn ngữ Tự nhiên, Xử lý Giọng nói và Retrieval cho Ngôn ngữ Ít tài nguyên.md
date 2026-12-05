---
aliases:
- VAI-1.3
- Paxa PoopeyASR
- NaijaWeb
- Soft-Token Injection
- TurnMaster
- SQLConsensus
- QS-Graph
- SIREN
source_count: 9
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-summary
type: note
updated: '2026-12-05'
---

# Xử lý Ngôn ngữ Tự nhiên, Xử lý Giọng nói và Retrieval cho Ngôn ngữ Ít tài nguyên

> 📄 Thông tin · 9 nguồn · 🗓 🆕 Mới 2026-12-05

## Điểm chính

- VAI-1.3: Mô hình ngôn ngữ lớn chủ quyền của Việt Nam 120B tham số (xây dựng từ Nemotron 3 Super Base) nâng điểm VMLU từ 76.56 lên 85.47 và Vi-Safety đạt 97.99.
- Paxa PoopeyASR: Mô hình nhận dạng giọng nói siêu nhẹ 50.5M tham số cho tiếng Thái và tiếng Anh, chạy nhanh gấp 161–394 lần thời gian thực trên CPU.
- Bộ dữ liệu NaijaWeb: Kho ngữ liệu 527.4M token chất lượng cao cho các [[Radar — LLM đa ngôn ngữ — ngôn ngữ ít tài nguyên, dịch máy, an toàn xuyên ngôn ngữ|ngôn ngữ ít tài nguyên]] tại Nigeria (Hausa, Igbo, Yorùbá).
- Các thuật toán nâng cao hiệu năng: Soft-Token Injection (tăng chất lượng RAG tiếng Ấn Độ không cần [[Radar — Hạ tầng huấn luyện — dự đoán thời gian job, nút cổ chai rollout RL|fine-tune]]), TurnMaster (phát hiện điểm kết thúc lượt nói voicebot), SQLConsensus (định lượng độ tin cậy Text-to-SQL), QS-Graph (truy xuất công cụ quy mô lớn) và SIREN (mã hóa Semantic ID định danh đối tượng thị giác).

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Xử lý Ngôn ngữ Tự nhiên, Xử lý Giọng nói và Retrieval cho Ngôn ngữ Ít tài nguyên (chi tiết)|Xử lý Ngôn ngữ Tự nhiên, Xử lý Giọng nói và Retrieval cho Ngôn ngữ Ít tài nguyên — chi tiết]]

## Nguồn (9)
- [[2026-12-05_radar_VAI-13_Sovereign_Vietnamese_LL|VAI-1.3: Sovereign Vietnamese LLMs through Frontier-Scale Post-Training]] · [link](https://arxiv.org/abs/2612.05507) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-05_radar_TurnMaster_A_Synthetic_Spoken_|TurnMaster: A Synthetic Spoken Dialogue Benchmark for Voicebot End-Of-Turn detection]] · [link](https://arxiv.org/abs/2612.05554) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-05_radar_Training-Free_Improvement_with|Training-Free Improvement with Translation-Instruction Soft-Token Injection for Indonesian Retrieval Augmented Generation]] · [link](https://arxiv.org/abs/2612.05132) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-05_radar_SQLConsensus_Confidence_Estima|SQLConsensus: Confidence Estimation in Text-to-SQL from Structural and Execution Agreement]] · [link](https://arxiv.org/abs/2612.05176) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-05_radar_SIREN_Semantic_Index_for_REcog|SIREN: Semantic Index for REcognition of aNything]] · [link](https://arxiv.org/abs/2612.05574) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-05_radar_QS-Graph_Query-Shot_Augmentati|QS-Graph: Query-Shot Augmentation and Graph Hyperlink Expansion for Large-Scale Tool Retrieval]] · [link](https://arxiv.org/abs/2612.04768) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-05_radar_Paxa_PoopeyASR_A_Syllable-Rate|Paxa PoopeyASR: A Syllable-Rate Speech Recognizer for Thai and English]] · [link](https://arxiv.org/abs/2612.05198) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-05_radar_Online_Active_Testing_Adaptive|Online Active Testing: Adaptive Importance Sampling for Unbiased Risk Estimation in Data Streams]] · [link](https://arxiv.org/abs/2612.05567) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-05_radar_NaijaWeb_Advancing_Pretraining|NaijaWeb: Advancing Pretraining for Low-Resource Nigerian Languages with a Quality-Filtered Web Corpus]] · [link](https://arxiv.org/abs/2612.04941) · 📅 Fri, 04 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Xử lý Ngôn ngữ Tự nhiên và Xây dựng Mô hình cho Các Ngôn ngữ Ít Tài nguyên]]
- [[Radar — Xử lý Ngôn ngữ Tự nhiên và Biểu diễn Tri thức]]
- [[Radar — AI giọng nói — nhận dạng đa ngôn ngữ, đánh giá thực thể, agent giọng nói]]