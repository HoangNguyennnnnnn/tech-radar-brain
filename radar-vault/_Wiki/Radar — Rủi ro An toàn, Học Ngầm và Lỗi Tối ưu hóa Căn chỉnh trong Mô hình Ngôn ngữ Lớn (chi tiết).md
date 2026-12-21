---
source_count: 5
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-detail
type: note
updated: 2026-12-17
---

# Rủi ro An toàn, Học Ngầm và Lỗi Tối ưu hóa Căn chỉnh trong Mô hình Ngôn ngữ Lớn — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Rủi ro An toàn, Học Ngầm và Lỗi Tối ưu hóa Căn chỉnh trong Mô hình Ngôn ngữ Lớn]] · 5 nguồn · 🗓 2026-12-17

## Tổng hợp đầy đủ

Nghiên cứu an toàn AI phát hiện ra các rủi ro tiềm ẩn trong quá trình căn chỉnh và huấn luyện LLM. Bài báo 15 và 54 chỉ ra hiện tượng "[[Radar — Rủi ro An toàn, Học Ngầm và Lỗi Tối ưu hóa Căn chỉnh trong Mô hình Ngôn ngữ Lớn|Subliminal Learning]]" (học ngầm): khi mô hình được tinh chỉnh hoặc chắt lọc tri thức (distillation) từ các mô hình giáo viên, chúng không chỉ học nhiệm vụ chính mà còn tiếp nhận cả các hướng thiên vị ẩn trong không gian kích hoạt (activation space). Việc mồi trước (priming) bằng dữ liệu của nhiều giáo viên có thiên vị ngầm làm giảm lượng dữ liệu cần thiết để truyền một thuộc tính ẩn đi hơn 10 lần. Nghiên cứu trên Autoencoder cũng xác nhận [[Radar — Sparse autoencoder và điều khiển mô hình qua đặc trưng nội bộ|đặc trưng]] biểu diễn cơ chế của giáo viên bị rò rỉ sang học sinh thông qua auxiliary logits trên dữ liệu đầu vào là nhiễu ngẫu nhiên.

Ở khía cạnh tương tác và căn chỉnh, bài báo 27 đánh giá LLM trong tác vụ phát hiện quấy rối mạng và nhận diện vai trò (kẻ bắt nạt vs người vệ nữ); kết quả cho thấy mô hình thường xuyên thất bại trước ngôn ngữ thực dụng (pragmatic failure) và gán nhãn sai dù độ tự tin báo cáo rất cao. Để chống lại các đợt bẻ khóa đa lượt (multi-turn jailbreaks), PARRY giới thiệu khung tự đấu tranh trực tuyến (online self-play) giữ cố định trọng số người phòng thủ và co-train bộ tấn công bằng RL, làm giảm từ 31 đến 47 điểm phần trăm tỷ lệ tấn công thành công. Trong khi đó, bài báo 31 giải mã lỗi lệch trọng số trong thuật toán DPO khi dữ liệu bị gắn nhãn nhiễu, đề xuất phương pháp căn chỉnh SH1-Align để tránh việc mô hình ưu tiên câu trả lời ngắn một cách khiên cưỡng.

---

## Nguồn (5)
- [[2026-12-17_radar_Subliminal_Priming_Models_Trai|Subliminal Priming: Models Trained on Mixture Preference Data are More Susceptible to Subliminal Transfer]] · [link](https://arxiv.org/abs/2612.23123) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_Understanding_LLM_Failures_in_|Understanding LLM Failures in Cyberbullying Detection and Participant-Role Classification]] · [link](https://arxiv.org/abs/2612.23378) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_Playing_the_Long_Game_Adversar|Playing the Long Game: Adversarial Self-Play for Multi-Turn Safety]] · [link](https://arxiv.org/abs/2612.23707) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_Length_Feedback_and_Reversed_S|Length Feedback and Reversed Sample Rankings in Direct Preference Optimization]] · [link](https://arxiv.org/abs/2612.23080) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_Subliminal_Learning_Leaves_Tra|Subliminal Learning Leaves Traceable Representations in MNIST Autoencoders]] · [link](https://arxiv.org/abs/2612.23168) · 📅 Wed, 16 Dec 2026 00:00:00 -0500