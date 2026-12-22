---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-summary
aliases:
- Clinical Triage
- Paraphrase Inconsistency
- Representational Geometry
- Open-Weight LLMs
- Safety Risks
updated: '2026-12-22'
status: draft
source_count: 1
---

# Sự Bất ổn Phân loại Theo Dạng Diễn đạt Trong Phân luồng Y tế Bằng LLM

> ⚠️ Vấn đề · 1 nguồn · 🗓 🆕 Mới 2026-12-18

## Vấn đề

- Các LLM đưa ra kết quả phân loại phân luồng y tế không nhất quán khi cùng một ca bệnh được viết lại bằng các dạng diễn đạt đồng nghĩa (paraphrases). · 🗓 2026-12-18
- Các trường hợp diễn đạt không nhất quán nằm ở vị trí rất gần ranh giới phân lớp (class boundary) trong không gian đại diện của mô hình, khiến nhãn bị lật liên tục ở những lớp xử lý cuối cùng. · 🗓 2026-12-18
- Rủi ro an toàn nghiêm trọng khi ứng dụng lâm sàng: mô hình có thể thay đổi mức độ cấp cứu của bệnh nhân chỉ vì sự thay đổi nhỏ trong cách dùng từ của bác sĩ hoặc bệnh nhân. · 🗓 2026-12-18

## Điểm chính

- Thử nghiệm 13 dạng diễn đạt đồng nghĩa trên các ca phân luồng lâm sàng sử dụng 4 mô hình LLM trọng số mở.
- Ở các ca bệnh nhất quán, nhãn dự đoán được ổn định từ rất sớm trước các tầng mạng cuối cùng.
- Ở các ca không nhất quán, đại diện hình học tiếp tục biến động ở các tầng cuối ngay cả khi câu diễn đạt đó trùng với nhãn đa số.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Sự Bất ổn Phân loại Theo Dạng Diễn đạt Trong Phân luồng Y tế Bằng LLM (chi tiết)|Sự Bất ổn Phân loại Theo Dạng Diễn đạt Trong Phân luồng Y tế Bằng LLM — chi tiết]]

## Nguồn (1)
- [[2026-12-18_radar_Characterizing_Paraphrase_Inco|Characterizing Paraphrase Inconsistency through Representational Geometry in LLM-Based Clinical Triage]] · [link](https://arxiv.org/abs/2612.27016) · 📅 Thu, 17 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Lỗ hổng an toàn mô hình do nghẽn định tuyến trong các đầu chú ý (Attention]]
- [[Radar — Ứng dụng Mô hình Ngôn ngữ và Đánh giá AI trong Y tế]]
- [[Radar — Đánh giá Độ tin cậy và Sự Căn chỉnh của Mô hình LLM]]
- [[Radar — Khung Hiệu chỉnh Độ Tin cậy C2Align Cho LLM Agent Trong Dự đoán Lâm sàng]]
- [[Radar — Agent và LLM y khoa — hỏi đáp, kỹ năng, an toàn và kiểm toán]]