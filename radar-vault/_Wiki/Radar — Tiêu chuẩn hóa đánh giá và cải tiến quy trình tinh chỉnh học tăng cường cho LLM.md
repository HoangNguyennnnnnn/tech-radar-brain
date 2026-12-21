---
aliases:
- Decision-Process Cards
- LoCo
- RootReasoner
- SmartInvest
- VANTAJ
- PaperBench
source_count: 7
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
type: note
updated: '2026-12-21'
---

# Tiêu chuẩn hóa đánh giá và cải tiến quy trình tinh chỉnh học tăng cường cho LLM

> 🔬 Nghiên cứu · 7 nguồn · 🗓 🆕 Mới 2026-12-20

## Điểm chính

- Đề xuất Tiêu chuẩn Thẻ Quy trình Quyết định (Decision-Process Cards - DPC) để minh bạch hóa phạm vi và giả định của các tuyên bố học tăng cường (RL) trên LLM.
- Phương pháp LoCo gán điểm thưởng mịn ở cấp độ ràng buộc (constraint-level credit) giúp mô hình tuân thủ hướng dẫn tốt hơn.
- RootReasoner ứng dụng [[Radar — Đo và hiểu năng lực suy luận của LLM — câu đố, không gian, theo dõi trạng thái|chuỗi suy luận]] CoT chuyên biệt và cơ chế tự hiệu chỉnh (self-rectification) để phân tích nguyên nhân gốc rễ sự cố hệ thống mà không cần dữ liệu nhãn người.
- SmartInvest kết hợp thuật toán xếp hạng cây và LM ranker để phát hiện các doanh nghiệp tiềm năng đầu tư tại Ninh Ba từ dữ liệu đa nguồn.
- Mô hình [[Radar — Phương pháp đánh giá AI — LLM-as-judge, mô phỏng người dùng, đánh giá thưa|giám khảo đa phương thức]] VANTAJ (0.8B) đạt kết quả SOTA trong việc đánh giá câu trả lời dạng tự do bằng cách giám sát ở cấp nguyên tử (atomic supervision).
- Tự động hóa tạo rubric đánh giá tái tạo bài báo khoa học ML cho tập PaperBench bằng Agent tự cải thiện.
- Phương pháp học mô hình hành động (action model learning) từ quỹ đạo trạng thái giúp LLM lập kế hoạch tổng quát mà không cần mô hình PDDL viết tay.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Tiêu chuẩn hóa đánh giá và cải tiến quy trình tinh chỉnh học tăng cường cho LLM (chi tiết)|Tiêu chuẩn hóa đánh giá và cải tiến quy trình tinh chỉnh học tăng cường cho LLM — chi tiết]]

## Nguồn (7)
- [[2026-12-18_radar_A_Self-Improving_Rubric-Genera|A Self-Improving Rubric-Generation Agent for Machine Learning Paper Reproduction]] · [link](https://arxiv.org/abs/2612.25198) · 📅 Thu, 17 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_SmartInvest_Multi-view_Enterpr|SmartInvest: Multi-view Enterprise Ranking and LLM-Assisted Investment Analysis]] · [link](https://arxiv.org/abs/2612.28321) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_RootReasoner_Root_Cause_Analys|RootReasoner: Root Cause Analysis with Self-Rectified LLMs]] · [link](https://arxiv.org/abs/2612.28117) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_Dont_Judge_an_Answer_by_Its_Ph|Don't Judge an Answer by Its Phrasing: Atomic Supervision Makes a 0.8B Multimodal Judge General-Purpose]] · [link](https://arxiv.org/abs/2612.27728) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_Decision-Process_Cards_Rethink|Decision-Process Cards: Rethinking How RL Claims Are Reported]] · [link](https://arxiv.org/abs/2612.27947) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_Do_LLMs_Need_a_Domain_Learning|Do LLMs Need a Domain? Learning Action Models for Generalized Planning]] · [link](https://arxiv.org/abs/2612.28069) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_Do_LLMs_Know_Where_Constraints|Do LLMs Know Where Constraints Bite? Towards Fine-Grained Reward Signals for Instruction Following]] · [link](https://arxiv.org/abs/2612.28233) · 📅 Fri, 18 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Học Liên tục, Tinh chỉnh và Alignment cho LLM]]
- [[Radar — Nghiên cứu Tối ưu hóa, Căn chỉnh & Đánh giá LLM]]
- [[Radar — Khả năng nhận biết và điều kiện hóa vector can thiệp (Injected Concepts)]]
- [[Radar — Huấn luyện suy luận cho LLM — RLVR, phần thưởng từ giám khảo, suy luận tiềm ẩn]]