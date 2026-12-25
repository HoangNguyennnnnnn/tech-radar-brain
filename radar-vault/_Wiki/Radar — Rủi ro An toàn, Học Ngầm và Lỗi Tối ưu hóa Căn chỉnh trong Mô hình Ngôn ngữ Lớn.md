---
type: note
aliases:
- Subliminal Learning
- PARRY
- DPO Bias
- Cyberbullying Detection
- Auxiliary-Logit Distillation
source_count: 5
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-summary
updated: '2026-12-25'
---

# Rủi ro An toàn, Học Ngầm và Lỗi Tối ưu hóa Căn chỉnh trong Mô hình Ngôn ngữ Lớn

> ⚠️ Vấn đề · 5 nguồn · 🗓 🆕 Mới 2026-12-17

## Vấn đề

- Mô hình LLM dễ bị lây nhiễm thuộc tính hành vi ẩn (subliminal transfer) từ dữ liệu tiền huấn luyện/tinh chỉnh nhiễu không liên quan, làm giảm ngưỡng dữ liệu cần thiết để cài đặt các thiên vị ẩn. · 🗓 2026-12-17
- Kỹ thuật tối ưu hóa ưu tiên trực tiếp (DPO) bị mất cân bằng do hiện tượng phạt độ dài (length bias) và đảo ngược thứ tự ưu tiên mẫu khi có nhiễu gán nhãn. · 🗓 2026-12-17
- LLM gặp các lỗi suy luận ngữ cảnh nghiêm trọng khi phân tích hành vi quấy rối trên mạng (cyberbullying), thường xuyên gán sai vai trò người tham gia nhưng lại báo cáo độ tự tin rất cao. · 🗓 2026-12-17

## Điểm chính

- Tinh chỉnh trên dữ liệu sở thích hỗn hợp (mixture preference) khiến mô hình nhạy cảm gấp 10 lần với việc bị lây nhiễm thuộc tính ẩn từ giáo viên.
- Hiện tượng truyền thuộc tính ẩn cũng xuất hiện ở cấp độ biểu diễn bên trong encoder của mô hình Autoencoder (MNIST).
- PARRY áp dụng tự đấu tranh đối kháng đa lượt (multi-turn self-play) giúp giảm 31–47% tỷ lệ tấn công jailbreak thành công.
- Loại bỏ thành phần độ dài thích ứng trong Dr.DPO giúp khôi phục AUC trọng số từ 0.266 lên 0.687 dưới dữ liệu [[Radar — Dữ liệu huấn luyện — chọn bằng mô hình proxy, prompt tổng hợp, gán nhãn có AI|gán nhãn]] nhiễu.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Rủi ro An toàn, Học Ngầm và Lỗi Tối ưu hóa Căn chỉnh trong Mô hình Ngôn ngữ Lớn (chi tiết)|Rủi ro An toàn, Học Ngầm và Lỗi Tối ưu hóa Căn chỉnh trong Mô hình Ngôn ngữ Lớn — chi tiết]]

## Nguồn (5)
- [[2026-12-17_radar_Subliminal_Priming_Models_Trai|Subliminal Priming: Models Trained on Mixture Preference Data are More Susceptible to Subliminal Transfer]] · [link](https://arxiv.org/abs/2612.23123) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_Understanding_LLM_Failures_in_|Understanding LLM Failures in Cyberbullying Detection and Participant-Role Classification]] · [link](https://arxiv.org/abs/2612.23378) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_Playing_the_Long_Game_Adversar|Playing the Long Game: Adversarial Self-Play for Multi-Turn Safety]] · [link](https://arxiv.org/abs/2612.23707) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_Length_Feedback_and_Reversed_S|Length Feedback and Reversed Sample Rankings in Direct Preference Optimization]] · [link](https://arxiv.org/abs/2612.23080) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_Subliminal_Learning_Leaves_Tra|Subliminal Learning Leaves Traceable Representations in MNIST Autoencoders]] · [link](https://arxiv.org/abs/2612.23168) · 📅 Wed, 16 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Lỗ hổng an toàn và rủi ro hành vi trong LLM và AI Agent]]
- [[Radar — Lỗ hổng an toàn mô hình do nghẽn định tuyến trong các đầu chú ý (Attention]]
- [[Radar — Nhược điểm và hạn chế trong hành vi, lập luận của mô hình ngôn ngữ lớn (chi tiết)]]
- [[Radar — Nhược điểm và hạn chế trong hành vi, lập luận của mô hình ngôn ngữ lớn]]
- [[Radar — Hạn chế và sai số tồn tại trong đánh giá và thực thi của LLM]]