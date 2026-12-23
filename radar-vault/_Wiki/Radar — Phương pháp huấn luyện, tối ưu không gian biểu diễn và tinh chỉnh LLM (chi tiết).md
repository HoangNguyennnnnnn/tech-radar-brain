---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-12-23
status: draft
source_count: 6
---

# Phương pháp huấn luyện, tối ưu không gian biểu diễn và tinh chỉnh LLM — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Phương pháp huấn luyện, tối ưu không gian biểu diễn và tinh chỉnh LLM]] · 6 nguồn · 🗓 2026-12-23

## Tổng hợp đầy đủ

Các phát hiện mới về bản chất không gian biểu diễn, thứ tự dữ liệu và kỹ thuật tinh chỉnh mô hình ngôn ngữ:
- **Khởi tạo chưng cất & Bảo vệ tham số (Bài 35, 41):** Thử nghiệm OPSD cho thấy học sinh hoặc giáo viên mạnh hơn không đồng nghĩa với kết quả chưng cất tốt hơn. LD-SFT chuẩn bị điểm khởi đầu tối ưu bằng cách tập trung vào các token dễ học. Trong khi đó, khảo sát toàn diện về PEFT cảnh báo việc liên tục thêm các hướng bảo vệ không gian con (để tránh quên tri thức cũ hoặc giữ an toàn) sẽ làm tích tụ chi phí, khiến mô hình mất dần khả năng tiếp thu tác vụ mới.
- **Hình học ngôn ngữ & Cấu trúc dữ liệu (Bài 45, 47, 43, 59):** Nghiên cứu 47 chỉ ra hình học của văn bản thay đổi theo quy mô: từ Edit distance $\rightarrow$ Spherical $\rightarrow$ Hyperbolic khi mở rộng từ ký tự đến các mạng tài liệu lớn (như liên kết Wikipedia hay cây RST). Nghiên cứu 43 xác nhận giả thuyết Platonic Representation giữa ngôn ngữ tự nhiên và hệ thống chứng minh Lean, cho thấy mô hình phụ thuộc nhiều vào tên hằng số hơn là cấu trúc logic. Bài 45 khuyến nghị thêm đuôi dữ liệu xáo trộn (shuffled tail) vào cuối quá trình tiền huấn luyện theo khối để xóa bỏ hiện tượng quên domain cũ. Cuối cùng, Bài 59 giải quyết hạn chế của các chỉ số đo độ tương đồng ngữ nghĩa bằng cách gắn thêm xác suất mâu thuẫn từ polarity head, loại bỏ triệt để các câu mang ý nghĩa đối lập bị tính điểm cao sai lệch.

---

## Nguồn (6)
- [[2026-12-23_radar_Stronger_Yet_Not_Better_Demyst|Stronger, Yet Not Better: Demystifying Self-Distillation Initialization]] · [link](https://arxiv.org/abs/2612.31820) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-23_radar_What_to_Protect_and_How_A_Unif|What to Protect, and How: A Unified View of Subspace Protection in Parameter-Efficient Adaptation of Language Models]] · [link](https://arxiv.org/abs/2612.31557) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-23_radar_The_Effect_of_Data_Ordering_on|The Effect of Data Ordering on Encoder Pre-Training]] · [link](https://arxiv.org/abs/2612.31812) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-23_radar_What_Formal_and_Natural-Langua|What Formal and Natural-Language Representations of Mathematics Share: A Lean-Verified Analysis through the Lens of the Platonic Representation Hypothesis]] · [link](https://arxiv.org/abs/2612.31683) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-23_radar_Scale-Dependent_Geometry_of_La|Scale-Dependent Geometry of Language: From String Metrics to Spherical Similarity and Hyperbolic Macro-Structure]] · [link](https://arxiv.org/abs/2612.32580) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-23_radar_Unrelated_Is_Not_Opposed_A_Sig|Unrelated Is Not Opposed: A Signed Scale for Meaning Preservation]] · [link](https://arxiv.org/abs/2612.31726) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
