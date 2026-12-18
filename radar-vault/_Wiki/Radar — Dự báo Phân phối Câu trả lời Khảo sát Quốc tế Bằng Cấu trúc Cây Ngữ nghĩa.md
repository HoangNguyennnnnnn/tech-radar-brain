---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- SemC2F
- Survey Response Prediction
- World Values Survey
- Hierarchical Semantics
- LoRA
updated: '2026-12-18'
status: draft
source_count: 1
---

# Dự báo Phân phối Câu trả lời Khảo sát Quốc tế Bằng Cấu trúc Cây Ngữ nghĩa

> 🔬 Nghiên cứu · 1 nguồn · 🗓 🆕 Mới 2026-12-18

## Điểm chính

- Khung SemC2F tận dụng cấu trúc ngữ nghĩa phân cấp của các phương án lựa chọn để mô phỏng phân phối câu trả lời khảo sát giá trị xã hội toàn cầu.
- Quy trình tối ưu hóa 2 giai đoạn: học ngữ nghĩa cấp cao (coarse stage) trước, sau đó học sự khác biệt chi tiết trong từng nhóm (fine stage).
- Cải thiện từ 3% đến 10% chỉ số 1-JSD và giảm từ 2% đến 20% khoảng cách EMD so với các phương pháp gợi ý (prompting) thông thường trên dữ liệu World Values Survey Wave 7 (63 quốc gia).
- Mô hình huấn luyện kết hợp toàn bộ tham số với LoRA mang lại sự cân bằng tốt nhất giữa chi phí tính toán và độ chính xác phân phối.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Dự báo Phân phối Câu trả lời Khảo sát Quốc tế Bằng Cấu trúc Cây Ngữ nghĩa (chi tiết)|Dự báo Phân phối Câu trả lời Khảo sát Quốc tế Bằng Cấu trúc Cây Ngữ nghĩa — chi tiết]]

## Nguồn (1)
- [[2026-12-18_radar_Hierarchical_Semantic_Distribu|Hierarchical Semantic Distribution Adaptation for Cross-National Survey Response Prediction]] · [link](https://arxiv.org/abs/2612.26457) · 📅 Thu, 17 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Cấu trúc không gian vector dựa trên khung ngữ nghĩa (Semantic Frames)]]