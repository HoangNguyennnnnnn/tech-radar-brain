---
type: note
tags: [type/radar, domain/tech, radar-kind/xu-hướng, radar-detail]
updated: 2026-07-08
status: draft
source_count: 14
---

# Kỷ nguyên AI Agent & Ứng dụng di động tự trị — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Kỷ nguyên AI Agent & Ứng dụng di động tự trị]] · 14 nguồn · 🗓 2026-07-08

## Tổng hợp đầy đủ

Dưới đây là bản cập nhật note tổng hợp tin công nghệ, tích hợp toàn bộ thông tin cũ và mới một cách gọn gàng, đầy đủ:

*   **Xu hướng dịch chuyển công nghệ**: Làn sóng AI đang dịch chuyển mạnh mẽ từ các chatbot thông thường sang các tác tử AI (AI Agent) có khả năng tự hoạt động độc lập và phối hợp đa thiết bị.
*   **OpenClaw lên di động**: Tác nhân AI mã nguồn mở OpenClaw hiện đã có ứng dụng trên iOS và Android. Người dùng có thể kết nối điện thoại với OpenClaw Gateway để điều phối các tác nhân thực hiện các công việc từ lập trình đến lên kế hoạch ăn uống. OpenClaw từng gây sốt đầu năm nay với dự án MoltBook (mạng xã hội giả lập hoàn toàn bằng AI Agent). Người sáng lập Peter Steinberger đã gia nhập OpenAI vào tháng 2.
*   **Claude Sonnet 5 và các bước tiến của Anthropic**:
    *   Anthropic chính thức phát hành Claude Sonnet 5, định hình lại tiêu chuẩn năng lực tự trị (agentic) ở phân khúc tầm trung. Mô hình có thể tự lập kế hoạch, sử dụng các công cụ như trình duyệt và terminal để chạy độc lập. Sonnet 5 có hiệu năng gần bằng Opus 4.8 nhưng giá rẻ hơn: 2 USD/triệu token đầu vào và 10 USD/triệu token đầu ra (áp dụng đến 31/8, sau đó tăng lên 3 USD đầu vào). Đây hiện là mô hình mặc định cho các tài khoản Free và Pro.
    *   Anthropic cũng đưa tác tử **Claude Cowork** lên di động và web, cho phép người dùng chạy các tác vụ nền liên tục ngay cả khi đã đóng máy tính cá nhân.
    *   Đồng thời, hãng ra mắt **Claude Tag** tích hợp trực tiếp vào Slack như một đồng nghiệp AI.
*   **Bàn phím tích hợp AI của Acti**: Startup Acti tại Singapore do Young Wang sáng lập đã ra mắt bàn phím tích hợp AI Agent cho iOS và Android. Thay vì bắt người dùng chuyển đổi qua lại giữa các ứng dụng chatbot, Acti hoạt động như một lớp ngữ cảnh trực tiếp trên bàn phím, có thể đưa ra gợi ý nhà hàng hoặc hiển thị giá cổ phiếu theo thời gian thực ngay trong khung chat của bất kỳ ứng dụng nào.
*   **Nền kinh tế tác nhân của OKX**: Sàn giao dịch OKX ra mắt nền tảng OKX AI sau giai đoạn thử nghiệm beta với 50 nhà cung cấp dịch vụ. Nền tảng này cho phép các AI Agent tự tìm việc, thuê lẫn nhau, thanh toán tự động bằng stablecoin thông qua ví kỹ thuật số và xây dựng danh tiếng on-chain. CEO Star Xu tin rằng hạ tầng tài chính truyền thống được xây dựng cho con người, trong khi kỷ nguyên "nền kinh tế tác nhân" mới cần một hạ tầng riêng cho phần mềm tự trị.
*   **Figma thâu tóm Bud**: Figma đã thâu tóm Bud (startup được Y Combinator hậu thuẫn) nhằm đưa lớp mã hóa và tác tử AI đến gần hơn với khung vẽ (canvas) thiết kế của mình. Thương vụ này buộc dịch vụ cũ của Bud phải đóng cửa trước ngày 18/7.
*   **Kỳ lân pháp lý AI - Norm**: Startup Norm đã đạt danh hiệu kỳ lân sau vòng gọi vốn Series C trị giá 120 triệu USD do Khosla Ventures dẫn đầu. Norm xây dựng một văn phòng luật AI (Norm Law) sử dụng các tác tử AI tự phát triển, được giám sát bởi các luật sư là con người và tính phí dựa trên kết quả đầu ra thay vì tính giờ.
*   **NVIDIA Nemotron trong công nghiệp**: NVIDIA Nemotron được ứng dụng để xây dựng các tác tử phân tích cảnh báo máy móc, giúp kỹ thuật viên tự động truy xuất bối cảnh lịch sử và đưa ra khuyến nghị xử lý.
*   **Raven-Agent trong tài chính**: Raven-Agent xuất hiện như một tác tử giao dịch tự chủ đầu tiên trên các thị trường dự đoán, đạt tỷ suất lợi nhuận dương trong các thử nghiệm mô phỏng.
*   **Nghiên cứu học thuật về hệ thống tác tử**: Các nhà khoa học đang nỗ lực giải quyết các điểm yếu của hệ thống tác tử thông qua các nghiên cứu mới:
    *   Nghiên cứu *"Biological Motifs for Agentic Control"*: Đề xuất áp dụng các cấu trúc điều khiển từ sinh học hệ thống (như vòng phản hồi, hệ miễn dịch thích ứng) để ngăn chặn tình trạng lặp vô hạn và ảo tưởng của AI.
    *   Nghiên cứu *APeB*: Giới thiệu một bộ khung đánh giá khả năng cá nhân hóa của tác tử khi đối mặt với các truy vấn mơ hồ của người dùng, chỉ ra rằng các mô hình hiện tại vẫn gặp khó khăn trong việc khai thác lịch sử tương tác nếu không có các module tinh chỉnh chuyên dụng.
    *   Nghiên cứu về *"Auditing Policy Repair"* (bài 28) và thuật toán *ProGPO* (bài 37): Tập trung vào việc tối ưu hóa chính sách ra quyết định của tác tử thông qua học tăng cường cấp độ bước (step-level RL).

