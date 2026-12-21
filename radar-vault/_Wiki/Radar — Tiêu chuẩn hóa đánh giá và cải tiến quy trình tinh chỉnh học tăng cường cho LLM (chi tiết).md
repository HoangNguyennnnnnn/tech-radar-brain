---
source_count: 7
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-20
---

# Tiêu chuẩn hóa đánh giá và cải tiến quy trình tinh chỉnh học tăng cường cho LLM — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Tiêu chuẩn hóa đánh giá và cải tiến quy trình tinh chỉnh học tăng cường cho LLM]] · 7 nguồn · 🗓 2026-12-20

## Tổng hợp đầy đủ

Các khung đánh giá, phương pháp [[Học tăng cường]] và agent hỗ trợ ra quyết định nâng cao:

- **Tiêu chuẩn báo cáo RL ([[Radar — Tiêu chuẩn hóa đánh giá và cải tiến quy trình tinh chỉnh học tăng cường cho LLM|Decision-Process Cards]]):** Hiện tại các bài báo ứng dụng RL cho LLM thường mập mờ giữa việc tối ưu hóa ưu tiên dữ liệu tĩnh, RL với phần thưởng xác minh được (RLVR), hay tìm kiếm lúc suy luận. DPC yêu cầu báo cáo rõ: trạng thái, độ mịn hành động, nguồn phần thưởng/chi phí, giả định và bề mặt thích ứng để minh bạch hóa ranh giới đóng góp của nghiên cứu.
- **Gán điểm thưởng mịn LoCo:** Thay vì nén tất cả đánh giá ràng buộc thành một số thực (scalar) rồi phân bổ đều cho mọi token, LoCo sử dụng kỹ thuật leave-one-out để xác định chính xác các token chịu trách nhiệm thực thi từng ràng buộc cụ thể, giúp mở rộng ranh giới tuân thủ chỉ dẫn của LLM.
- **Phân tích nguyên nhân gốc rễ RootReasoner:** Phân tích sự cố hệ thống từ chuỗi dữ liệu giám sát từ xa (telemetry) trên diện rộng rất phức tạp. RootReasoner thiết lập [[Radar — Đo và hiểu năng lực suy luận của LLM — câu đố, không gian, theo dõi trạng thái|chuỗi suy luận]] CoT nhiều giai đoạn và tối ưu hóa phân phối token ở cấp độ quỹ đạo, cho phép phân tích nguyên nhân gốc (RCA) chính xác mà không tốn chi phí dán nhãn thủ công.
- **Đánh giá câu trả lời VANTAJ và Rubric Agent:** Mô hình giám khảo 0.8B VANTAJ sử dụng giám sát nguyên tử để phân biệt sự thay đổi diễn đạt từ ngữ với sự thay đổi về mặt bản chất ngữ cảnh, đạt SOTA trên nhiều benchmark như LongCap-Arena. Trong khi đó, Agent tạo Rubric tự cải thiện chính sách viết tiêu chí đánh giá cho PaperBench giúp giảm MAE từ 0.1276 xuống 0.0943 khi chấm điểm bài báo ML.
- Các hệ thống ứng dụng khác bao gồm SmartInvest giúp xếp hạng doanh nghiệp đầu tư vùng tại Ninh Ba (tăng Recall@100 lên 25.0%) và phương pháp tổng hợp chương trình lập kế hoạch (Generalized Planning) từ quỹ đạo quan sát hoàn toàn.

## Nguồn (7)
- [[2026-12-18_radar_A_Self-Improving_Rubric-Genera|A Self-Improving Rubric-Generation Agent for Machine Learning Paper Reproduction]] · [link](https://arxiv.org/abs/2612.25198) · 📅 Thu, 17 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_SmartInvest_Multi-view_Enterpr|SmartInvest: Multi-view Enterprise Ranking and LLM-Assisted Investment Analysis]] · [link](https://arxiv.org/abs/2612.28321) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_RootReasoner_Root_Cause_Analys|RootReasoner: Root Cause Analysis with Self-Rectified LLMs]] · [link](https://arxiv.org/abs/2612.28117) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_Dont_Judge_an_Answer_by_Its_Ph|Don't Judge an Answer by Its Phrasing: Atomic Supervision Makes a 0.8B Multimodal Judge General-Purpose]] · [link](https://arxiv.org/abs/2612.27728) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_Decision-Process_Cards_Rethink|Decision-Process Cards: Rethinking How RL Claims Are Reported]] · [link](https://arxiv.org/abs/2612.27947) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_Do_LLMs_Need_a_Domain_Learning|Do LLMs Need a Domain? Learning Action Models for Generalized Planning]] · [link](https://arxiv.org/abs/2612.28069) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_Do_LLMs_Know_Where_Constraints|Do LLMs Know Where Constraints Bite? Towards Fine-Grained Reward Signals for Instruction Following]] · [link](https://arxiv.org/abs/2612.28233) · 📅 Fri, 18 Dec 2026 00:00:00 -0500