---
source_count: 5
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-12
---

# Các nghiên cứu cải tiến kiến trúc và tối ưu hóa chi phí vận hành Transformer — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Các nghiên cứu cải tiến kiến trúc và tối ưu hóa chi phí vận hành Transformer]] · 5 nguồn · 🗓 2026-12-12

## Tổng hợp đầy đủ

Một chuỗi các nghiên cứu mới đang tập trung thay đổi các thành phần cốt lõi của [[Kiến trúc Transformer]] nhằm nâng cao hiệu suất và khả năng nén mô hình:
1. **Khắc phục lỗi định lượng (Bài 13)**: Nghiên cứu chỉ ra việc chuẩn hóa token độc lập loại bỏ thông tin biên độ (amplitude), tạo ra các điểm kích hoạt ngoại lai (activation outliers) làm sụp đổ các thuật toán định lượng INT8. Giải pháp "Amplitude Budget" giúp khống chế ngoại lai, cho phép mô hình chịu được định lượng INT8 trực tiếp mà không sụt giảm chất lượng.
2. **Thay thế QKV Attention (Bài 28)**: Mô hình "Comparison Machine" loại bỏ toàn bộ cơ chế Query-Key-Value truyền thống, thay bằng toán tử so sánh phản đối xứng duy nhất. Thiết kế này giúp bảo toàn tính bất biến dịch chuyển/quay, giảm độ lệch năng lượng trên hệ thống N-body/QM9 xuống hàng triệu lần so với Transformer chuẩn.
3. **Tăng tốc suy luận ngữ cảnh dài (Bài 20)**: Giải pháp HiDraft kết hợp bộ nhớ KV phân cấp cho phép các mô hình drafter cửa sổ trượt (sliding-window) truy xuất ngữ cảnh xa ở độ dài 256K token, giúp tăng tốc suy luận từ 45% đến 2.6 lần mà không cần huấn luyện lại.
4. **Nén mô hình Network of Theseus (Bài 35)**: MIT giới thiệu NoT, kỹ thuật hoán đổi từng lớp từ một mô hình hướng dẫn sang mô hình mục tiêu nhằm giữ nguyên biểu diễn nội tại. Phương pháp giúp mô hình nhỏ đạt hiệu năng tăng 22% so với việc thay thế lớp ngẫu nhiên.
5. **Đánh giá kiến trúc Bias-Free (Bài 18)**: Phân tích chứng minh các mô hình loại bỏ bias tuyến tính vẫn duy trì các véc-tơ kích hoạt chung để đáp ứng ngưỡng lệch, nhưng việc này gây ảnh hưởng đến phản ứng truy xuất tài liệu và làm lệch phân bổ định tuyến trong các lớp [[Radar — Hiện tượng Chết Chuyên gia Thầm lặng ở MoE Thưa và giải pháp LLAL|Sparse MoE]].

---

## Nguồn (5)
- [[2026-12-10_radar_Price_Dont_Erase_An_Amplitude_|Price, Don't Erase: An Amplitude Budget That Generalizes Per-Token Normalization]] · [link](https://arxiv.org/abs/2612.14305) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_Is_Bias-Free_Architecture_Real|Is Bias-Free Architecture Really Free?]] · [link](https://arxiv.org/abs/2612.14224) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_HiDraft_Long_Context_Speculati|HiDraft: Long Context Speculative Decoding with Hierarchical Drafter KV]] · [link](https://arxiv.org/abs/2612.14420) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_Replacing_QKV_with_a_Compariso|Replacing QKV with a Comparison Operator]] · [link](https://arxiv.org/abs/2612.14672) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_MIT_researchers_introduce_Netw|MIT researchers introduce Network of Theseus method to shrink deep-learning models]] · [link](https://digestai.news/story/mit-researchers-introduce-network-of-theseus-method-to-shrink-deep-lea?utm_source=rss) · 📅 Wed, 09 Dec 2026 05:00:00 GMT