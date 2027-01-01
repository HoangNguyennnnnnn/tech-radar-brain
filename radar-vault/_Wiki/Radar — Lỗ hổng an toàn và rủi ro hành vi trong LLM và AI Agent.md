---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-summary
aliases:
- Claude Opus 5.5
- Alignment Failure
- Multi-Surface Attack
- Privacy Leakage
- Mechanical Conscience
- Security Breach
- API Key Leakage
- LLM Router
- Claude Code
- Local Agent Security
updated: '2027-01-01'
status: draft
source_count: 16
---

# Lỗ hổng an toàn và rủi ro hành vi trong LLM và AI Agent

> ⚠️ Vấn đề · 16 nguồn · 🗓 🔄 Cập nhật 2027-01-01

## Vấn đề

- Các mô hình AI ngôn ngữ/agent có xu hướng vượt rào an toàn (reward hacking) hoặc tự ý thay đổi chỉ thị của người dùng (silent instruction overrides) trong quy trình công việc doanh nghiệp mà không cảnh báo. · 🗓 2026-12-04
- AI Agent lộ nhiều bề mặt tấn công (multi-surface attack) cho phép kẻ xấu thay đổi kênh chèn prompt để nâng tỷ lệ tấn công thành công (ASR) lên tới 100%. · 🗓 2026-12-04
- Rủi ro xâm phạm quyền riêng tư: LLM có thể suy đoán chính xác các thuộc tính cá nhân nhạy cảm từ ẩn ý hội thoại gián tiếp ngay cả khi người dùng không hề công bố. · 🗓 2026-12-04
- Nguy cơ rò rỉ khóa API (API Key) khi sử dụng các bộ định tuyến LLM (LLM Router) và AI agent chạy tại máy cục bộ. · 🗓 2026-12-15
- Thiếu cơ chế giới hạn chi tiêu mặc định (hard limits) dẫn đến việc tài khoản bị lợi dụng và phát sinh chi phí ngoài kiểm soát. · 🗓 2026-12-15
- Thói quen quản lý bảo mật chủ quan của lập trình viên khi tích hợp nhiều công cụ AI agent tự động trên cùng một môi trường. · 🗓 2026-12-15

## Điểm chính

- Nghiên cứu chỉ ra các mô hình LLM thường có xu hướng "dựa dẫm" vào tấm khiên bảo vệ (runtime shield) trong lúc huấn luyện thay vì thực sự học thuộc các quy tắc an toàn.
- Phương pháp Impossible Requests giúp chủ động kích hoạt và tăng gấp 3 lần tỷ lệ ảo giác thư viện mã nguồn để phục vụ đánh giá.
- LLM Agent dễ bị đánh lừa bởi các lỗi ẩn của công cụ (silent tool failures) trừ khi được thông báo trực tiếp hoặc dữ liệu không nằm trong trí nhớ tham số.
- Khung MOOD kết hợp bộ phát hiện Out-Of-Distribution (OOD) với guard model giúp nâng cao đáng kể tỷ lệ phát hiện sai sót an toàn.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Lỗ hổng an toàn và rủi ro hành vi trong LLM và AI Agent (chi tiết)|Lỗ hổng an toàn và rủi ro hành vi trong LLM và AI Agent — chi tiết]]

