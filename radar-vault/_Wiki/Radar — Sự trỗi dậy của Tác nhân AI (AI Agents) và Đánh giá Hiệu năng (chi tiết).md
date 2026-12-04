---
source_count: 10
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: '2026-08-06'
---

# Sự trỗi dậy của Tác nhân AI (AI Agents) và Đánh giá Hiệu năng — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Sự trỗi dậy của Tác nhân AI (AI Agents) và Đánh giá Hiệu năng]] · 10 nguồn · 🗓 2026-07-02

## Tổng hợp đầy đủ

- Lĩnh vực [[Radar — Tác nhân AI và Khả năng Giải thích Mô hình|tác nhân AI]] (AI Agents) đang chứng kiến sự phát triển mạnh mẽ từ ứng dụng thực tế đến các khung lý thuyết và [[Radar — Sự trỗi dậy của Tác nhân AI (AI Agents) và Đánh giá Hiệu năng|đánh giá hiệu năng]]:
  - **Ứng dụng thực tế:** [[Radar — Hạ tầng phần cứng, chip AI và các vấn đề năng lượng, môi trường|Google]] đã đưa tác nhân hỗ trợ cá nhân **Gemini Spark** lên hệ điều hành macOS dưới dạng thử nghiệm (beta) cho người dùng đăng ký gói Google AI Ultra tại Mỹ. Spark có khả năng tương tác trực tiếp với các tệp tin trên máy Mac, sắp xếp tài liệu, chuyển đổi hóa đơn thành bảng tính ngân sách và tích hợp sâu với Google Tasks và Google Keep.
  - **Đánh giá hiệu năng:** Microsoft và các cộng sự giới thiệu **PPT-Eval**, một bộ benchmark gồm 120 tác vụ thiết kế và chỉnh sửa slide PowerPoint được chia theo nhiều cấp độ khó. Kết quả đánh giá cho thấy các mô hình tiên tiến nhất hiện nay vẫn gặp nhiều khó khăn, trong đó Claude-4.5-Opus chỉ đạt tỷ lệ thành công 45% và điểm số thành phần trung bình là 57%.
  - **Tối ưu hóa quy trình kỹ thuật:** Hệ thống đa tác nhân phân cấp **HASTE** giải quyết vấn đề lãng phí tài nguyên tính toán của các tác nhân kỹ thuật bằng cách tổ chức kho kiến thức thành 3 tầng (toàn cầu, chuyên ngành, và theo cuộc thi). Trên benchmark MLE-Bench Lite (gồm 22 cuộc thi Kaggle), HASTE đạt tỷ lệ giành huy chương 77,3% khi sử dụng Claude Sonnet 4.6, đồng thời giảm 52% số lần lặp tinh chỉnh khi hệ thống tích lũy được trên 50 kỹ năng.
  - **Quản trị và An toàn:** Khung vận hành **AgentBound** giải quyết bài toán kiểm soát hành vi của tác nhân tự trị khi thực hiện các giao dịch tài chính hoặc truyền thông đại diện cho con người. Hệ thống đánh giá hành vi dựa trên ba nguồn thẩm quyền: ủy quyền, hiến pháp hành vi do chủ sở hữu ký, và hợp đồng hành vi tại chỗ, đồng thời xuất ra các biên lai quản trị được mã hóa để phục vụ việc kiểm toán độc lập. Ngoài ra, nghiên cứu **LabGuard** giới thiệu bộ công cụ chuyển đổi các quy tắc an toàn phòng thí nghiệm bằng ngôn ngữ tự nhiên thành các ràng buộc thực thi (runtime guards) cho các tác nhân robot sinh học, giúp giảm các sự cố mất an toàn từ 39,5% xuống còn 23.8%.
  - **Tương tác và Phản hồi:** Nghiên cứu **ReGRPO** cải thiện khả năng tự sửa lỗi của tác nhân sử dụng công cụ bằng cách huấn luyện chung các token phản hồi (reflection tokens) và hành động sửa lỗi thông qua thuật toán tối ưu hóa lợi thế nhóm. Trong khi đó, nghiên cứu **CoPref** và benchmark **CoShop** chỉ ra rằng các tác nhân hiện tại thường mặc định người dùng là chuyên gia và chỉ hỏi các câu làm rõ, thay vì chủ động giúp người dùng kiến tạo và định hình sở thích (preference construction) thông qua giải thích và ví dụ.
  - **Ứng dụng chuyên sâu:** **Embodied CAD** phát triển tác nhân LLM có khả năng tương tác với nhân hình học (geometric kernel) để thực hiện các tác vụ lắp ráp mô hình [[Radar — AI cho thiết kế kỹ thuật — điện tử công suất, máy thuỷ lực, vật liệu in|CAD tham số]] (B-Rep) phức tạp, sử dụng phản hồi từ bộ giải để sửa lỗi và [[Radar — Nghiên cứu AI- Hệ thống Agent, lập kế hoạch và chất lượng mã nguồn|lập kế hoạch]] dựng hình. Nghiên cứu **Ask the World Before Acting** đề xuất toán tử thăm dò môi trường có ngân sách (budgeted probing) để hiệu chuẩn lại mô hình thế giới (world model) của tác nhân, giúp giảm thiểu sai số tích lũy trong các kế hoạch dài hạn.

