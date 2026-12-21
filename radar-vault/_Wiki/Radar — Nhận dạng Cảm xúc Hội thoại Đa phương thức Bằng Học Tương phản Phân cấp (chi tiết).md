---
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-18
---

# Nhận dạng Cảm xúc Hội thoại Đa phương thức Bằng Học Tương phản Phân cấp — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Nhận dạng Cảm xúc Hội thoại Đa phương thức Bằng Học Tương phản Phân cấp]] · 1 nguồn · 🗓 2026-12-18

## Tổng hợp đầy đủ

Nhận dạng cảm xúc trong hội thoại đòi hỏi suy luận các trạng thái ẩn không rõ ràng. Bài báo nghiên cứu vai trò của các dấu hiệu hình ảnh ([[Radar — Nhận dạng Cảm xúc Hội thoại Đa phương thức Bằng Học Tương phản Phân cấp|Action Units]] trên mặt) và âm thanh (prosody) khi văn bản thô đã được LLM bổ sung ngữ cảnh lịch sử và diễn giải. 
Nghiên cứu đề xuất khung **ProCL (Prototype-guided Contrastive Learning)** thuộc tiếp cận phân biệt. ProCL sử dụng embedding từ Qwen3 kết hợp với kỹ thuật học tương phản có giám sát và xác định các nguyên mẫu (prototypes) cảm xúc qua HDBSCAN. Thử nghiệm trên hai tập dữ liệu chuẩn IEMOCAP và MELD chỉ ra rằng: việc chuyển đổi các dấu hiệu hình ảnh/âm thanh thành mô tả ký hiệu giúp tăng hiệu quả nhận diện, nhưng cách thức tác động khác nhau giữa mô hình sinh và mô hình phân biệt. ProCL chứng minh tính hiệu quả vượt trội về tài nguyên khi đạt kết quả SOTA nhưng chỉ cần huấn luyện một lượng nhỏ tham số.

---

## Nguồn (1)
- [[2026-12-18_radar_Generative_vs_Embedding-Based_|Generative vs. Embedding-Based Emotion Recognition in Dialogue: The Role of Symbolic Multimodal Cues]] · [link](https://arxiv.org/abs/2612.25920) · 📅 Thu, 17 Dec 2026 00:00:00 -0500