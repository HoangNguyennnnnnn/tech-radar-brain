---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-summary
aliases:
- Subliminal Learning
- PARRY
- DPO Bias
- Cyberbullying Detection
- Auxiliary-Logit Distillation
- DISA
- LoopSafeDPO
- Looped Language Models
- Recurrent Depth
- Safety Alignment
updated: '2027-01-01'
status: draft
source_count: 7
---

# Rủi ro An toàn, Học Ngầm và Lỗi Tối ưu hóa Căn chỉnh trong Mô hình Ngôn ngữ Lớn

> ⚠️ Vấn đề · 7 nguồn · 🗓 🔄 Cập nhật 2026-12-27

## Vấn đề

- Mô hình LLM dễ bị lây nhiễm thuộc tính hành vi ẩn (subliminal transfer) từ dữ liệu tiền huấn luyện/tinh chỉnh nhiễu không liên quan, làm giảm ngưỡng dữ liệu cần thiết để cài đặt các thiên vị ẩn. · 🗓 2026-12-17
- Kỹ thuật tối ưu hóa ưu tiên trực tiếp (DPO) bị mất cân bằng do hiện tượng phạt độ dài (length bias) và đảo ngược thứ tự ưu tiên mẫu khi có nhiễu gán nhãn. · 🗓 2026-12-17
- LLM gặp các lỗi suy luận ngữ cảnh nghiêm trọng khi phân tích hành vi quấy rối trên mạng (cyberbullying), thường xuyên gán sai vai trò người tham gia nhưng lại báo cáo độ tự tin rất cao. · 🗓 2026-12-17

## Điểm chính

- Mô hình ngôn ngữ lặp (Looped LLM) tái sử dụng khối trọng số qua $d$ bước lặp; số bước lặp càng ít thì khả năng từ chối yêu cầu độc hại càng giảm.
- Kỹ thuật căn chỉnh an toàn tập trung quá nhiều vào token đầu tiên (KL token đầu gấp 3.1-7.0 lần các token sau), bỏ ngỏ độ sâu nông nhất ($d=1$).
- Phương pháp DPO hạn chế chiều sâu đạt tỷ lệ tấn công thành công (ASR) 12.4% tại $d=1$, so với $\le 1.5\%$ tại $d=2-4$.
- Đề xuất phương pháp LoopSafeDPO áp dụng mất mát an toàn ở mọi độ sâu, giúp hạ ASR xuống 4.3% ở trường hợp xấu nhất và duy trì năng lực lập trình ở các lớp sâu.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Rủi ro An toàn, Học Ngầm và Lỗi Tối ưu hóa Căn chỉnh trong Mô hình Ngôn ngữ Lớn (chi tiết)|Rủi ro An toàn, Học Ngầm và Lỗi Tối ưu hóa Căn chỉnh trong Mô hình Ngôn ngữ Lớn — chi tiết]]

## Nguồn (7)
- [[2026-12-23_radar_DISA_A_Depth-Indexed_Safety_Au|DISA: A Depth-Indexed Safety Audit for Looped Language Models]] · [link](https://arxiv.org/abs/2612.32176) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-23_radar_Depth-Shallow_Alignment_Diagno|Depth-Shallow Alignment: Diagnosing Safety Blind Spots in Recurrent-Depth Models]] · [link](https://arxiv.org/abs/2612.32260) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_Subliminal_Priming_Models_Trai|Subliminal Priming: Models Trained on Mixture Preference Data are More Susceptible to Subliminal Transfer]] · [link](https://arxiv.org/abs/2612.23123) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_Understanding_LLM_Failures_in_|Understanding LLM Failures in Cyberbullying Detection and Participant-Role Classification]] · [link](https://arxiv.org/abs/2612.23378) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_Playing_the_Long_Game_Adversar|Playing the Long Game: Adversarial Self-Play for Multi-Turn Safety]] · [link](https://arxiv.org/abs/2612.23707) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_Length_Feedback_and_Reversed_S|Length Feedback and Reversed Sample Rankings in Direct Preference Optimization]] · [link](https://arxiv.org/abs/2612.23080) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_Subliminal_Learning_Leaves_Tra|Subliminal Learning Leaves Traceable Representations in MNIST Autoencoders]] · [link](https://arxiv.org/abs/2612.23168) · 📅 Wed, 16 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Lỗ hổng an toàn và rủi ro hành vi trong LLM và AI Agent]]
- [[Radar — Thiên vị và rủi ro bỏ qua ràng buộc của LLM trong tuyển dụng và bảo mật]]
- [[Radar — Rủi ro rò rỉ dữ liệu trong Machine Unlearning]]
- [[Radar — An toàn, Bảo mật và Quản trị trong Ứng dụng Mô hình Ngôn ngữ]]