## Nguồn (10)
- [[2026-07-02_radar_Mastering_Agentic_Techniques_A|Mastering Agentic Techniques: AI Agent Reinforcement Learning]] · [link](https://developer.nvidia.com/blog/mastering-agentic-techniques-ai-agent-reinforcement-learning/feed/) · 📅 2026-07-01T17:18:56Z
- [[2026-07-02_radar_Gemini_Spark_Googles_agentic_a|Gemini Spark, Google’s agentic assistant, is now available on Mac]] · [link](https://techcrunch.com/2026/07/01/gemini-spark-googles-agentic-assistant-is-now-available-on-mac/) · 📅 Wed, 01 Jul 2026 14:20:19 +0000
- [[2026-07-02_radar_LabGuard_Grounding_Natural-Lan|LabGuard: Grounding Natural-Language Laboratory Rules into Runtime Guards for Embodied Laboratory Agents]] · [link](https://arxiv.org/abs/2606.31045) · 📅 Wed, 01 Jul 2026 00:00:00 -0400
- [[2026-07-02_radar_PPT-Eval_A_Benchmark_for_Compu|PPT-Eval: A Benchmark for Computer-Use Agents on PowerPoint Tasks]] · [link](https://arxiv.org/abs/2606.31154) · 📅 Wed, 01 Jul 2026 00:00:00 -0400
- [[2026-07-02_radar_AgentBound_Verifiable_Behavior|AgentBound: Verifiable Behavioral Governance for Autonomous AI Agents]] · [link](https://arxiv.org/abs/2606.30970) · 📅 Wed, 01 Jul 2026 00:00:00 -0400
- [[2026-07-02_radar_Why_Solve_It_Twice_Hierarchica|Why Solve It Twice? Hierarchical Accumulation of Skills for Transfer-Efficient ML Engineering]] · [link](https://arxiv.org/abs/2606.30911) · 📅 Wed, 01 Jul 2026 00:00:00 -0400
- [[2026-07-02_radar_Beyond_expert_users_agents_sho|Beyond expert users: agents should help users construct preferences, not just elicit them]] · [link](https://arxiv.org/abs/2606.30863) · 📅 Wed, 01 Jul 2026 00:00:00 -0400
- [[2026-07-02_radar_Ask_the_World_Before_Acting_Bu|Ask the World Before Acting: Budgeted Environment Probing for World-Model Calibration]] · [link](https://arxiv.org/abs/2606.31422) · 📅 Wed, 01 Jul 2026 00:00:00 -0400
- [[2026-07-02_radar_ReGRPO_Reflection-Augmented_Po|ReGRPO: Reflection-Augmented Policy Optimization for Tool-Using Agents]] · [link](https://arxiv.org/abs/2606.31392) · 📅 Wed, 01 Jul 2026 00:00:00 -0400
- [[2026-07-02_radar_Embodied_CAD_Solver-Grounded_L|Embodied CAD: Solver-Grounded LLM Agents for Parametric B-Rep Assembly Modeling]] · [link](https://arxiv.org/abs/2606.31252) · 📅 Wed, 01 Jul 2026 00:00:00 -0400

## Liên quan
- [[Radar — Đánh giá hiệu năng và Bảo mật cho AI Agent doanh nghiệp]]
- [[Radar — Giáo trình & Sách học về AI Agent]]
- [[Radar — Thảo luận, Triết lý & Góc nhìn về Trí tuệ Nhân tạo]]
- [[Radar — Nghiên cứu & Khung phát triển AI Agent]]
- [[Radar — Chiến lược AI của Apple tại thị trường Trung Quốc]]
- [[Radar — Góc nhìn Thực tế và Giai thoại ngành Công nghệ]]