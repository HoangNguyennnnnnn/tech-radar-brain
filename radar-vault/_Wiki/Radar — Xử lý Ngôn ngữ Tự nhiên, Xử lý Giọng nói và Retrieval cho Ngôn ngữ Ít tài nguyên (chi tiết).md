---
source_count: 9
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: '2026-12-05'
---

# Xử lý Ngôn ngữ Tự nhiên, Xử lý Giọng nói và Retrieval cho Ngôn ngữ Ít tài nguyên — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Xử lý Ngôn ngữ Tự nhiên, Xử lý Giọng nói và Retrieval cho Ngôn ngữ Ít tài nguyên]] · 9 nguồn · 🗓 2026-12-05

## Tổng hợp đầy đủ

Các phát triển công nghệ tập trung vào tính bản địa hóa và hiệu quả xử lý dữ liệu đặc thù:

- **Mô hình Ngôn ngữ và Nhận dạng Giọng nói Bản địa:** 
  - Mô hình `VAI-1.3` được post-training từ [[Radar — Công bố 72 Bộ Dữ liệu Huấn luyện Mở Nemotron của Nvidia|Nemotron 3]] Super 120B-A12B Base với hơn 80 tỷ token tiếng Việt qua các giai đoạn CPT, SFT (8K/128K), RLVR và Distillation (OPD), giữ nguyên năng lực toán/mã hóa (AIME 93.33) đồng thời tối ưu hóa vượt trội cho tri thức tiếng Việt.
  - Mô hình ASR `Paxa PoopeyASR` (50.5M tham số) tính toán chi phí theo âm tiết (syllable-rate), đạt chỉ số lỗi ký tự (WCER) 13.33 trên tiếng Thái, vượt qua mô hình VISAI 337M trong khi chỉ tiêu tốn 2.0 GFLOPs/giây audio.
  - Ngữ liệu `NaijaWeb` được lọc kỹ lưỡng từ Common Crawl thông qua người bản xứ đánh giá và bộ phân loại AI, giúp quá trình pretrain mô hình ngôn ngữ cho tiếng Hausa, Igbo và Yorùbá đạt loss thấp nhất so với các tập dữ liệu hiện có như FineWeb-2 hay WURA.
- **Phương pháp Tối ưu Truy xuất và Đánh giá:** 
  - Kỹ thuật `Soft-Token Injection` nén câu lệnh dịch thành một vector duy nhất để đẩy không gian biểu diễn tiếng Indonesia về phía ngôn ngữ giàu tài nguyên, cải thiện RAG mà không cần cập nhật tham số.
  - `SQLConsensus` kết hợp sự đồng thuận về cấu trúc câu lệnh và kết quả thực thi để ước tính độ chính xác của Text-to-SQL, tăng chỉ số AUROC thêm 7.0 điểm.
  - `QS-Graph` kết hợp Query-Shot Augmentation với mở rộng đồ thị liên kết giúp truy xuất công cụ (tool retrieval) chính xác ở quy mô lớn mà không cần gọi LLM lúc online.
  - `TurnMaster` cung cấp dữ liệu hội thoại tiếng nói tổng hợp để huấn luyện phát hiện lượt dừng (End-Of-Turn) cho Voicebot real-time.
  - `Online Active Testing (OAT)` xây dựng phương pháp tầm soát lấy mẫu quan trọng adaptive để [[Radar — Nghiên cứu tối ưu hóa thuật toán, Đánh giá mô hình và Khoa học máy tính|đánh giá mô hình]] học máy theo [[Radar — Chuỗi thời gian và luồng dữ liệu — mô hình nền, drift, autoscaling|luồng dữ liệu]] thời gian thực (data streams).

---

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
- [[Radar — Mô hình Hoá Giọng nói, Xử lý Âm thanh và Hiệu chỉnh Chuỗi Văn bản Trực tiếp]]