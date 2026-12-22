---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-summary
aliases:
- LLM Action Gate
- Correlated Failure
- AI Agent Safety
- Decision Making
- Action Approval
updated: '2026-12-22'
status: draft
source_count: 1
---

# Rủi ro từ giải thích của AI Agent đối với cổng kiểm duyệt (Action Gate)

> ⚠️ Vấn đề · 1 nguồn · 🗓 🆕 Mới 2026-12-22

## Vấn đề

- Cung cấp lời giải thích của AI Agent cho cổng kiểm duyệt (LLM Gate) có thể tạo ra lỗi tương quan (correlated failure), khiến cổng kiểm duyệt bị thuyết phục và phê duyệt các hành động sai lầm. · 🗓 2026-12-22
- Ở cấu hình chi phí thấp, việc đính kèm giải thích làm tăng số lượt bỏ lỡ (misses) từ 4 lên 14/155 trường hợp, chủ yếu do mô hình đưa ra các câu hỏi làm rõ không cần thiết khi dữ liệu bị mơ hồ. · 🗓 2026-12-22
- Cảnh báo không tin tưởng (distrust warning) không giảm thiểu lỗi một cách đáng tin cậy; việc chạy lại cùng một đầu vào có thể làm đảo ngược tới 5.7% phán quyết của cổng kiểm duyệt. · 🗓 2026-12-22

## Điểm chính

- Thử nghiệm trên 600 quyết định vận hành tổng hợp (445 đúng, 155 sai) để kiểm tra xem cổng LLM thứ hai có nên đọc lời giải thích của Agent hay không.
- Cả hai cấu hình cổng kiểm duyệt được thử nghiệm đều chặn thành công 100% (28/28) các yêu cầu phê duyệt sai nghiêm trọng.
- Việc cho hiển thị giải thích không làm tăng lỗi bỏ sót ở cấu hình xác nhận chính (A), nhưng làm tăng các câu hỏi làm rõ không cần thiết ở cấu hình khám phá (B).
- Các lỗi bỏ sót tập trung hoàn toàn vào các trường hợp dữ liệu chứa ô thông tin mơ hồ.
- Kết quả gợi ý quy tắc thiết kế: không nhất thiết phải chặn giải thích ở các hệ thống lớn, nhưng cần cẩn trọng với hiện tượng không ổn định phán quyết (lên tới 5.7%) khi chạy lại.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Rủi ro từ giải thích của AI Agent đối với cổng kiểm duyệt (Action Gate) (chi tiết)|Rủi ro từ giải thích của AI Agent đối với cổng kiểm duyệt (Action Gate) — chi tiết]]

## Nguồn (1)
- [[2026-12-22_radar_Should_the_Gate_Read_the_Agent|Should the Gate Read the Agent's Explanation? A Pre-Registered Test of Correlated Failure in LLM Action Gates]] · [link](https://arxiv.org/abs/2612.29776) · 📅 Mon, 21 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Rủi ro an toàn và độ nhạy của AI Agent trong tư vấn đầu tư tài chính]]
- [[Radar — Khung DuoGate kiểm soát hành động và ngữ cảnh cho AI Agent (chi tiết)]]
- [[Radar — Lỗi Nhận thức và Sự Cố Đáng Tin Cậy của AI Agent]]