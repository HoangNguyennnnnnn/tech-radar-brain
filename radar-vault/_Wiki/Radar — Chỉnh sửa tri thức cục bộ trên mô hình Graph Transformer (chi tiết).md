---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-12-12
status: draft
source_count: 1
---

# Chỉnh sửa tri thức cục bộ trên mô hình Graph Transformer — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Chỉnh sửa tri thức cục bộ trên mô hình Graph Transformer]] · 1 nguồn · 🗓 2026-12-12

## Tổng hợp đầy đủ

Việc cập nhật các tri thức sai lệch hoặc lỗi thời trong mô hình Graph Transformer thường đòi hỏi phải huấn luyện lại từ đầu rất tốn kém. Nghiên cứu này mang kỹ thuật "chỉnh sửa tri thức Phẫu thuật" (knowledge editing) từ LLM sang miền dữ liệu đồ thị phi Euclidean. Tác giả dùng phân tích nhân quả để tìm ra chính xác vị trí lưu trữ bộ nhớ trong các tầng Graph Transformer, sau đó chỉ can thiệp chỉnh sửa trọng số ở vùng cục bộ đó thông qua ánh xạ Key-Value. Phương pháp này cập nhật tri thức mới chính xác mà không làm hỏng các tri thức cũ đã học trên đồ thị.

---

## Nguồn (1)
- [[2026-12-10_radar_Locating_and_Editing_Factual_A|Locating and Editing Factual Associations in Graph Transformers]] · [link](https://arxiv.org/abs/2612.14774) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
