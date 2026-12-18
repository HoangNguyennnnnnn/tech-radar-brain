---
source_count: 2
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-17
---

# Các giải pháp bảo vệ LLM trước nguy cơ chắt lọc dữ liệu và đầu độc dữ liệu — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Các giải pháp bảo vệ LLM trước nguy cơ chắt lọc dữ liệu và đầu độc dữ liệu]] · 2 nguồn · 🗓 2026-12-17

## Tổng hợp đầy đủ

Hai nghiên cứu mới đưa ra các cơ chế phòng thủ chuyên sâu cho các mô hình ngôn ngữ lớn:

1. **Phòng chống chắt lọc mô hình trái phép (Bài 18)**: Kỹ thuật [[Radar — Đại số Post-Training- Trộn mô hình và chắt lọc kiến thức trên LLM|On-Policy Distillation]] (OPD) cho phép các [[Radar — Ứng dụng LLM theo ngành — IoT, nhà thông minh, logistics, công nghiệp|mô hình nhỏ]] (học sinh) bắt chước chính xác hành vi của mô hình lớn (giáo viên). Nghiên cứu đề xuất phương pháp SASR (Selective Asymmetric Supervision Reshaping). SASR phát hiện các vị trí mà học sinh và giáo viên lệch nhau nhiều nhất để điều chỉnh phân phối xác suất đầu ra exposed cho học sinh, đồng thời chiếu ràng buộc để giữ nguyên câu trả lời gốc của giáo viên. Kết quả thử nghiệm cho thấy SASR chặn đứng khả năng học lén của mô hình học sinh, giảm hiệu suất sao chép rõ rệt so với các giải pháp phòng thủ trước đây.

2. **Chống đầu độc dữ liệu tiền huấn luyện (Bài 19)**: Dữ liệu thu thập từ web dễ bị kẻ xấu cài cắm mã độc (poisoning trigger) vốn sẽ tồn tại qua cả giai đoạn alignment. Phương pháp SCoRe (Source-Conditioned Recovery) giải quyết bằng cách đánh nhãn nguồn cho tài liệu pre-training (phân biệt nguồn tin cậy và nguồn kém chất lượng), đồng thời bổ sung một lượng nhỏ dữ liệu QA chứa "recovery token" trước câu trả lời đúng. Khi suy luận, chỉ cần cung cấp nhãn nguồn tin cậy và kích hoạt recovery token, mô hình sẽ tự động vô hiệu hóa các hành vi độc hại đã bị cài cắm mà không cần tốn chi phí lọc lại toàn bộ tập dữ liệu web.

---

## Nguồn (2)
- [[2026-12-17_radar_Same_Answer_Different_Lesson_D|Same Answer, Different Lesson: Defending On-Policy Distillation via Signal Decoupling]] · [link](https://arxiv.org/abs/2612.23878) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_SCoRe_Defending_LLM_Pre-Traini|SCoRe: Defending LLM Pre-Training Against Data Poisoning With Source-Conditioned Recovery]] · [link](https://arxiv.org/abs/2612.23293) · 📅 Wed, 16 Dec 2026 00:00:00 -0500