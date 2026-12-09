---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
updated: '2026-12-09'
status: draft
source_count: 3
---

# Ứng dụng Mô hình Ngôn ngữ và Đánh giá AI trong Y tế — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Ứng dụng Mô hình Ngôn ngữ và Đánh giá AI trong Y tế]] · 3 nguồn · 🗓 2026-12-09

## Tổng hợp đầy đủ

Đánh giá độc lập về MedGemma 2 (bài 6) cho thấy mức tăng điểm trên MedQA hoàn toàn độc lập với hiện tượng rò rỉ dữ liệu huấn luyện, thậm chí ưu thế gia tăng lên +19,7 điểm khi tùy chọn đúng được thay bằng "Không có đáp án nào ở trên". Tuy nhiên, ưu thế này đảo ngược khi giới hạn bộ nhớ ở mức 4.096 token hoặc dùng giải mã tham ăn (greedy decoding). 

Để đánh giá chính xác khả năng khai thác thông tin y tế đa lượt (bài 9), hệ thống PatientLM mô phỏng phản ứng của bệnh nhân theo các ý định clinical được cấu trúc hóa. Thử nghiệm cho thấy các giao thức đánh giá cố định trước đây thường che giấu những điểm yếu của trợ lý AI so với môi trường tương tác động. Trong khi đó, bài báo 3 đề xuất cơ chế xác minh tài liệu trích dẫn để quay về câu trả lời closed-book khi không tìm thấy nguồn hỗ trợ, giúp cải thiện hiệu quả chi phí và độ chính xác trong hỏi đáp y tế.

---

## Nguồn (3)
- [[2026-12-09_radar_Influence_Is_Not_Support_Detec|Influence Is Not Support: Detect Disagreement, Verify Support in Retrieval-Gated Medical QA]] · [link](https://arxiv.org/abs/2612.12552) · 📅 Wed, 09 Dec 2026 00:00:00 -0500
- [[2026-12-09_radar_How_robust_are_MedGemma_2s_med|How robust are MedGemma 2's medical gains? An independent, contamination-aware audit against its own base model]] · [link](https://arxiv.org/abs/2612.12130) · 📅 Wed, 09 Dec 2026 00:00:00 -0500
- [[2026-12-09_radar_PatientLM_Controllable_Patient|PatientLM: Controllable Patient Simulation for Interactive Medical Evaluation and Training]] · [link](https://arxiv.org/abs/2612.12583) · 📅 Wed, 09 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Mô hình quyết định phân biệt và tối ưu chi phí token cho AI Agent]]