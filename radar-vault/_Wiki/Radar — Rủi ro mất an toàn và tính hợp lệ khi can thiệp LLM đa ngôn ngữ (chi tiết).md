---
type: note
tags: [type/radar, domain/tech, radar-kind/vấn-đề, radar-detail]
updated: 2026-12-27
status: draft
source_count: 1
---

# Rủi ro mất an toàn và tính hợp lệ khi can thiệp LLM đa ngôn ngữ — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Rủi ro mất an toàn và tính hợp lệ khi can thiệp LLM đa ngôn ngữ]] · 1 nguồn · 🗓 2026-12-27

## Tổng hợp đầy đủ

Nghiên cứu chỉ ra rằng các biện pháp can thiệp an toàn thường tập trung vào tiếng Anh và khi mở rộng ra đa ngôn ngữ, chúng gây ra tác dụng phụ: mô hình trả lời bằng sai ngôn ngữ được yêu cầu hoặc sinh nội dung vô nghĩa nhưng vẫn được chấm "an toàn". Nghiên cứu đề xuất giao thức kiểm toán cặp (paired evaluation protocol) bắt buộc phản hồi phải thỏa mãn đồng thời: dễ hiểu, đúng ngữ cảnh, đúng ngôn ngữ yêu cầu và nằm dưới ngưỡng gây hại. Kết quả kiểm toán AdaSteer cho thấy điểm an toàn thuần túy tăng nhưng trải nghiệm thực tế bị hỏng do vi phạm ngôn ngữ đầu ra.

---

## Nguồn (1)
- [[2026-12-23_radar_Beyond_Safety_Scores_Safety_Ga|Beyond Safety Scores: Safety Gains Can Hide Language and Validity Losses]] · [link](https://arxiv.org/abs/2612.32717) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
