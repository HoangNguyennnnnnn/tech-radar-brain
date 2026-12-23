---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-summary
aliases:
- AI code review
- coding agent
- độ phức tạp
- an toàn C++
- nhiều agent một repo
- AGENTS.md
- SWE-Agent
- Codex
- OpenCode
- FABI Framework
updated: '2026-12-23'
status: draft
source_count: 10
---

# Chất lượng code do AI agent viết — review, độ phức tạp, lỗi lan truyền

> ⚠️ Vấn đề · 10 nguồn · 🗓 🔄 Cập nhật 2026-12-23

## Vấn đề

- Tài liệu kho chứa (repository) lỗi thời (như câu văn cũ trong AGENTS.md, docstrings, README) đi vào các bản vá mã nguồn và khiến 25/39 bản vá thất bại trong kiểm thử upstream. · 🗓 2026-12-23
- AI Agent hiếm khi chủ động phát hiện sự mâu thuẫn giữa mã nguồn và tài liệu (chỉ phát hiện trong tối đa 7,54% các lượt chạy bị ảnh hưởng), dẫn đến hành vi sai lệch từ 32,7% đến 41,6% dù nhiệm vụ vẫn báo hoàn thành thành công. · 🗓 2026-12-23
- Sự không nhất quán giữa các thực thể (cross-entity inconsistency) và độ bao phủ của tài liệu lỗi thời làm trầm trọng thêm mức độ lan truyền sai sót vào các hành động hạ nguồn của agent. · 🗓 2026-12-23

## Điểm chính

- Nghiên cứu trên 1.608 lượt chạy với 3 mô hình Claude phát hiện câu văn lỗi thời trong AGENTS.md làm tăng nguy cơ lây lan giá trị cũ vào bản vá chính thức cao hơn tới 38 điểm so với comment trong mã.
- Tệp AGENTS.md xuất hiện trong đầu ra công cụ của agent ở hơn 94% số lượt chạy, trực tiếp tác động tới hành vi tìm kiếm của mô hình.
- Khung thử nghiệm biến dị FABI đánh giá trên SWE-Agent, Codex và OpenCode chứng minh tài liệu lỗi thời làm lệch hành vi thực thi lâu dài của mô hình ngay cả khi nhiệm vụ báo thành công.
- Việc thay thế duy nhất mã định danh (token) lỗi thời giúp toàn bộ 25 bản vá thất bại vượt qua lại các bài kiểm thử upstream.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Chất lượng code do AI agent viết — review, độ phức tạp, lỗi lan truyền (chi tiết)|Chất lượng code do AI agent viết — review, độ phức tạp, lỗi lan truyền — chi tiết]]

## Nguồn (10)
- [[2026-12-23_radar_Same_Stale_Fact_Different_Carr|Same Stale Fact, Different Carrier: Where Outdated Repository Context Misleads Coding Agents]] · [link](https://arxiv.org/abs/2612.33355) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-23_radar_Same_Code_Different_Behavior_A|Same Code, Different Behavior: A Controlled Mutation Study of Code--Documentation Inconsistency in Coding Agents]] · [link](https://arxiv.org/abs/2612.33345) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-11-27_radar_The_Illusion_of_Safety_Multi-T|The Illusion of Safety: Multi-Tier Verification of AI vs. Human C++ Code]] · [link](https://arxiv.org/abs/2607.00107) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_How_Much_Effort_Does_an_AI_Cod|How Much Effort Does an AI Code Reviewer Need? Evidence from Claude 5.5 Models on Plausible-but-Wrong Patches]] · [link](https://arxiv.org/abs/2611.33639) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Fixed_or_Deleted_External_Feed|Fixed or Deleted? External Feedback Lets Cheaper AI Coding Agents Repair Rule Violations]] · [link](https://arxiv.org/abs/2611.29162) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_DevEx_is_for_Humans_AX_is_for_|DevEx is for Humans, AX is for Agents: Measuring Context Health in Agentic Software Work]] · [link](https://arxiv.org/abs/2611.33480) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_A_Threshold_Model_of_Fault_Pro|A Threshold Model of Fault Propagation in AI-Native Software Ecosystems]] · [link](https://arxiv.org/abs/2604.19827) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Where_the_Tokens_Go_Heat_Entro|Where the Tokens Go: Heat, Entropy and Error in Agentic Coding]] · [link](https://arxiv.org/abs/2611.23375) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Revisiting_the_Survival_of_Age|Revisiting the Survival of Agent-Attributed Code: How Measurement Choices Decide the Verdict]] · [link](https://arxiv.org/abs/2611.21784) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Metrics-in-the-Loop_Complexity|Metrics-in-the-Loop: Complexity Feedback Reshapes Agent-Written Code]] · [link](https://arxiv.org/abs/2611.23817) · 📅 Fri, 20 Nov 2026 00:00:00 -0500

## Liên quan
- [[Radar — Nhận thức về giá trị kỹ năng lập trình và tác động của AI trong phát triển phần]]
- [[Radar — Đánh giá chất lượng và hiệu năng mã nguồn do AI Coding Agent tạo ra]]
- [[Radar — Đánh giá chất lượng và hiệu năng mã nguồn do AI Coding Agent tạo ra (chi tiết)]]