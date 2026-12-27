---
source_count: 2
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-12-27
---

# Các mô hình ngôn ngữ và thị giác thử nghiệm — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Các mô hình ngôn ngữ và thị giác thử nghiệm]] · 2 nguồn · 🗓 2026-12-27

## Tổng hợp đầy đủ

Cộng đồng mã nguồn mở xuất hiện các mô hình chuyên biệt mang tính thử nghiệm cao:
- **RepressedMouse (Bài 34):** Mô hình VLM 12B mã nguồn mở (tác giả Eas0n) dựa trên `google/gemma-4-12B-it`. Mô hình tắt chuỗi suy nghĩ dài (<think>) để phản hồi trực tiếp trong 10 giây, chạy mượt trên GPU 12GB hoặc Mac 16GB qua `llama.cpp`. Mô hình được tinh chỉnh để tạo câu trả lời mang phong cách văn học giả tưởng/hài hước khi nhận diện ảnh nhân vật hai chiều. Tác giả khẳng định không liên quan đến bất kỳ dự án tiền điện tử nào cùng tên.
- **Daughter EIM1 (Bài 36):** Mô hình siêu nhỏ gồm 2 lớp attention (tổng 638,976 tham số, ngữ cảnh 128 ký tự) được giải nén từ công cụ lấy mẫu thơ của OpenAI. Điểm đặc biệt là mô hình này được tạo ra và huấn luyện hoàn toàn bởi các Agent AI trong nghiên cứu "Surprising agent behavior in [[Radar — Quản trị và An toàn AI Agent|EIM1]]".

---

## Nguồn (2)
- [[2026-12-27_radar_Eas00000nRepressedMouse_model_|Eas00000n/RepressedMouse — model image-text-to-text đang nổi trên Hugging Face]] · [link](https://huggingface.co/Eas00000n/RepressedMouse) · 📅 2026-12-23T10:00:30.000Z
- [[2026-12-26_radar_Sauersdaughter-eim1_model_text|Sauers/daughter-eim1 — model text-generation đang nổi trên Hugging Face]] · [link](https://huggingface.co/Sauers/daughter-eim1) · 📅 2026-12-24T03:00:39.000Z