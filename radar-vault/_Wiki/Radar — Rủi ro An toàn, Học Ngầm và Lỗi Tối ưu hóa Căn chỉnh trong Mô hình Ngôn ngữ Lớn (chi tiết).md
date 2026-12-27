---
type: note
tags: [type/radar, domain/tech, radar-kind/vấn-đề, radar-detail]
updated: 2026-12-27
status: draft
source_count: 7
---

# Rủi ro An toàn, Học Ngầm và Lỗi Tối ưu hóa Căn chỉnh trong Mô hình Ngôn ngữ Lớn — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Rủi ro An toàn, Học Ngầm và Lỗi Tối ưu hóa Căn chỉnh trong Mô hình Ngôn ngữ Lớn]] · 7 nguồn · 🗓 2026-12-27

## Tổng hợp đầy đủ

Dưới đây là bản tổng hợp tin công nghệ đã được tích hợp đầy đủ thông tin cũ và mới theo dạng gạch đầu dòng gọn gàng, bảo lưu toàn bộ dữ liệu, tên riêng và liên kết nguồn:

* **Rủi ro An toàn, Học Ngầm (Subliminal Learning) và Rò rỉ Tri thức:**
  * Nghiên cứu an toàn AI phát hiện ra các rủi ro tiềm ẩn trong quá trình căn chỉnh và huấn luyện LLM.
  * Bài báo 15 và 54 chỉ ra hiện tượng "[[Radar — Rủi ro An toàn, Học Ngầm và Lỗi Tối ưu hóa Căn chỉnh trong Mô hình Ngôn ngữ Lớn|Subliminal Learning]]" (học ngầm): khi mô hình được tinh chỉnh hoặc chắt lọc tri thức (distillation) từ các mô hình giáo viên, chúng không chỉ học nhiệm vụ chính mà còn tiếp nhận cả các hướng thiên vị ẩn trong không gian kích hoạt (activation space).
  * Việc mồi trước (priming) bằng dữ liệu của nhiều giáo viên có thiên vị ngầm làm giảm lượng dữ liệu cần thiết để truyền một thuộc tính ẩn đi hơn 10 lần.
  * Nghiên cứu trên Autoencoder xác nhận [[Radar — Sparse autoencoder và điều khiển mô hình qua đặc trưng nội bộ|đặc trưng]] biểu diễn cơ chế của giáo viên bị rò rỉ sang học sinh thông qua auxiliary logits trên dữ liệu đầu vào là nhiễu ngẫu nhiên.

* **Tương tác, Phát hiện Quấy rỗi và Chống Bẻ khóa Đa lượt:**
  * Bài báo 27 đánh giá LLM trong tác vụ phát hiện quấy rối mạng và nhận diện vai trò (kẻ bắt nạt vs người vệ nữ); kết quả cho thấy mô hình thường xuyên thất bại trước ngôn ngữ thực dụng (pragmatic failure) và gán nhãn sai dù độ tự tin báo cáo rất cao.
  * Để chống lại các đợt bẻ khóa đa lượt (multi-turn jailbreaks), PARRY giới thiệu khung tự đấu tranh trực tuyến (online self-play) giữ cố định trọng số người phòng thủ và co-train bộ tấn công bằng RL, làm giảm từ 31 đến 47 điểm phần trăm tỷ lệ tấn công thành công.

* **Tối ưu hóa Căn chỉnh DPO và An toàn cho Mô hình Ngôn ngữ Lặp (Looped LLM):**
  * Bài báo 31 giải mã lỗi lệch trọng số trong thuật toán DPO khi dữ liệu bị gắn nhãn nhiễu, đề xuất phương pháp căn chỉnh SH1-Align để tránh việc mô hình ưu tiên câu trả lời ngắn một cách khiên cưỡng.
  * Bài báo 24 và Bài báo 31 đi sâu mổ xẻ rủi ro an toàn của mô hình ngôn ngữ lặp (Looped LLM - mô hình chia sẻ trọng số qua các bước lặp lại):
    * Giao thức DISA kiểm toán vết trạng thái ẩn qua các độ sâu lặp, phát hiện hướng gây hại xoay chuyển qua từng bước và việc ghép trạng thái có thể làm tăng tỷ lệ tấn công thành công (ASR) từ 24% lên 41%.
    * Việc giảm số bước lặp nhằm tiết kiệm chi phí tính toán làm mô hình bị "mất lớp bảo vệ an toàn".
    * Kỹ thuật LoopSafeDPO giải quyết triệt để vấn đề này bằng cách áp dụng DPO và bộ điều chế tại mỗi bước lặp, giúp từ chối toàn bộ 520 hành vi độc hại trong AdvBench ngay tại bước $d=1$.

## Nguồn (7)
- [[2026-12-23_radar_DISA_A_Depth-Indexed_Safety_Au|DISA: A Depth-Indexed Safety Audit for Looped Language Models]] · [link](https://arxiv.org/abs/2612.32176) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-23_radar_Depth-Shallow_Alignment_Diagno|Depth-Shallow Alignment: Diagnosing Safety Blind Spots in Recurrent-Depth Models]] · [link](https://arxiv.org/abs/2612.32260) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_Subliminal_Priming_Models_Trai|Subliminal Priming: Models Trained on Mixture Preference Data are More Susceptible to Subliminal Transfer]] · [link](https://arxiv.org/abs/2612.23123) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_Understanding_LLM_Failures_in_|Understanding LLM Failures in Cyberbullying Detection and Participant-Role Classification]] · [link](https://arxiv.org/abs/2612.23378) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_Playing_the_Long_Game_Adversar|Playing the Long Game: Adversarial Self-Play for Multi-Turn Safety]] · [link](https://arxiv.org/abs/2612.23707) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_Length_Feedback_and_Reversed_S|Length Feedback and Reversed Sample Rankings in Direct Preference Optimization]] · [link](https://arxiv.org/abs/2612.23080) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_Subliminal_Learning_Leaves_Tra|Subliminal Learning Leaves Traceable Representations in MNIST Autoencoders]] · [link](https://arxiv.org/abs/2612.23168) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
