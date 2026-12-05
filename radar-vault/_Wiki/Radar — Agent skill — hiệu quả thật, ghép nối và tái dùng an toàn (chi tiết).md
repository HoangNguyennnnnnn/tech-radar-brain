---
source_count: 7
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-03
---

# Agent skill — hiệu quả thật, ghép nối và tái dùng an toàn — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Agent skill — hiệu quả thật, ghép nối và tái dùng an toàn]] · 7 nguồn · 🗓 2026-12-03

## Tổng hợp đầy đủ

7 bài arXiv về agent skill — gói chỉ dẫn, code và prompt mà agent nạp khi cần.

- Khi kỹ năng không ghép được: các kỹ năng soft-prompt học riêng trên mô hình đóng băng khó kết hợp và khó giữ — thư viện kỹ năng cần giao diện ghép nối rõ. [[2026-11-28_radar_When_Skills_Fail_to_Compose_Co|nguồn]]
- P-FedSkill: học kỹ năng liên kết (federated) cá nhân hoá khi nhiệm vụ không đồng nhất — quỹ đạo agent chứa thông tin nhạy cảm nên không chia sẻ thẳng được. [[2026-11-28_radar_P-FedSkill_A_Personalized_Fede|nguồn]]
- [[Radar — Công bằng, thiên kiến và kiểm duyệt nội dung bằng AI|Kiểm toán]] mã nguồn [[Radar — Agent skill — hiệu quả thật, ghép nối và tái dùng an toàn|SkillsBench]]: skill do người biên soạn nâng tỉ lệ đạt trung bình ~16,6 điểm phần trăm nhưng làm giảm ở một số tác vụ; phân tích lại có tính đến nhiễu. [[2026-11-27_radar_What_Does_Skill_Lift_Actually_|nguồn]]
- Đánh giá agent skill viết cho mô hình tiên phong khi dùng với mô hình open-weight trong một science gateway — viết workflow sản xuất đòi chuyên môn mà nhiều nhà khoa học thiếu. [[2026-11-27_radar_Evaluating_Frontier-Model_Agen|nguồn]]
- [[Radar — Agent skill — hiệu quả thật, ghép nối và tái dùng an toàn|AGL-SKILL]]: dùng chính coding [[Radar — Agent tự cải thiện — tiến hoá harness và thiết kế agent tự động|harness]] làm bộ tối ưu agentic để sinh skill (quy trình, code, prompt tái dùng) cho agent. [[2026-11-27_radar_AGL-SKILL_Coding_Harnesses_as_|nguồn]]
- [[Radar — Agent skill — hiệu quả thật, ghép nối và tái dùng an toàn|SCAFFOLD]]: vận chuyển bằng chứng giữ nguyên căn cứ cho skill agent tái dùng — skill chạy được hôm qua chưa chắc còn đủ căn cứ để dùng hôm nay (test chỉ phủ điều khoản quan sát được, quyền hạn thay đổi…). [[2026-11-21_radar_SCAFFOLD_Toward_Warrant-Preser|nguồn]]
- Học mở rộng không gian tool liên tục cho agent đa phương thức — đưa mô hình thị giác chuyên gia vào agent đã huấn luyện mà không phá kỹ năng cũ. [[2026-11-21_radar_Continual_Tool-Space_Extension|nguồn]]

## Nguồn (7)
- [[2026-11-28_radar_When_Skills_Fail_to_Compose_Co|When Skills Fail to Compose: Compatibility and Retention in Language Models]] · [link](https://arxiv.org/abs/2611.34398) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-11-28_radar_P-FedSkill_A_Personalized_Fede|P-FedSkill: A Personalized Federated Skill Learning Framework under Task Heterogeneity]] · [link](https://arxiv.org/abs/2611.33707) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_What_Does_Skill_Lift_Actually_|What Does Skill Lift Actually Measure? A Source-Code-Level Audit and Noise-Aware Reanalysis of SkillsBench]] · [link](https://arxiv.org/abs/2611.33943) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Evaluating_Frontier-Model_Agen|Evaluating Frontier-Model Agent Skills with Open-Weight Models in a Science Gateway]] · [link](https://arxiv.org/abs/2611.31480) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_AGL-SKILL_Coding_Harnesses_as_|AGL-SKILL: Coding Harnesses as Agentic Optimizers]] · [link](https://arxiv.org/abs/2611.31794) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_SCAFFOLD_Toward_Warrant-Preser|SCAFFOLD: Toward Warrant-Preserving Evidence Transport for Reusable LLM-Agent Skills]] · [link](https://arxiv.org/abs/2611.23990) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Continual_Tool-Space_Extension|Continual Tool-Space Extension Learning for Multimodal Agents]] · [link](https://arxiv.org/abs/2611.23810) · 📅 Fri, 20 Nov 2026 00:00:00 -0500