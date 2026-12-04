---
source_count: 10
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
type: note
updated: 2026-07-17
---

# Phát triển Tác nhân AI (AI Agents) và Hệ thống tự trị — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Phát triển Tác nhân AI (AI Agents) và Hệ thống tự trị]] · 10 nguồn · 🗓 2026-07-17

## Tổng hợp đầy đủ

- **[[Radar — Kiến trúc và Khung phát triển AI Agent (Agent Frameworks)|Hermes Agent]] trên Vertu Alphafold**: Hãng điện thoại xa xỉ Vertu trang bị tác nhân Hermes Agent (xây dựng trên dự án mã nguồn mở Hermes) cho dòng máy Alphafold giá 6.880 USD. Tác nhân này được thiết kế riêng cho các CEO để phân tích tài liệu, bảng tính, hợp đồng, lên kế hoạch công tác và tự động chuyển giao yêu cầu cho trợ lý con người khi cần thiết thông qua các quy trình làm việc nhiều bước.
- **RxBrain - Nhận thức hiện thân**: RxBrain là mô hình nền tảng nhận thức hiện thân (embodied cognition) biểu diễn các kế hoạch dưới dạng một chuỗi lập trình duy nhất, nơi ngôn ngữ (cung cấp cấu trúc trừu tượng, ràng buộc) và trí tưởng tượng thị giác (dự đoán trạng thái thế giới vật lý tiếp theo) bổ trợ lẫn nhau. Dự án cũng giới thiệu RxBrain-Bench để đánh giá khả năng này.
- **ToolAnchor giải quyết quán tính hành vi**: Khi các tác nhân AI được bổ sung công cụ mới, chúng thường có xu hướng lặp lại thói quen cũ (quán tính hành vi). ToolAnchor giải quyết vấn đề này bằng cách chèn các ngữ cảnh phản thực tế tại các điểm quyết định quan trọng để kích hoạt khả năng tiềm ẩn của tác nhân, giúp cải thiện hiệu suất trên các tác vụ GAIA, BrowseComp và VDR-Bench.
- **Lỗ hổng trong Code World Models (CWM)**: Nghiên cứu chỉ ra rằng các mô hình thế giới bằng mã nguồn do LLM tổng hợp có thể đạt độ chính xác chuyển trạng thái 100% trên tập mẫu, nhưng vẫn thất bại khi vận hành thực tế (lên kế hoạch). Chỉ cần dưới 1% quy luật bị bỏ sót hoặc sai lệch (thường là các động lực cốt lõi) cũng đủ khiến hệ thống thất bại hoàn toàn. Lỗi này không thể khắc phục đơn thuần bằng cách thêm dữ liệu huấn luyện.
- **Các nghiên cứu tác nhân khác**:
  - *MemoHarness*: Khung tối ưu hóa lớp điều khiển bên ngoài ([[Radar — Agent tự cải thiện — tiến hoá harness và thiết kế agent tự động|harness]]) của tác nhân LLM bằng cách tự học hỏi từ các lần thực thi trước đó và lưu trữ vào ngân hàng kinh nghiệm.
  - *AdaTurn*: Khung tối ưu hóa tác nhân thị giác chủ động dưới các giới hạn lượt tương tác (rollout budget) khác nhau, tránh tình trạng bị ngắt quãng đột ngột (catastrophic truncation) bằng kỹ thuật Forced-Answer DAPO.
  - *Ego Scene Augmentation (ESA)*: Tăng cường khả năng nhận thức không gian góc nhìn thứ nhất (egocentric) cho các mô hình MLLM thông qua cấu trúc Ego-element Graph, giúp cải thiện đáng kể điểm số trên benchmark EgoTextVQA.
  - *Định hướng nghiên cứu tương tác*: Đề xuất chuyển dịch từ căn chỉnh tĩnh (static alignment) sang căn chỉnh tương tác và bổ trợ (interactive and complementary alignment) trong các quy trình làm việc giữa người và AI.
  - *Thử nghiệm xã hội mạng lưới với LLM*: Tái hiện thí nghiệm Mason-Watts với nhóm 16 tác nhân LLM, cho thấy hiệu ứng hiệu quả mạng lưới chỉ xuất hiện rõ rệt khi tác nhân được hướng dẫn ngẫu nhiên hóa lựa chọn ở vòng đầu tiên.
  - *[[Radar — Quản lý Cơ sở dữ liệu tích hợp AI và Giao thức MCP (AI-powered Databases &|MCP]] Server trong nghiên cứu lưới điện*: Đề xuất pypowsybl-[[Radar — Quản lý Cơ sở dữ liệu tích hợp AI và Giao thức MCP (AI-powered Databases &|mcp]], một giao diện dựa trên Giao thức bối cảnh mô hình ([[Radar — Các tiến bộ công nghệ, ứng dụng AI mới và hoạt động gọi vốn|Model Context Protocol]] - [[Radar — Quản lý Cơ sở dữ liệu tích hợp AI và Giao thức MCP (AI-powered Databases &|MCP]]) cho phép các [[Radar — Tác nhân AI và Khả năng Giải thích Mô hình|tác nhân AI]] tương tác trực tiếp với các công cụ mô phỏng lưới điện của các nhà vận hành hệ thống truyền tải (TSO).

## Nguồn (10)
- [[2026-07-17_radar_Vertu_wants_executives_to_pay_|Vertu wants executives to pay $6,880 for an AI agent — here’s how it actually performs]] · [link](https://techcrunch.com/2026/07/17/vertu-wants-executives-to-pay-6880-for-an-ai-agent-heres-how-it-actually-performs/) · 📅 Fri, 17 Jul 2026 22:55:09 +0000
- [[2026-07-17_radar_Align_AI_to_Dynamic_Human-AI_W|Align AI to Dynamic Human-AI Workflows]] · [link](https://arxiv.org/abs/2607.14240) · 📅 Fri, 17 Jul 2026 00:00:00 -0400
- [[2026-07-17_radar_Collaborative_Spatial_Learning|Collaborative Spatial Learning with Multi-LLM Agents in Networked Social Experiments]] · [link](https://arxiv.org/abs/2607.14574) · 📅 Fri, 17 Jul 2026 00:00:00 -0400
- [[2026-07-17_radar_ToolAnchor_Anchoring_Counterfa|ToolAnchor: Anchoring Counterfactual Context to Boost Agentic Tool-use Capability]] · [link](https://arxiv.org/abs/2607.14145) · 📅 Fri, 17 Jul 2026 00:00:00 -0400
- [[2026-07-17_radar_RxBrain_Embodied_Cognition_Fou|RxBrain: Embodied Cognition Foundation Model with Joint Language-Visual Reasoning and Imagination]] · [link](https://arxiv.org/abs/2607.14187) · 📅 Fri, 17 Jul 2026 00:00:00 -0400
- [[2026-07-17_radar_Orchestrating_Power_Grid_Studi|Orchestrating Power Grid Studies with Multi-Agent AI and MCP Servers]] · [link](https://arxiv.org/abs/2607.14158) · 📅 Fri, 17 Jul 2026 00:00:00 -0400
- [[2026-07-17_radar_MemoHarness_Agent_Harnesses_Th|MemoHarness: Agent Harnesses That Learn from Experience]] · [link](https://arxiv.org/abs/2607.14159) · 📅 Fri, 17 Jul 2026 00:00:00 -0400
- [[2026-07-17_radar_AdaTurn_Budget-Aware_Test-Time|AdaTurn: Budget-Aware Test-Time Scaling for Active Visual Perception Agents]] · [link](https://arxiv.org/abs/2607.14547) · 📅 Fri, 17 Jul 2026 00:00:00 -0400
- [[2026-07-17_radar_Reinforcing_Egocentric_Spatial|Reinforcing Egocentric Spatial Perception in Multimodal Large Language Models via Ego Scene Augmentation]] · [link](https://arxiv.org/abs/2607.14497) · 📅 Fri, 17 Jul 2026 00:00:00 -0400
- [[2026-07-17_radar_When_a_Verified_World_Model_St|When a Verified World Model Still Loses: Play-Adequacy vs Prediction-Accuracy in LLM-Synthesized Code World Models]] · [link](https://arxiv.org/abs/2607.14169) · 📅 Fri, 17 Jul 2026 00:00:00 -0400