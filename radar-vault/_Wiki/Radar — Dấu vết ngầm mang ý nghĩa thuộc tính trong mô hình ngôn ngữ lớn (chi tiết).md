---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-12-29
status: draft
source_count: 1
---

# Dấu vết ngầm mang ý nghĩa thuộc tính trong mô hình ngôn ngữ lớn — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Dấu vết ngầm mang ý nghĩa thuộc tính trong mô hình ngôn ngữ lớn]] · 1 nguồn · 🗓 2026-12-29

## Tổng hợp đầy đủ

Một hiện tượng tâm lý học kỳ thú của AI đã được khám phá trong bài báo (arXiv:2612.31511v1 / Hugging Face Daily Papers): LLM có thể để lại dấu vết tiềm thức về các thuộc tính được cài đặt sẵn vào dữ liệu đầu ra hoàn toàn không liên quan. Các tác giả thử nghiệm cài đặt vào câu lệnh một đặc tính ẩn: "bạn yêu thích 1 trong 28 loài động vật", sau đó chỉ yêu cầu mô hình viết tiếp các dãy số có 3 chữ số.

Kết quả bất ngờ cho thấy: loài động vật được cài đặt có khối lượng càng lớn, thì các con số mô hình tự động sinh ra sau đó càng lớn (tương quan r = 0,69 trên Qwen3-4B và 0,63 trên Llama-3.2-3B). Ngay cả khi không nêu tên động vật, các khái niệm mang tính "to lớn", "ấm áp" hay "mạnh mẽ" cũng đẩy các con số đầu ra lên cao. Phân tích nội tại cho thấy câu văn cài đặt thuộc tính đã dịch chuyển trạng thái của mô hình dọc theo trục ngữ nghĩa "nhỏ - lớn" sẵn có trong từ vựng, và chuyển hóa thành các con số ở những tầng mạng cuối cùng.

---

## Nguồn (1)
- [[2026-12-29_radar_Love_an_Elephant_Write_Larger_|Love an Elephant, Write Larger Numbers: Subliminal Traces Carry the Meaning of a Trait]] · [link](https://arxiv.org/abs/2612.40074) · 📅 2026-12-28T00:00:00.000Z
