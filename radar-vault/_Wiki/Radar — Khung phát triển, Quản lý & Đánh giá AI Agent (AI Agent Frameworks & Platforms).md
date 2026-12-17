---
aliases:
- Agno
- iFixAi
- Pydantic AI
- VoltAgent
- Cognee
- nao
- Cindy
- Dyad
- SkillMediator
- agentest
source_count: 15
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
type: note
updated: '2026-12-17'
---

# Khung phát triển, Quản lý & Đánh giá AI Agent (AI Agent Frameworks & Platforms)

> 🔬 Nghiên cứu · 15 nguồn · 🗓 🔄 Cập nhật 2026-12-17

## Điểm chính

- Nghiên cứu SkillSkepticBench chỉ ra các bộ thử nghiệm môi trường đơn lẻ chưa thể phân biệt chính xác khả năng áp dụng kỹ năng thực tế của [[AI Agent]] với việc tuân thủ mù quáng.
- Đánh giá trên DeepSeek-v4.1-Flash và Claude-Haiku-4.5 cho thấy sự cần thiết của các bài kiểm tra được đăng ký trước và kiểm toán lỗi kỹ thuật nghiêm ngặt.
- Phương pháp SkillRefiner giúp tinh chỉnh kỹ năng của Agent AI ngoại tuyến (offline) từ dữ liệu lịch sử thực thi mà không cần tạo vòng lặp chạy lại (rollout).
- SkillRefiner giảm từ 1,4 đến 42 lần lượng token sử dụng so với các phương pháp tinh chỉnh khác, đồng thời vượt trội hơn các hướng dẫn do con người hoặc LLM tự viết.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Khung phát triển, Quản lý & Đánh giá AI Agent (AI Agent Frameworks & Platforms) (chi tiết)|Khung phát triển, Quản lý & Đánh giá AI Agent (AI Agent Frameworks & Platforms) — chi tiết]]

## Nguồn (15)
- [[2026-12-17_radar_SkillSkepticBench_Auditing_Ski|SkillSkepticBench: Auditing Skill Applicability and Precondition Gating via Counterfactual Pairs]] · [link](https://arxiv.org/abs/2612.23635) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_SkillRefiner_Offline_Skill_Ref|SkillRefiner: Offline Skill Refinement from Historical Agent Traces]] · [link](https://arxiv.org/abs/2612.22969) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-09_radar_Right_Tool_Wrong_Task_Stopping|Right Tool, Wrong Task: Stopping Malicious Agent Skills Before They Act]] · [link](https://arxiv.org/abs/2612.11838) · 📅 Wed, 09 Dec 2026 00:00:00 -0500
- [[2026-12-09_radar_Testing_What_Agents_Do_An_Open|Testing What Agents Do: An Open Checklist of 110 Test Designs and an Offline, Deterministic Runner for Tool-Using LLM Agents]] · [link](https://arxiv.org/abs/2612.11767) · 📅 Wed, 09 Dec 2026 00:00:00 -0500
- [[2026-12-09_radar_Task-agnostic_Agent_Based_Adve|Task-agnostic Agent Based Adversarial Policy Learning against Deep Reinforcement Learning in General Environments]] · [link](https://arxiv.org/abs/2510.10937) · 📅 Wed, 09 Dec 2026 00:00:00 -0500
- [[2026-12-09_radar_RoboCommons_Open_Evolving_Eval|RoboCommons: Open, Evolving Evaluation for Generalist Robot Policies]] · [link](https://arxiv.org/abs/2612.12064) · 📅 Wed, 09 Dec 2026 00:00:00 -0500
- [[2026-12-09_radar_ProxyPilot_Render-Aware_Physic|ProxyPilot: Render-Aware Physical Adversarial Patches for Robot Policies]] · [link](https://arxiv.org/abs/2612.12375) · 📅 Wed, 09 Dec 2026 00:00:00 -0500
- [[2026-10-05_radar_agno-agiagno|agno-agi/agno]] · [link](https://github.com/agno-agi/agno)
- [[2026-10-02_radar_ifixai-aiiFixAi|ifixai-ai/iFixAi]] · [link](https://github.com/ifixai-ai/iFixAi)
- [[2026-10-02_radar_pydanticpydantic-ai|pydantic/pydantic-ai]] · [link](https://github.com/pydantic/pydantic-ai)
- [[2026-10-01_radar_VoltAgentvoltagent|VoltAgent/voltagent]] · [link](https://github.com/VoltAgent/voltagent)
- [[2026-09-30_radar_topoteretescognee|topoteretes/cognee]] · [link](https://github.com/topoteretes/cognee)
- [[2026-10-13_radar_getnaonao|getnao/nao]] · [link](https://github.com/getnao/nao)
- [[2026-10-11_radar_makecindycindy|makecindy/cindy]] · [link](https://github.com/makecindy/cindy)
- [[2026-10-10_radar_dyad-shdyad|dyad-sh/dyad]] · [link](https://github.com/dyad-sh/dyad)

## Liên quan
- [[Radar — Rủi ro chuỗi cung ứng và giám sát AI agent — mô hình tải về, skill, runtime (chi tiết)]]
- [[Radar — Đánh giá Năng lực và Kiểm thử AI Agent trong Doanh nghiệp và Y tế]]
- [[Radar — Agent skill — hiệu quả thật, ghép nối và tái dùng an toàn]]