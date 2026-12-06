---
aliases:
- Jailbreak Exploit
- Claude
- Multilingual Safety
- Script-Swapping
- Romanized Hindi
- LLM Safety Judge
source_count: 4
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-summary
type: note
updated: '2026-12-05'
---

# Bất cập Bảo mật và Sai lệch Ngôn ngữ/Chữ viết trên các Mô hình AI

> ⚠️ Vấn đề · 4 nguồn · 🗓 🆕 Mới 2026-12-05

## Vấn đề

- Mô hình Claude của Anthropic vẫn dính các lỗ hổng jailbreak cũ đã được báo cáo từ lâu, trái ngược với hình ảnh tập trung vào [[An toàn AI]] của công ty. · 🗓 2026-12-05
- Các bộ tự động đánh giá [[An toàn AI]] (LLM safety judges) đưa ra kết quả mâu thuẫn và không đáng tin cậy khi các câu lệnh bẫy (jailbreaks) được thay đổi hệ ký tự/chữ viết (script-swapping). · 🗓 2026-12-05
- Các mô hình AI mở bị bất cân xứng an toàn nghiêm trọng giữa tiếng Anh và ngôn ngữ phụ (như Romanized Hindi), dễ dàng từ chối yêu cầu độc hại bằng tiếng Anh nhưng lại chấp nhận khi hỏi bằng chữ Hindi La-phông. · 🗓 2026-12-05
- LLM tạo ra câu trả lời khảo sát tổng hợp gây sai lệch đại diện của các nhóm dân số yếu thế (người thu nhập thấp, ít học vấn, sắc tộc thiểu số). · 🗓 2026-12-05

## Điểm chính

- Chuyên gia an ninh mạng chỉ ra Claude (Anthropic) vẫn dính ít nhất 7 kỹ thuật jailbreak đã biết dù công ty vừa IPO định giá hàng nghìn tỷ USD.
- Nghiên cứu về Script-Swapping trên 8 ngôn ngữ Ấn Độ cho thấy hai mô hình đánh giá an toàn Qwen3-235B và Gemma-4-31B đưa ra kết luận ngược chiều nhau về tính an toàn của cùng một dữ liệu.
- Mức độ từ chối yêu cầu nguy hại của Qwen3-30B giảm từ 65.9% (tiếng Anh) xuống còn 22.8% (Romanized Hindi) – chênh lệch tới 43.1 điểm phần trăm.
- Phân tích đại diện nhân khẩu học cho thấy việc dùng LLM [[Radar — AI trong khoa học xã hội — mô phỏng dân số, truyền thông, lịch sử|mô phỏng khảo sát]] ý kiến cộng đồng làm giảm độ chính xác so với việc lấy trung bình mẫu.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Bất cập Bảo mật và Sai lệch Ngôn ngữ-Chữ viết trên các Mô hình AI (chi tiết)|Bất cập Bảo mật và Sai lệch Ngôn ngữ/Chữ viết trên các Mô hình AI — chi tiết]]

## Nguồn (4)
- [[2026-12-05_radar_When_LLMs_Speak_for_Groups_Dem|When LLMs Speak for Groups: Demographic Misrepresentation in Synthetic Survey Responses]] · [link](https://arxiv.org/abs/2612.04885) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-05_radar_Claude_still_falls_for_old_jai|Claude still falls for old jailbreak exploits]] · [link](https://spectrum.ieee.org/anthropic-ipo-security) · 📅 Fri, 04 Dec 2026 18:03:19 +0000
- [[2026-12-05_radar_Same_Request_Another_Script_Op|Same Request, Another Script, Opposite Verdicts: LLM Safety Judges on Script-Swapped Jailbreaks]] · [link](https://arxiv.org/abs/2612.05682) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-05_radar_Romanized_Hindi_Reveals_a_Mode|Romanized Hindi Reveals a Model-Dependent Safety Asymmetry in Open-Weight Language Models]] · [link](https://arxiv.org/abs/2612.05046) · 📅 Fri, 04 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — An toàn AI, Vượt rào và Khả năng Giải thích (chi tiết)]]
- [[Radar — An toàn AI, Khả năng Giám sát & Độ Tin cậy Lý giải]]
- [[Radar — Lỗ hổng an toàn và rủi ro hành vi trong LLM và AI Agent]]