## Nguồn (14)
- [[2026-07-08_radar_Building_an_Analysis_AI_Agent_|Building an Analysis AI Agent for Industrial Alarm Management with NVIDIA Nemotron]] · [link](https://developer.nvidia.com/blog/building-an-analysis-ai-agent-for-industrial-alarm-management-with-nvidia-nemotron/feed/) · 📅 2026-07-07T22:10:45Z
- [[2026-07-08_radar_Figma_acquires_team_behind_a_v|Figma acquires team behind a vibe-coding app]] · [link](https://techcrunch.com/2026/07/07/figma-acquires-team-behind-a-vibe-coding-app/) · 📅 Tue, 07 Jul 2026 18:37:01 +0000
- [[2026-07-08_radar_Claude_Cowork_expands_to_mobil|Claude Cowork expands to mobile and web]] · [link](https://techcrunch.com/2026/07/07/the-coding-agent-wars-are-spilling-into-the-rest-of-the-office-claude-cowork/) · 📅 Tue, 07 Jul 2026 16:27:18 +0000
- [[2026-07-08_radar_AI_law_startup_Norm_raises_120|AI law startup Norm raises $120M, hits unicorn valuation]] · [link](https://techcrunch.com/2026/07/07/ai-law-startup-norm-raises-120m-hits-unicorn-valuation/) · 📅 Tue, 07 Jul 2026 14:35:42 +0000
- [[2026-07-08_radar_When_Aggregate_Alignment_Misle|When Aggregate Alignment Misleads: Auditing Policy Repair Without Per-State Expert Actions]] · [link](https://arxiv.org/abs/2607.03386) · 📅 Tue, 07 Jul 2026 00:00:00 -0400
- [[2026-07-08_radar_Progress-_and_Reliability-Orie|Progress- and Reliability-Oriented Group Policy Optimization for Agentic Reinforcement Learning]] · [link](https://arxiv.org/abs/2607.04242) · 📅 Tue, 07 Jul 2026 00:00:00 -0400
- [[2026-07-08_radar_Beyond_Forecasting_The_Belief-|Beyond Forecasting: The Belief-to-Trade Layer in Prediction-Market Agents]] · [link](https://arxiv.org/abs/2607.03015) · 📅 Tue, 07 Jul 2026 00:00:00 -0400
- [[2026-07-08_radar_Biological_Motifs_for_Agentic_|Biological Motifs for Agentic Control]] · [link](https://arxiv.org/abs/2607.04240) · 📅 Tue, 07 Jul 2026 00:00:00 -0400
- [[2026-07-08_radar_APeB_Benchmarking_Personalizat|APeB: Benchmarking Personalization Ability of Large Language Model Agents]] · [link](https://arxiv.org/abs/2607.03162) · 📅 Tue, 07 Jul 2026 00:00:00 -0400
- [[2026-07-01_radar_OpenClaw_is_finally_available_|OpenClaw is finally available on Android and iOS]] · [link](https://techcrunch.com/2026/06/30/openclaw-is-finally-available-on-android-and-ios/) · 📅 Tue, 30 Jun 2026 21:53:28 +0000
- [[2026-07-01_radar_Anthropic_launches_Claude_Sonn|Anthropic launches Claude Sonnet 5 as a cheaper way to run agents]] · [link](https://techcrunch.com/2026/06/30/anthropic-launches-claude-sonnet-5-as-a-cheaper-way-to-run-agents/) · 📅 Tue, 30 Jun 2026 18:00:00 +0000
- [[2026-07-01_radar_Claude_Sonnet_5|Claude Sonnet 5]] · [link](https://www.anthropic.com/news/claude-sonnet-5) · 📅 Tue, 30 Jun 2026 17:59:52 +0000
- [[2026-07-01_radar_Acti_puts_AI_agents_directly_i|Acti puts AI agents directly into your smartphone keyboard]] · [link](https://techcrunch.com/2026/06/30/acti-puts-ai-agents-directly-into-your-smartphone-keyboard/) · 📅 Tue, 30 Jun 2026 17:52:46 +0000
- [[2026-07-01_radar_Crypto_exchange_OKX_wants_AI_a|Crypto exchange OKX wants AI agents to hire and pay each other]] · [link](https://techcrunch.com/2026/06/30/crypto-exchange-okx-wants-ai-agents-to-hire-and-pay-each-other/) · 📅 Tue, 30 Jun 2026 09:00:00 +0000
