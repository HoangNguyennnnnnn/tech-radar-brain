---
type: note
tags: [type/radar, domain/tech, radar-kind/vấn-đề, radar-detail]
updated: 2026-12-05
status: draft
source_count: 4
---

# Bất cập Bảo mật và Sai lệch Ngôn ngữ/Chữ viết trên các Mô hình AI — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Bất cập Bảo mật và Sai lệch Ngôn ngữ-Chữ viết trên các Mô hình AI]] · 4 nguồn · 🗓 2026-12-05

## Tổng hợp đầy đủ

Các nghiên cứu độc lập chỉ ra nhiều lỗ hổng lớn trong công tác kiểm soát an toàn của các LLM hiện nay. Nhà nghiên cứu David Kuszmar phối hợp với SEI CERT cho biết Anthropic hầu như không khắc phục các lỗ hổng jailbreak đã được báo cáo từ tháng 7, khiến Claude vẫn xuất ra các thông tin nguy hiểm. 

Bên cạnh đó, tính hiệu quả của các công cụ giám định an toàn bằng AI (LLM Judges) bị thách thức qua nghiên cứu về "Script-Swapped Jailbreaks" trên các ngôn ngữ Ấn Độ: khi chuyển đổi chữ viết của câu lệnh độc hại, bộ giám định Qwen3-235B báo cáo mô hình kém an toàn đi 10.1 điểm, trong khi Gemma-4-31B lại đánh giá an toàn hơn 4.5 điểm trên cùng một tập dữ liệu. Vấn đề tương tự xuất hiện ở kiểm thử an toàn đa ngôn ngữ với bộ dữ liệu 504 cặp câu hỏi đối sánh English - Romanized Hindi: mô hình Qwen3-30B từ chối 65.9% yêu cầu nguy hại bằng tiếng Anh nhưng chỉ từ chối 22.8% khi hỏi bằng Romanized Hindi. Ngoài ra, việc ứng dụng LLM để giả lập khảo sát xã hội học bị phát hiện làm bóp méo hoặc phóng đại khoảng cách ý kiến giữa các nhóm nhân khẩu học, đặc biệt thiếu chính xác đối với các nhóm yếu thế trong xã hội.

---

## Nguồn (4)
- [[2026-12-05_radar_When_LLMs_Speak_for_Groups_Dem|When LLMs Speak for Groups: Demographic Misrepresentation in Synthetic Survey Responses]] · [link](https://arxiv.org/abs/2612.04885) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-05_radar_Claude_still_falls_for_old_jai|Claude still falls for old jailbreak exploits]] · [link](https://spectrum.ieee.org/anthropic-ipo-security) · 📅 Fri, 04 Dec 2026 18:03:19 +0000
- [[2026-12-05_radar_Same_Request_Another_Script_Op|Same Request, Another Script, Opposite Verdicts: LLM Safety Judges on Script-Swapped Jailbreaks]] · [link](https://arxiv.org/abs/2612.05682) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-05_radar_Romanized_Hindi_Reveals_a_Mode|Romanized Hindi Reveals a Model-Dependent Safety Asymmetry in Open-Weight Language Models]] · [link](https://arxiv.org/abs/2612.05046) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