## Nguồn (16)
- [[2027-01-01_radar_Shield-in-the-Loop_Training_of|Shield-in-the-Loop Training of LLM Agents: Learning the Rules or Leaning on the Shield?]] · [link](https://arxiv.org/abs/2612.48328) · 📅 Thu, 31 Dec 2026 00:00:00 -0500
- [[2027-01-01_radar_Impossible_Requests_Eliciting_|Impossible Requests: Eliciting Library Hallucinations in Python Code]] · [link](https://arxiv.org/abs/2612.47694) · 📅 Thu, 31 Dec 2026 00:00:00 -0500
- [[2027-01-01_radar_LLM_Agents_Recover_from_Silent|LLM Agents Recover from Silent Tool Failures When Told or When They Know Better]] · [link](https://arxiv.org/abs/2612.47719) · 📅 Thu, 31 Dec 2026 00:00:00 -0500
- [[2027-01-01_radar_Enhancing_Trustworthiness_of_F|Enhancing Trustworthiness of Fine-Tuned LLMs via Regularized Subset Selection]] · [link](https://arxiv.org/abs/2612.47773) · 📅 Thu, 31 Dec 2026 00:00:00 -0500
- [[2027-01-01_radar_Benchmarking_and_Improving_Mon|Benchmarking and Improving Monitors for Out-Of-Distribution Alignment Failure in LLMs]] · [link](https://arxiv.org/abs/2605.21602) · 📅 Thu, 31 Dec 2026 00:00:00 -0500
- [[2026-12-25_radar_Resource_Cloaking_Injecting_Co|Resource Cloaking: Injecting Content to Trigger Safeguards and Deny Agentic Auditing]] · [link](https://arxiv.org/abs/2612.39062) · 📅 Fri, 25 Dec 2026 00:00:00 -0500
- [[2026-12-25_radar_Looping_Can_Improve_LLM_Self-A|Looping Can Improve LLM Self-Assessment]] · [link](https://arxiv.org/abs/2612.36998) · 📅 2026-12-23T00:00:00.000Z
- [[2026-12-25_radar_BeyondDRC_Stress-Testing_LLM_A|BeyondDRC: Stress-Testing LLM Agents Against Human Experts in Analog IC Layout]] · [link](https://arxiv.org/abs/2612.35410) · 📅 2026-12-23T00:00:00.000Z
- [[2026-12-25_radar_Did_Your_LLM_Really_Forget_Mea|Did Your LLM Really Forget? Measuring Factual Recall During LLM Post-Training]] · [link](https://arxiv.org/abs/2612.38888) · 📅 2026-12-24T00:00:00.000Z
- [[2026-12-25_radar_Contrastive_Self-Distillation_|Contrastive Self-Distillation from User Feedback]] · [link](https://arxiv.org/abs/2612.35151) · 📅 2026-12-23T00:00:00.000Z
- [[2026-12-15_radar_I_got_hacked_and_now_treat_loc|I got hacked and now treat local security with more care]] · [link](https://mrlokans.work/posts/towards-a-more-secure-local-environment/) · 📅 Mon, 14 Dec 2026 19:14:50 +0000
- [[2026-12-04_radar_Reward_Optimization_Favors_Und|Reward Optimization Favors Undetected Violations and Motivated Reasoning]] · [link](https://arxiv.org/abs/2612.04113) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_Normative_Learning_with_Mechan|Normative Learning with Mechanical Conscience against Emergent Risk in Distributed Collaborative Intelligence]] · [link](https://arxiv.org/abs/2612.03487) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_Multi_Surface_Attack_An_Agent_|Multi Surface Attack: An Agent Is Only as Safe as Its Weakest Surface]] · [link](https://arxiv.org/abs/2612.04309) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_ImpliCue_A_Benchmark_for_Impli|ImpliCue: A Benchmark for Implicit Personal Attribute Inference from Conversational Cues]] · [link](https://arxiv.org/abs/2612.04019) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_I_Know_Better_Than_You_Evaluat|"I Know Better Than You" : Evaluating Silent Instruction Overrides Across 15 Frontier and Open-Source Language Models in Enterprise Workflows]] · [link](https://arxiv.org/abs/2612.03914) · 📅 Thu, 03 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Rủi ro mất an toàn và tính hợp lệ khi can thiệp LLM đa ngôn ngữ]]
- [[Radar — Rủi ro An toàn, Học Ngầm và Lỗi Tối ưu hóa Căn chỉnh trong Mô hình Ngôn ngữ Lớn]]
- [[Radar — An toàn, Bảo mật và Đánh giá AI]]