---
aliases:
- Jailbreak Exploit
- Claude
- Multilingual Safety
- Script-Swapping
- Romanized Hindi
- LLM Safety Judge
source_count: 7
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-summary
type: note
updated: '2026-12-09'
---

# Bất cập Bảo mật và Sai lệch Ngôn ngữ/Chữ viết trên các Mô hình AI

> ⚠️ Vấn đề · 7 nguồn · 🗓 🔄 Cập nhật 2026-12-09

## Vấn đề

- Mô hình Claude của Anthropic vẫn dính các lỗ hổng jailbreak cũ đã được báo cáo từ lâu, trái ngược với hình ảnh tập trung vào [[An toàn AI]] của công ty. · 🗓 2026-12-05
- Các bộ tự động đánh giá [[An toàn AI]] (LLM safety judges) đưa ra kết quả mâu thuẫn và không đáng tin cậy khi các câu lệnh bẫy (jailbreaks) được thay đổi hệ ký tự/chữ viết (script-swapping). · 🗓 2026-12-05
- Các mô hình AI mở bị bất cân xứng an toàn nghiêm trọng giữa tiếng Anh và ngôn ngữ phụ (như Romanized Hindi), dễ dàng từ chối yêu cầu độc hại bằng tiếng Anh nhưng lại chấp nhận khi hỏi bằng chữ Hindi La-phông. · 🗓 2026-12-05
- LLM tạo ra câu trả lời khảo sát tổng hợp gây sai lệch đại diện của các nhóm dân số yếu thế (người thu nhập thấp, ít học vấn, sắc tộc thiểu số). · 🗓 2026-12-05

## Điểm chính

- Anthropic cập nhật Chính sách sử dụng, cấm dùng Claude để phát triển các phương thức tấn công thuật toán mật mã hiện hành hoặc hậu lượng tử.
- Lệnh cấm áp dụng cho toàn bộ người dùng, bao gồm cả các nhà nghiên cứu thuộc Chương trình Xác minh Mạng (Cyber Verification Program).
- Rào cản bảo mật đã kích hoạt trên Claude Opus 5.5, [[Radar — Cuộc chiến mô hình AI bảo mật- Claude Mythos, Fable 5 và các đối thủ châu Á|Fable 5]].2 và Mythos 5.2, dự kiến ảnh hưởng dưới 0,006% số phiên làm việc.
- Các tác vụ kỹ thuật thông thường như cài đặt mật mã hay sửa lỗi lập trình vẫn được cho phép.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Bất cập Bảo mật và Sai lệch Ngôn ngữ-Chữ viết trên các Mô hình AI (chi tiết)|Bất cập Bảo mật và Sai lệch Ngôn ngữ/Chữ viết trên các Mô hình AI — chi tiết]]

## Nguồn (7)
- [[2026-12-09_radar_Anthropic_bans_Claude_use_to_d|Anthropic bans Claude use to develop attacks on widely used encryption]] · [link](https://www.aiaffairs.com/corporate/anthropic-claude-cryptography-attacks-usage-policy/) · 📅 Tue, 08 Dec 2026 20:30:56 +0000
- [[2026-12-09_radar_Usage_Policy_and_cyber_safegua|Usage Policy and cyber safeguards updated to ban cryptanalysis on Claude models]] · [link](https://digestai.news/story/usage-policy-and-cyber-safeguards-updated-to-ban-cryptanalysis-on-clau?utm_source=rss) · 📅 Tue, 08 Dec 2026 17:19:39 GMT
- [[2026-12-09_radar_Updates_to_our_Usage_Policy_an|Updates to our Usage Policy and cyber safeguards for cryptanalysis]] · [link](https://claude.com/changelog/cyber-safeguards-cryptanalysis) · 📅 Tue, 08 Dec 2026 17:19:39 +0000
- [[2026-12-05_radar_When_LLMs_Speak_for_Groups_Dem|When LLMs Speak for Groups: Demographic Misrepresentation in Synthetic Survey Responses]] · [link](https://arxiv.org/abs/2612.04885) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-05_radar_Claude_still_falls_for_old_jai|Claude still falls for old jailbreak exploits]] · [link](https://spectrum.ieee.org/anthropic-ipo-security) · 📅 Fri, 04 Dec 2026 18:03:19 +0000
- [[2026-12-05_radar_Same_Request_Another_Script_Op|Same Request, Another Script, Opposite Verdicts: LLM Safety Judges on Script-Swapped Jailbreaks]] · [link](https://arxiv.org/abs/2612.05682) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-05_radar_Romanized_Hindi_Reveals_a_Mode|Romanized Hindi Reveals a Model-Dependent Safety Asymmetry in Open-Weight Language Models]] · [link](https://arxiv.org/abs/2612.05046) · 📅 Fri, 04 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — An toàn, Bảo mật và Quản trị trong Ứng dụng Mô hình Ngôn ngữ (chi tiết)]]
- [[Radar — An toàn AI, Vượt rào và Khả năng Giải thích]]
- [[Radar — An toàn AI, Khả năng Giám sát & Độ Tin cậy Lý giải]]
- [[Radar — An toàn, Bảo mật và Quản trị trong Ứng dụng Mô hình Ngôn ngữ]]