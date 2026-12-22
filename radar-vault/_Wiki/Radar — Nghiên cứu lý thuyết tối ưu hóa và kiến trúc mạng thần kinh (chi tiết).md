---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
updated: '2026-12-22'
status: draft
source_count: 6
---

# Nghiên cứu lý thuyết tối ưu hóa và kiến trúc mạng thần kinh — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Nghiên cứu lý thuyết tối ưu hóa và kiến trúc mạng thần kinh]] · 6 nguồn · 🗓 2026-12-07

## Tổng hợp đầy đủ

Các nghiên cứu lý thuyết AI tập trung làm rõ khả năng tính toán và cơ chế nội tại của mô hình:
- **Mạng 1-Lipschitz** (Bài 31): Xây dựng điều kiện đủ cho tính xấp xỉ vạn năng của mạng thần kinh giới hạn Lipschitz vector, áp dụng cho ResNet không co giãn và GroupSort.
- **Ngôn ngữ hình thức** (Bài 34): Đánh giá chính xác sức mạnh tính toán của mạng thần kinh như một máy nhận dạng chuỗi nhị phân, cho thấy kiến trúc RNN/LSTM đạt hiệu quả cao hơn Transformer trong một số ngôn ngữ thuộc phân cấp Chomsky.
- **Tool Calling Steering** (Bài 36): Trích xuất "tool vector" từ các trạng thái ẩn (hidden states) ở các lớp giữa của LLM. Việc thay đổi hướng vector này giúp can thiệp đúng công cụ mục tiêu với tỷ lệ thành công 56-78%.
- **Teacher Forcing** (Bài 38): Phân tích nhiễu tuyến tính chứng minh các biến thể Teacher Forcing đóng vai trò như bộ điều tiết (regularizer) dạng bình phương phạt lỗi dự đoán cục bộ.
- **Nambu-Poisson Dynamics** (Bài 39): Giới thiệu kiến trúc mạng bảo tồn cấu trúc hình học Nambu-Poisson cho các hệ vật lý bảo toàn có nhiều tích phân đầu tiên.
- **Sequential Stopping** (Bài 43): Ứng dụng lý thuyết kiểm định nối tiếp (Ville's inequality) giúp xác định điểm dừng tối ưu trong suy luận chuỗi dài của LLM.

---

## Nguồn (6)
- [[2026-12-04_radar_Universal_Approximation_by_1-L|Universal Approximation by 1-Lipschitz Networks: The Vector-Valued Case]] · [link](https://arxiv.org/abs/2612.03560) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_Training_Neural_Networks_as_Re|Training Neural Networks as Recognizers of Formal Languages]] · [link](https://arxiv.org/abs/2411.07107) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_Tool_Calling_is_Linearly_Reada|Tool Calling is Linearly Readable and Steerable in Language Models]] · [link](https://arxiv.org/abs/2605.07990) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_Teacher_Forcing_Variants_as_Im|Teacher Forcing Variants as Implicit Regularizers: A Perturbation Analysis with Application to Opportunistic Teacher Forcing]] · [link](https://arxiv.org/abs/2612.03785) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_Structure_Preserving_Neural_Ne|Structure Preserving Neural Networks for Nambu-Poisson Dynamics]] · [link](https://arxiv.org/abs/2612.03527) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_Sequential_Stopping_Rules_for_|Sequential Stopping Rules for LLM Reasoning]] · [link](https://arxiv.org/abs/2612.04034) · 📅 Thu, 03 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Nghiên cứu cơ bản và Phương pháp luận]]