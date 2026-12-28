---
source_count: 2
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-27
---

# Hạn chế suy luận và tính thiếu gắn kết hành động của mô hình VLA — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Hạn chế suy luận và tính thiếu gắn kết hành động của mô hình VLA]] · 2 nguồn · 🗓 2026-12-27

## Tổng hợp đầy đủ

Mặc dù đạt tỷ lệ thành công gần 100% trên benchmark LIBERO, mô hình VLA [[Radar — Hạn chế suy luận và tính thiếu gắn kết hành động của mô hình VLA|$\pi_{0.5}$]] bộc lộ điểm yếu lớn khi môi trường thay đổi. Qua 24 thử nghiệm mô phỏng, nghiên cứu chứng minh mô hình không thực sự tổng quát hóa vượt ra ngoài tập nhiệm vụ đã huấn luyện; nó chỉ dùng thị giác hoặc câu lệnh để chọn lại một nhiệm vụ cũ và hiếm khi điều chỉnh lại lựa chọn khi chỉ thị thay đổi giữa chừng.

Đối với mô hình VLA lái xe tự hành, phân tích cho thấy các token suy luận chứa thông tin thực tế nhưng bị mô hình "ngó lơ" khi tạo quỹ đạo di chuyển. Do hầu hết các kịch bản lái xe chỉ là đi thẳng, mô hình học tắt để ra quyết định mà không đọc token suy luận. Khi gặp kịch bản out-of-distribution (OOD), mô hình tiếp tục bỏ qua suy luận hoặc sinh ra suy luận ảo giác. Phương pháp Reasoning Enforcement (REnF) được đề xuất để cưỡng chế ảnh hưởng của token suy luận vào quá trình lấy mẫu quỹ đạo, kết hợp với bộ chấm điểm VLATS huấn luyện trên [[Radar — Hạn chế suy luận và tính thiếu gắn kết hành động của mô hình VLA|NavSIM]] để lọc bỏ các quỹ đạo xuất phát từ suy luận sai lệch.

---

## Nguồn (2)
- [[2026-12-23_radar_Instruction_Following_or_Behav|Instruction Following or Behavior Selection? An Empirical Study of $\pi_{0.5}$ on LIBERO]] · [link](https://arxiv.org/abs/2612.32277) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-23_radar_Does_Reasoning_Autonomously_Dr|Does Reasoning Autonomously Drive? Enforcing Reasoning In VLAs with REnF]] · [link](https://arxiv.org/abs/2612.31971) · 📅 Tue, 22 Dec 2026 00:00:00 -0500