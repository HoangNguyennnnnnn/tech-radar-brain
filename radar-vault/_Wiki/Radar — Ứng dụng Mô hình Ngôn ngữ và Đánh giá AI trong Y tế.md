---
aliases:
- Ứng dụng Mô hình Ngôn ngữ
- Đánh giá AI trong Y tế
- Medical RAG
- MedAgentCheck
- DIALOG-DeID
- vigiTwin
- Medical AI
source_count: 7
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-summary
type: note
updated: '2026-12-20'
---

# Ứng dụng Mô hình Ngôn ngữ và Đánh giá AI trong Y tế

> ⚠️ Vấn đề · 7 nguồn · 🗓 🔄 Cập nhật 2026-12-20

## Vấn đề

- Hệ thống RAG y tế có tỷ lệ đưa ra câu trả lời sai (false-answer rate) tăng vọt từ 12.4% lên 32.8% khi sử dụng các bộ truy xuất dày đặc (dense retriever) trong điều kiện tài liệu gốc bị ẩn. · 🗓 2026-12-20
- Khung đánh giá tự động "[[Radar — Độ Tin cậy Hạn chế của LLM-as-a-Judge Trong Đánh giá Chiến lược Hội thoại|LLM-as-a-Judge]]" có độ tương đồng thấp với các đánh giá từ chuyên gia y tế thực tế (chỉ số Cohen's kappa đạt từ 0.25 - 0.52). · 🗓 2026-12-20
- Các công cụ nhận dạng tiếng nói (ASR) lâm sàng bỏ sót 20–24% các chỉ dấu ngữ nghĩa (thời gian, mức độ hoài nghi) và làm đảo ngược nghĩa phủ định trong 2–4% trường hợp. · 🗓 2026-12-20
- Báo cáo biến cố bất lợi bị trùng lặp trong cơ sở dữ liệu cảnh giác dược làm sai lệch phân tích thống kê y khoa. · 🗓 2026-12-20

## Điểm chính

- Đánh giá trên PubMedQA cho thấy các mô hình RAG y tế thường tự bịa câu trả lời dựa trên độ tương đồng chủ đề thay vì xác nhận sự tồn tại của chứng cứ.
- Bộ công cụ MedAgentCheck phát hiện các LLM Judge hiện tại có xu hướng chấm điểm trùng khớp với nhau nhưng không phản ánh đúng đánh giá của chuyên gia lâm sàng.
- DIALOG-DeID đề xuất chỉ số sWER và QTP-F1 để đánh giá mức độ suy giảm ngữ nghĩa và rủi ro bảo mật thông tin bệnh nhân trong ghi âm phỏng vấn y tế.
- vigiTwin ứng dụng mô hình xác suất giúp lọc và loại bỏ chính xác các báo cáo y khoa trùng lặp trong hệ thống VigiBase của WHO.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Ứng dụng Mô hình Ngôn ngữ và Đánh giá AI trong Y tế (chi tiết)|Ứng dụng Mô hình Ngôn ngữ và Đánh giá AI trong Y tế — chi tiết]]

## Nguồn (7)
- [[2026-12-19_radar_Faithful_or_Silent_Evaluating_|Faithful or Silent? Evaluating Retrieval Design and Abstention Behavior in Medical Retrieval-Augmented Generation]] · [link](https://arxiv.org/abs/2612.28091) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_Do_LLM_Judges_Agree_With_Exper|Do LLM Judges Agree With Experts? An LLM-as-a-Judge Audit of Medical AI Agent Benchmarks]] · [link](https://arxiv.org/abs/2612.27710) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_DIALOG_DeID_Role_and_Privacy_A|DIALOG DeID: Role and Privacy Aware Transcription for Clinical Interviews Beyond WER]] · [link](https://arxiv.org/abs/2612.28286) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_A_probability-anchored_method_|A probability-anchored method for second-stage adjudication of suspected duplicate reports in pharmacovigilance: algorithm development and validation]] · [link](https://arxiv.org/abs/2612.27260) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-09_radar_Influence_Is_Not_Support_Detec|Influence Is Not Support: Detect Disagreement, Verify Support in Retrieval-Gated Medical QA]] · [link](https://arxiv.org/abs/2612.12552) · 📅 Wed, 09 Dec 2026 00:00:00 -0500
- [[2026-12-09_radar_How_robust_are_MedGemma_2s_med|How robust are MedGemma 2's medical gains? An independent, contamination-aware audit against its own base model]] · [link](https://arxiv.org/abs/2612.12130) · 📅 Wed, 09 Dec 2026 00:00:00 -0500
- [[2026-12-09_radar_PatientLM_Controllable_Patient|PatientLM: Controllable Patient Simulation for Interactive Medical Evaluation and Training]] · [link](https://arxiv.org/abs/2612.12583) · 📅 Wed, 09 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Sự Bất ổn Phân loại Theo Dạng Diễn đạt Trong Phân luồng Y tế Bằng LLM]]
- [[Radar — Vấn đề và Thách thức trong triển khai AI (chi tiết)]]
- [[Radar — Phương pháp trích xuất chứng cứ và tối ưu hóa LLM trong phân tích dữ liệu y tế]]