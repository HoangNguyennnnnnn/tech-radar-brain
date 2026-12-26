---
source_count: 15
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-17
---

# Khung phát triển, Quản lý & Đánh giá AI Agent (AI Agent Frameworks & Platforms) — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Khung phát triển, Quản lý & Đánh giá AI Agent (AI Agent Frameworks & Platforms)]] · 15 nguồn · 🗓 2026-12-17

## Tổng hợp đầy đủ

# BẢN CẬP NHẬT:

- **[[Radar — Khung phát triển, Quản lý & Đánh giá AI Agent (AI Agent Frameworks & Platforms)|Agno]]**: Khung phát triển và runtime cho các nền tảng agent. Cho phép doanh nghiệp sở hữu toàn bộ stack công nghệ agent, kiểm soát dữ liệu, bộ nhớ và bảo mật (RBAC dựa trên JWT), hỗ trợ triển khai nhanh qua Docker, AWS, GCP, v.v.
- **iFixAi**: Công cụ kiểm thử độc lập dành cho [[AI Agent]]. Khác với các công cụ đánh giá kỹ thuật thông thường (đo lường độ trễ, hiệu quả token), iFixAi tập trung vào việc xác định xem agent có hoàn thành đúng công việc theo KPI kinh doanh hay không thông qua 32 bài kiểm tra thuộc 5 trụ cột cốt lõi, xếp hạng theo thang điểm từ A đến F.
- **Pydantic AI**: SDK AI dành cho Python với vòng lặp agent được định kiểu nghiêm ngặt (typed). Hỗ trợ thay đổi mô hình linh hoạt, tích hợp nền tảng quan sát Pydantic Logfire (sử dụng OpenTelemetry) và Monty (trình thông dịch Python được đóng gói an toàn để chạy mã do mô hình viết).
- **VoltAgent**: Nền tảng kỹ thuật [[AI Agent]] mã nguồn mở bằng TypeScript, bao gồm khung phát triển cốt lõi (`@voltagent/core`), công cụ workflow, hệ thống giám sát đa agent (Supervisors & Sub-Agents) và bảng điều khiển VoltOps Console để quan sát, tự động hóa và triển khai.
- **Cognee**: Nền tảng bộ nhớ AI mã nguồn mở và miễn phí cho các agent. Hoạt động cục bộ bằng cách chuyển đổi tài liệu, mã nguồn và hội thoại thành một đồ thị tri thức (knowledge graph) tự lưu trữ, sử dụng các [[Radar — Ứng dụng LLM theo ngành — IoT, nhà thông minh, logistics, công nghiệp|mô hình nhỏ]] chạy trên CPU mà không cần khóa API.
- **[[Radar — Khung phát triển, Quản lý & Đánh giá AI Agent (AI Agent Frameworks & Platforms)|SkillMediator]]**: Công cụ bảo mật bảo vệ hệ thống khỏi các kỹ năng độc hại từ bên thứ ba bằng cách xây dựng đồ thị năng lực, chặn các hành vi nguy hiểm (chạy tiến trình, đọc credential, ghi nhớ bộ nhớ) ở cấp độ runtime dựa trên mục đích công việc của người dùng.
- **[[Radar — Khung phát triển, Quản lý & Đánh giá AI Agent (AI Agent Frameworks & Platforms)|agentest]]**: Dự án mã nguồn mở kiểm tra việc thực thi câu lệnh của agent. Cung cấp 110 mẫu kiểm thử phủ rộng 7 nhóm tiêu chí (trạng thái đích, thứ tự phụ thuộc, prompt injection, quyền hạn công cụ...). Chạy hoàn toàn offline, tính toán xác thực không cần LLM judge.
- **RoboCommons**: Môi trường đánh giá liên tục mở rộng cho mảng robot, hỗ trợ robot thao tác với hơn 300 tác vụ tự động phát sinh.
- **ProxyPilot**: Nghiên cứu cảnh báo lỗ hổng bảo mật thị giác trên robot. Bằng cách tối ưu hóa miếng dán đối kháng nhận biết phép chiếu ảnh (render-aware patch), kẻ tấn công có thể làm gián đoạn tác vụ của robot humanoid Unitree G1 trong đời thực.
- **SkillSkepticBench**: Bộ dữ liệu gồm 35 cặp nhiệm vụ phản thực tế (counterfactual) có câu lệnh và kỹ năng giống hệt nhau nhưng nằm trong môi trường làm việc phù hợp ($E_{\mathrm{app}}$) hoặc không phù hợp ($E_{\mathrm{inapp}}$). Thử nghiệm trên DeepSeek-v4.1-Flash và Claude-Haiku-4.5 cho thấy giả thuyết ban đầu (dùng probing không rò rỉ tốt hơn execution scaffolding ở môi trường không phù hợp) không được xác nhận sau khi tiến hành lặp lại kiểm thử. Nghiên cứu nhấn mạnh tầm quan trọng của việc kiểm toán lỗi mã hóa và đăng ký trước các kịch bản thử nghiệm agent.
- **SkillRefiner**: Giải pháp tinh chỉnh kỹ năng offline dựa trên lịch sử vết thực thi (execution traces). Phương pháp này gom nhóm các hành vi lặp lại và các kịch bản thất bại, từ đó rút ra các quy tắc sửa đổi targeted. Khối thành công giúp củng cố hành vi tốt, trong khi khối thất bại tạo ra các rào chắn bảo vệ (guardrails). Thử nghiệm trên các tác vụ xử lý bảng tính, suy luận toán học và kiểm duyệt Pull Request cho thấy SkillRefiner giúp cải thiện hiệu suất agent vượt mức kỹ năng do con người biên soạn, trong khi tiết kiệm từ 1,4x đến 42x chi phí token so với các phương pháp chỉnh sửa trực tuyến.

Các dự án này cung cấp bộ công cụ toàn diện cho việc xây dựng, kiểm định và bảo vệ [[AI Agent]]. **[[Radar — Khung phát triển, Quản lý & Đánh giá AI Agent (AI Agent Frameworks & Platforms)|nao]]** tập trung vào phân tích dữ liệu với khả năng tùy biến ngữ cảnh cao. **[[Radar — Khung phát triển, Quản lý & Đánh giá AI Agent (AI Agent Frameworks & Platforms)|Cindy]]** và **Dyad** hướng tới trải nghiệm "out-of-the-box", cho phép chạy cục bộ trên máy tính cá nhân để thực hiện các tác vụ thực tế. **Agno** cung cấp một nền tảng quản lý toàn diện từ SDK đến runtime và giao diện điều khiển, cho phép người dùng làm chủ hoàn toàn hạ tầng AI của mình. Bên cạnh đó, sự phát triển của agent cũng đặt ra yêu cầu cấp thiết về an ninh mạng (như phòng thủ [[Radar — Cloudflare ra mắt Autonomous WAF ứng phó đợt tấn công bằng đại lý AI|lỗ hổng bảo mật]] thị giác qua ProxyPilot) và đòi hỏi các giải pháp kiểm định, giám sát chuẩn hóa (như [[Radar — Khung phát triển, Quản lý & Đánh giá AI Agent (AI Agent Frameworks & Platforms)|SkillMediator]], [[Radar — Khung phát triển, Quản lý & Đánh giá AI Agent (AI Agent Frameworks & Platforms)|agentest]], RoboCommons, iFixAi, SkillSkepticBench, SkillRefiner).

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