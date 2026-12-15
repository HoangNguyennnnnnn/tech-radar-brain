---
type: note
tags: [type/radar, domain/tech, radar-kind/vấn-đề, radar-detail]
updated: 2026-12-15
status: draft
source_count: 1
---

# Rủi ro đầu độc dữ liệu ưu tiên gián tiếp — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Rủi ro đầu độc dữ liệu ưu tiên gián tiếp]] · 1 nguồn · 🗓 2026-12-15

## Tổng hợp đầy đủ

Nghiên cứu phát hiện một phương thức tấn công đầu độc dữ liệu RLHF cực kỳ tinh vi. Kẻ tấn công không cần đóng góp các dữ liệu xấu trực diện (như khen ngợi câu trả lời bày cách làm bom). Thay vào đó, chúng đóng góp các cặp so sánh ưu tiên hoàn toàn bình thường ở các chủ đề khác nhưng có tính chất thao túng điểm Borda count tổng thể. Kết quả là mô hình thưởng bị lệch hướng, hạ thấp giá trị của các phản hồi từ chối an toàn và khiến mô hình cuối cùng trở nên dễ bị khai thác hơn.

---

## Nguồn (1)
- [[2026-12-15_radar_Poisoning_Preference_Learning_|Poisoning Preference Learning through Indirect Behavioral Comparisons]] · [link](https://arxiv.org/abs/2612.17720) · 📅 Mon, 14 Dec 2026 00:00:00 -0500
