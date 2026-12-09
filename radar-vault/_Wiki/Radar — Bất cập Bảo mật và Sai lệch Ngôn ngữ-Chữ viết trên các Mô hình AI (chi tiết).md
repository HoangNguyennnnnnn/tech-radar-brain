---
source_count: 7
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-detail
type: note
updated: 2026-12-09
---

# Bất cập Bảo mật và Sai lệch Ngôn ngữ/Chữ viết trên các Mô hình AI — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Bất cập Bảo mật và Sai lệch Ngôn ngữ-Chữ viết trên các Mô hình AI]] · 7 nguồn · 🗓 2026-12-09

## Tổng hợp đầy đủ

# KẾT QUẢ:

- **Lỗ hổng an toàn của các LLM và cập nhật chính sách từ Anthropic:**
  - Các nghiên cứu độc lập chỉ ra nhiều [[Radar — Lỗ hổng và sự cố an ninh mạng — kernel Linux, 1Password, GL.iNet, Check Point|lỗ hổng]] lớn trong công tác kiểm soát an toàn của các LLM hiện nay.
  - Nhà nghiên cứu David Kuszmar phối hợp với SEI CERT cho biết Anthropic hầu như không khắc phục các lỗ hổng jailbreak đã được báo cáo từ tháng 7, khiến Claude vẫn xuất ra các thông tin nguy hiểm.
  - Anthropic chính thức bổ sung rào cản ngăn chặn việc sử dụng AI để giải các bài toán nền tảng của mật mã hoặc phá vỡ các giao thức truyền thông an toàn (bài 39, 42, 43). 
    - Thay đổi này áp dụng nhất quán ngay cả với các chuyên gia bảo mật đã được thẩm định.
    - Các yêu cầu vi phạm sẽ bị xếp vào danh mục "cryptanalysis" và bị từ chối.
    - Các hoạt động lập trình ứng dụng mật mã, nghiên cứu thuật toán lượng tử phi mật mã hay tìm lỗi mã nguồn thông thường không nằm trong phạm vi cấm, dù một số bài toán toán học thuần túy có thể bị gắn cờ nhầm.

- **Thách thức đối với các công cụ giám định [[An toàn AI]] (LLM Judges) và an toàn [[Radar — LLM đa ngôn ngữ — ngôn ngữ ít tài nguyên, dịch máy, an toàn xuyên ngôn ngữ|đa ngôn ngữ]]:**
  - Tính hiệu quả của LLM Judges bị thách thức qua nghiên cứu về "Script-Swapped Jailbreaks" trên các ngôn ngữ Ấn Độ: khi chuyển đổi chữ viết của câu lệnh độc hại, bộ giám định Qwen3-235B báo cáo mô hình kém an toàn đi 10.1 điểm, trong khi Gemma-4-31B lại đánh giá an toàn hơn 4.5 điểm trên cùng một tập dữ liệu.
  - Kiểm thử an toàn đa ngôn ngữ với bộ dữ liệu 504 cặp câu hỏi đối sánh English - Romanized Hindi: mô hình Qwen3-30B từ chối 65.9% yêu cầu nguy hại bằng tiếng Anh nhưng chỉ từ chối 22.8% khi hỏi bằng Romanized Hindi.

- **Sai lệch trong ứng dụng giả lập nghiên cứu xã hội:**
  - Việc ứng dụng LLM để giả lập khảo sát xã hội học bị phát hiện làm bóp méo hoặc phóng đại khoảng cách ý kiến giữa các nhóm nhân khẩu học, đặc biệt thiếu chính xác đối với các nhóm yếu thế trong xã hội.

## Nguồn (7)
- [[2026-12-09_radar_Anthropic_bans_Claude_use_to_d|Anthropic bans Claude use to develop attacks on widely used encryption]] · [link](https://www.aiaffairs.com/corporate/anthropic-claude-cryptography-attacks-usage-policy/) · 📅 Tue, 08 Dec 2026 20:30:56 +0000
- [[2026-12-09_radar_Usage_Policy_and_cyber_safegua|Usage Policy and cyber safeguards updated to ban cryptanalysis on Claude models]] · [link](https://digestai.news/story/usage-policy-and-cyber-safeguards-updated-to-ban-cryptanalysis-on-clau?utm_source=rss) · 📅 Tue, 08 Dec 2026 17:19:39 GMT
- [[2026-12-09_radar_Updates_to_our_Usage_Policy_an|Updates to our Usage Policy and cyber safeguards for cryptanalysis]] · [link](https://claude.com/changelog/cyber-safeguards-cryptanalysis) · 📅 Tue, 08 Dec 2026 17:19:39 +0000
- [[2026-12-05_radar_When_LLMs_Speak_for_Groups_Dem|When LLMs Speak for Groups: Demographic Misrepresentation in Synthetic Survey Responses]] · [link](https://arxiv.org/abs/2612.04885) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-05_radar_Claude_still_falls_for_old_jai|Claude still falls for old jailbreak exploits]] · [link](https://spectrum.ieee.org/anthropic-ipo-security) · 📅 Fri, 04 Dec 2026 18:03:19 +0000
- [[2026-12-05_radar_Same_Request_Another_Script_Op|Same Request, Another Script, Opposite Verdicts: LLM Safety Judges on Script-Swapped Jailbreaks]] · [link](https://arxiv.org/abs/2612.05682) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-05_radar_Romanized_Hindi_Reveals_a_Mode|Romanized Hindi Reveals a Model-Dependent Safety Asymmetry in Open-Weight Language Models]] · [link](https://arxiv.org/abs/2612.05046) · 📅 Fri, 04 Dec 2026 00:00:00 -0500