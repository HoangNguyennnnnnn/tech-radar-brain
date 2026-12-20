---
type: note
tags: [type/radar, domain/tech, radar-kind/vấn-đề, radar-detail]
updated: 2026-12-20
status: draft
source_count: 7
---

# Ứng dụng Mô hình Ngôn ngữ và Đánh giá AI trong Y tế — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Ứng dụng Mô hình Ngôn ngữ và Đánh giá AI trong Y tế]] · 7 nguồn · 🗓 2026-12-20

## Tổng hợp đầy đủ

Đây là bản nốt tổng hợp thông tin công nghệ y tế đã được tích hợp đầy đủ, giữ nguyên toàn bộ thông tin cũ và bổ sung thông tin mới:

*   **Đánh giá độc lập về MedGemma 2 (bài 6):** Mức tăng điểm trên MedQA hoàn toàn độc lập với hiện tượng rò rỉ dữ liệu huấn luyện; ưu thế gia tăng lên +19,7 điểm khi tùy chọn đúng được thay bằng "Không có đáp án nào ở trên". Tuy nhiên, ưu thế này bị đảo ngược khi giới hạn bộ nhớ ở mức 4.096 token hoặc dùng giải mã tham ăn (greedy decoding).
*   **Đánh giá tương tác đa lượt với PatientLM (bài 9):** Hệ thống PatientLM mô phỏng phản ứng của bệnh nhân theo các ý định clinical được cấu trúc hóa nhằm đánh giá chính xác khả năng khai thác thông tin y tế đa lượt. Thử nghiệm chỉ ra các giao thức đánh giá cố định trước đây thường che giấu những điểm yếu của trợ lý AI so với môi trường tương tác động.
*   **Cơ chế xác minh tài liệu trích dẫn (bài 3):** Đề xuất cơ chế xác minh tài liệu trích dẫn để tự động quay về câu trả lời closed-book khi không tìm thấy nguồn hỗ trợ, giúp cải thiện hiệu quả chi phí và độ chính xác trong hỏi đáp y tế.
*   **Rủi ro từ chối trả lời của Medical RAG (Medical RAG Abstention):** Thử nghiệm ẩn ngữ cảnh trên PubMedQA (loại trừ 250 đoạn chứng cứ gốc khỏi 52.101 tài liệu) cho thấy khi dữ liệu không tồn tại, mô hình RAG không chủ động từ chối trả lời mà tự tạo thông tin giả. Tỷ lệ câu trả lời sai tăng từ 12,4% (dùng BM25) lên 32,8% khi dùng các kỹ thuật truy xuất dày đặc (dense retrieval).
*   **Sai lệch của LLM Judge (Kiểm toán MedAgentCheck):** Thử nghiệm trên 44 benchmark agent y tế cho thấy các mô hình LLM dùng làm giám khảo có độ đồng thuận với nhau (kappa 0,71–0,76) cao hơn nhiều so với độ đồng thuận giữa chúng và các chuyên gia y tế (kappa 0,25–0,52), cảnh báo rủi ro "ảo tưởng chính xác" trong các benchmark hiện tại.
*   **Mất chỉ dấu ngữ nghĩa khi ghi âm lâm sàng (DIALOG-DeID / PSYCHS-Bench):** Thử nghiệm trên PSYCHS-Bench cho thấy dù WER tổng thể đạt 13,3%, tỷ lệ lỗi gán sai vai người nói (sWER) lên tới 33,1%. Các hệ thống ASR làm mất chỉ dấu ngữ nghĩa quan trọng về mốc thời gian/mức độ hoài nghi trong 20–24% trường hợp và làm đảo ngược nghĩa phủ định (từ "không bệnh" thành "có bệnh") trong 2–4% ngữ cảnh.
*   **Xử lý trùng lặp dữ liệu cảnh giác dược (vigiTwin):** Nhằm tránh việc báo cáo trùng lặp làm sai lệch phân tích an toàn thuốc, thuật toán vigiTwin (kết hợp cấu trúc dữ liệu và LLM) đã loại bỏ chính xác các báo cáo trùng trong cơ sở dữ liệu VigiBase của WHO, nâng độ chính xác phân loại từ 78% lên 90%.

## Nguồn (7)
- [[2026-12-19_radar_Faithful_or_Silent_Evaluating_|Faithful or Silent? Evaluating Retrieval Design and Abstention Behavior in Medical Retrieval-Augmented Generation]] · [link](https://arxiv.org/abs/2612.28091) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_Do_LLM_Judges_Agree_With_Exper|Do LLM Judges Agree With Experts? An LLM-as-a-Judge Audit of Medical AI Agent Benchmarks]] · [link](https://arxiv.org/abs/2612.27710) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_DIALOG_DeID_Role_and_Privacy_A|DIALOG DeID: Role and Privacy Aware Transcription for Clinical Interviews Beyond WER]] · [link](https://arxiv.org/abs/2612.28286) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_A_probability-anchored_method_|A probability-anchored method for second-stage adjudication of suspected duplicate reports in pharmacovigilance: algorithm development and validation]] · [link](https://arxiv.org/abs/2612.27260) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-09_radar_Influence_Is_Not_Support_Detec|Influence Is Not Support: Detect Disagreement, Verify Support in Retrieval-Gated Medical QA]] · [link](https://arxiv.org/abs/2612.12552) · 📅 Wed, 09 Dec 2026 00:00:00 -0500
- [[2026-12-09_radar_How_robust_are_MedGemma_2s_med|How robust are MedGemma 2's medical gains? An independent, contamination-aware audit against its own base model]] · [link](https://arxiv.org/abs/2612.12130) · 📅 Wed, 09 Dec 2026 00:00:00 -0500
- [[2026-12-09_radar_PatientLM_Controllable_Patient|PatientLM: Controllable Patient Simulation for Interactive Medical Evaluation and Training]] · [link](https://arxiv.org/abs/2612.12583) · 📅 Wed, 09 Dec 2026 00:00:00 -0500
