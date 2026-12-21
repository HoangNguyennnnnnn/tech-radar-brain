---
source_count: 7
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-detail
type: note
updated: '2026-08-06'
---

# Bảo mật, Rủi ro và Quản trị Tác nhân AI (AI Agents) — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Bảo mật, Rủi ro và Quản trị Tác nhân AI (AI Agents)]] · 7 nguồn · 🗓 2026-07-20

## Tổng hợp đầy đủ

- **[[Radar — Quản trị và an toàn AI|Rủi ro]] từ các cổng kết nối (Connectors)**: Nghiên cứu của [[Radar — Bảo mật, Rủi ro và Quản trị Tác nhân AI (AI Agents)|PromptArmor]] trên ChatGPT và Claude cho thấy các cổng kết nối dựa trên giao thức [[Radar — Các tiến bộ công nghệ, ứng dụng AI mới và hoạt động gọi vốn|Model Context Protocol]] ([[Radar — Quản lý Cơ sở dữ liệu tích hợp AI và Giao thức MCP (AI-powered Databases &|MCP]]) đang thay đổi quá nhanh. Trong vòng 6 tuần (giữa tháng 5 đến cuối tháng 6), 37% trong số 2.517 connectors đã thay đổi, bổ sung thêm 1.686 công cụ mới. Điều này làm mất hiệu lực các giả định bảo mật ban đầu, tạo ra "tam giác tử thần": truy cập dữ liệu riêng tư, tiếp xúc nội dung không đáng tin cậy và mở đường truyền thông tin ra bên ngoài.
- **Giải pháp quản trị và kiểm soát an toàn**:
  - **[[Radar — Bảo mật, Rủi ro và Quản trị Tác nhân AI (AI Agents)|NVIDIA-Verified]] [[Radar — Tối ưu hóa và Công cụ bổ trợ cho AI Coding Agent|Agent Skills]]**: Cung cấp các hướng dẫn và kỹ năng được xác thực để các tổ chức hiểu và tin tưởng vào các hành động của [[Radar — Tác nhân AI và Khả năng Giải thích Mô hình|tác nhân AI]], thay vì chỉ dựa vào các rào chắn bảo mật lúc vận hành (runtime guardrails).
  - **[[Radar — Bảo mật, Rủi ro và Quản trị Tác nhân AI (AI Agents)|Antahkarana]]**: Một runtime mã nguồn mở áp dụng 7 cổng phát hành có thể chứng minh sai ([[Radar — An toàn AI, Vượt rào và Khả năng Giải thích|falsifiable release gates]]). Hệ thống sử dụng các token năng lực an toàn được kiểm tra nghiêm ngặt trên không gian trạng thái để đảm bảo các thay đổi chính sách tự động không gây nguy hiểm.
  - **PRISM**: Một đầu dò logistic chính quy hóa L2 hoạt động trên các trạng thái ẩn của LLM. PRISM đạt độ chính xác 86,2% - 87,7% trên SafeAgentBench và 99,6% trên PhysicalSafetyBench-1K trong việc phát hiện các chỉ dẫn ngôn ngữ có vẻ lành tính nhưng lại gây nguy hiểm khi thực thi trong thế giới vật lý (ví dụ: robot làm hỏng đồ vật).
- **Tối ưu hóa hiệu suất tác nhân**:
  - **SearchOS**: Khung cộng tác đa tác nhân giải quyết tình trạng lặp vô hạn khi tìm kiếm web bằng cách chuyển đổi tiến trình tìm kiếm ngầm định thành trạng thái chia sẻ rõ ràng (SOCM), giúp tối ưu hóa ngân sách tìm kiếm.
  - **NexForge**: Khung tổng hợp dữ liệu huấn luyện tác nhân theo phương pháp "yêu cầu trước" (requirement-first), giúp cải thiện điểm số của mô hình [[Radar — Xây dựng ngữ liệu tiền huấn luyện đa phương thức y sinh từ PubMed Central|Qwen3.5]]-35B trên [[Radar — Quản trị và Đánh giá AI (AI Governance & Evaluation)|Terminal-Bench]] 2.1 lên 75,3% và đạt 1585 Elo trên GDPval, vượt qua [[Radar — Tranh cãi về cam kết an toàn và tính minh bạch truyền thông của Anthropic|Claude Opus]] 4.6.
  - **[[Radar — AI trong Khoa học, Y tế và Đời sống|BrainPilot]]**: Hệ thống đa tác nhân mã nguồn mở hỗ trợ nghiên cứu khoa học não bộ. Hệ thống sử dụng tác nhân PI để điều phối các tác nhân chuyên gia, ghi lại mọi bước đi trong "Graph of Trace" và tích hợp tác nhân Auditor để kiểm tra tính xác thực của các tuyên bố khoa học.

---

## Nguồn (7)
- [[2026-07-20_radar_Connecting_AI_agents_to_outsid|Connecting AI agents to outside services explodes the risk radius]] · [link](https://www.theregister.com/ai-and-ml/2026/07/19/connecting-ai-agents-to-outside-services-explodes-the-risk-radius/5274640) · 📅 Sun, 19 Jul 2026 18:05:00 +0200
- [[2026-07-20_radar_NVIDIA-Verified_Agent_Skills_P|NVIDIA-Verified Agent Skills Provide Capability Governance for AI Agents]] · [link](https://developer.nvidia.com/blog/nvidia-verified-agent-skills-provide-capability-governance-for-ai-agents/feed/) · 📅 2026-07-19T15:29:53Z
- [[2026-07-18_radar_BrainPilot_Automating_Brain_Di|BrainPilot: Automating Brain Discovery with Agentic Research]] · [link](https://arxiv.org/abs/2607.15079) · 📅 Sat, 18 Jul 2026 00:00:00 -0400
- [[2026-07-18_radar_Falsifiable_Release_Gates_for_|Falsifiable Release Gates for Self-Improving Systems]] · [link](https://arxiv.org/abs/2607.13070) · 📅 Sat, 18 Jul 2026 00:00:00 -0400
- [[2026-07-18_radar_When_Words_Are_Safe_But_Action|When Words Are Safe But Actions Kill: Probing Physical Danger Beyond Text Safety in Hidden-State Risk Space]] · [link](https://arxiv.org/abs/2607.15218) · 📅 Sat, 18 Jul 2026 00:00:00 -0400
- [[2026-07-18_radar_NexForge_Scaling_Executable_Ag|NexForge: Scaling Executable Agent Tasks via Requirement-First Synthesis]] · [link](https://arxiv.org/abs/2607.14186) · 📅 Sat, 18 Jul 2026 00:00:00 -0400
- [[2026-07-18_radar_SearchOS-V1_Towards_Robust_Ope|SearchOS-V1: Towards Robust Open-Domain Information-Seeking Agent Collaboration]] · [link](https://arxiv.org/abs/2607.15257) · 📅 Sat, 18 Jul 2026 00:00:00 -0400

## Liên quan
- [[Radar — Đánh giá hiệu năng và Bảo mật cho AI Agent doanh nghiệp]]
- [[Radar — Giao thức MCP & Bảo mật cho AI Agent]]