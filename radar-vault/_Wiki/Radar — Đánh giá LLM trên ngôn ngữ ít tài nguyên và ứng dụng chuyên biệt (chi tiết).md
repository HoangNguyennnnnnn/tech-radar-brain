---
source_count: 6
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-20
---

# Đánh giá LLM trên ngôn ngữ ít tài nguyên và ứng dụng chuyên biệt — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Đánh giá LLM trên ngôn ngữ ít tài nguyên và ứng dụng chuyên biệt]] · 6 nguồn · 🗓 2026-12-20

## Tổng hợp đầy đủ

Tập hợp các nghiên cứu về đánh giá năng lực LLM trên các ngôn ngữ ít tài nguyên và tập dữ liệu chuyên ngành:

- **Bộ dữ liệu Pháp lý Bangladesh ([[Radar — Đánh giá LLM trên ngôn ngữ ít tài nguyên và ứng dụng chuyên biệt|BaLeQA]]):** Thử nghiệm trên 3,717 câu trắc nghiệm và 342 câu tự luận từ kỳ thi Luật sư Bangladesh cho thấy các mô hình lớn như GPT-6-Luna và Gemini-3.1-Flash-Lite đạt kết quả cao nhất, trong khi các mô hình tinh chỉnh chuyên sâu về luật tiếng Bangla lại có kết quả kém hơn các hệ thống tổng quát mạnh.
- **Đánh giá dòng mô hình Bilge (Thổ Nhĩ Kỳ):** Bộ mô hình Bilge-9B-base đạt 95.4% độ chính xác trên các cặp câu tối thiểu về ngữ pháp tiếng Thổ Nhĩ Kỳ và chỉ tốn 1.41 token cho mỗi từ tiếng Thổ Nhĩ Kỳ (so với 2.15–2.54 token/từ của các mô hình đối chứng).
- **Kiểm tra rò rỉ dữ liệu tài chính (RCRT Test):** Để phát hiện việc LLM nhớ trước kết quả lịch sử khi dự báo tài chính, phương pháp RCRT loại bỏ biến thiên chu kỳ tuần/tháng/năm trên dữ liệu lợi suất trái phiếu 10 năm. Claude Opus 4.5 dù đạt sai số tuyệt đối MAE chỉ 1.0 bp nhưng có độ dốc phần dư sau tuần bằng -0.03 ở Nhật Bản so với 0.65 ở Mỹ, bộc lộ sự khác biệt rõ rệt về độ phân giải ghi nhớ dữ liệu.
- **Nền tảng nghiên cứu NLP MARSAD:** Workbench tích hợp 170 công cụ phân tích trình duyệt, hỗ trợ dán nhãn hợp tác, đánh giá benchmark mô hình và quản lý lịch sử nhãn bằng mã hash giúp bắt trọn 14 lỗi cài đặt cố ý trong thử nghiệm kiểm chứng độ tái lập.
- **Các nghiên cứu báo chí và nghệ thuật:** AINewsFacets đánh giá khả năng phân tích 3 khía cạnh (chủ đề, góc nhìn, cảm xúc) của tin tức về AI; trong khi nghiên cứu sinh thơ Ba Tư chỉ ra rằng thơ do LLM tạo ra tuân thủ tốt luật thơ (aruz) nhưng hoàn toàn lép vống trước thơ người về tính sáng tạo và độ bất ngờ nghệ thuật.

---

## Nguồn (6)
- [[2026-12-19_radar_Beyond_Numerical_Accuracy_Asse|Beyond Numerical Accuracy: Assessing the Temporal Resolution of LLM Recall in Government Bond Yields]] · [link](https://arxiv.org/abs/2612.27852) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-18_radar_AINewsFacets_A_Dataset_of_Mult|AINewsFacets: A Dataset of Multi-Faceted News Framing Analysis on AI Narratives]] · [link](https://arxiv.org/abs/2612.25662) · 📅 Thu, 17 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_MARSAD_A_Multilingual_NLP_Work|MARSAD: A Multilingual NLP Workbench for Traceable and Reproducible Research]] · [link](https://arxiv.org/abs/2612.28355) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-18_radar_Beyond_Meter_Benchmarking_Form|Beyond Meter: Benchmarking Formal Compliance, Lexical Diversity, and Aesthetic Quality in Persian Poetry Generation]] · [link](https://arxiv.org/abs/2612.26638) · 📅 Thu, 17 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_An_Independent_Single-Protocol|An Independent Single-Protocol Evaluation of the Bilge Turkish-First Open Models]] · [link](https://arxiv.org/abs/2612.28365) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-18_radar_BaLeQA_A_Benchmark_for_Bangla_|BaLeQA: A Benchmark for Bangla Legal Question Answering]] · [link](https://arxiv.org/abs/2612.25477) · 📅 Thu, 17 Dec 2026 00:00:00 -0500