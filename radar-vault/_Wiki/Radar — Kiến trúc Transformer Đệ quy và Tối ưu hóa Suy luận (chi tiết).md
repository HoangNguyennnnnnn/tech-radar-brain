---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2027-01-01
status: draft
source_count: 3
---

# Kiến trúc Transformer Đệ quy và Tối ưu hóa Suy luận — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Kiến trúc Transformer Đệ quy và Tối ưu hóa Suy luận]] · 3 nguồn · 🗓 2027-01-01

## Tổng hợp đầy đủ

Các nghiên cứu chuyên sâu về kiến trúc Transformer vòng lặp (Looped Transformers) mang lại cái nhìn mới về mối quan hệ giữa tham số và chi phí tính toán. Đánh giá trên 6 mô hình open-weight cho thấy bản thân việc buộc chung trọng số (weight-tying) không giúp thu ngắn chuỗi suy luận (CoT) hay tăng độ chính xác. Hiện tượng câu trả lời CoT ngắn hơn thực chất là tác động phụ của việc tăng quy mô tính toán trên mỗi token, giúp chuyển các chuỗi thử sai hỏng (vốn dài) thành đáp án đúng (ngắn hơn).

Dựa trên nguyên lý lặp, mô hình Dory2.0 4B kết hợp các lớp Gated DeltaProduct và attention. Bằng cách lặp lại khối tái diễn từ 1 đến 4 lần kết hợp kỹ thuật Depth Distillation, mô hình nâng điểm trung bình từ 43.3 lên 58.6, đồng thời cắt giảm 44% độ dài đầu ra. Để tối ưu hạ tầng phục vụ (serving), MambaMolt ứng dụng kỹ thuật cập nhật SVD bậc thấp (Low-Rank Incremental SVD) trên trạng thái tái diễn của mô hình lai Mamba-2 và Qwen3.5. Phương pháp này chỉ tốn 1.3-2.0 bit hiệu dụng cho mỗi phần tử trạng thái, tăng gấp 2.59 lần thông lượng đỉnh mà vẫn giữ độ chính xác suy luận gần như nguyên vẹn.

---

## Nguồn (3)
- [[2027-01-01_radar_Does_Looping_Really_Reduce_Cha|Does Looping Really Reduce Chain-of-Thought Length in Reasoning LLMs?]] · [link](https://arxiv.org/abs/2612.45939) · 📅 2026-12-31T00:00:00.000Z
- [[2027-01-01_radar_Dory20_4B_A_Looped_Language_Mo|Dory2.0 4B: A Looped Language Model That Teaches Itself]] · [link](https://arxiv.org/abs/2612.47240) · 📅 2026-12-31T00:00:00.000Z
- [[2027-01-01_radar_MambaMolt_Low-Rank_Recurrent_S|MambaMolt: Low-Rank Recurrent State Truncation with Iterative SVD Update for Memory-Efficient Hybrid Mamba Inference]] · [link](https://arxiv.org/abs/2612.48579) · 📅 Thu, 31 Dec 2026 00:00:00 -0500
