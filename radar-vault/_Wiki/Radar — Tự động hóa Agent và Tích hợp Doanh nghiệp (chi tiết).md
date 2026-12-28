---
type: note
tags: [type/radar, domain/tech, radar-kind/thông-tin, radar-detail]
updated: 2026-12-28
status: draft
source_count: 44
---

# Tự động hóa Agent và Tích hợp Doanh nghiệp — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Tự động hóa Agent và Tích hợp Doanh nghiệp]] · 44 nguồn · 🗓 2026-12-28

## Tổng hợp đầy đủ

# TỔNG HỢP TIN CÔNG NGHỆ: SỰ PHÁT TRIỂN CỦA AI AGENT TRONG DOANH NGHIỆP

*   **Xu hướng chung & Số liệu thực tế:** 
    *   Các ứng dụng [[AI Agent]] trong môi trường doanh nghiệp đang dịch chuyển mạnh mẽ từ mô hình tương tác dạng chat đơn thuần / phản hồi thụ động sang sử dụng hệ thống [[AI Agent]] tự điều hành, chủ động tương tác, chia sẻ quy trình và thực hiện các tác vụ phức tạp.
    *   Năm 2026 đánh dấu sự chuyển dịch sang "Agentic Enterprise" (doanh nghiệp vận hành bằng [[AI Agent]]), nơi các agent không còn chỉ là chatbot mà đã có khả năng điều khiển giao diện phần mềm (như Skydive của OpenAI), tự động hóa quy trình làm việc phức tạp và phối hợp theo nhóm.
    *   Dữ liệu từ OpenAI cho thấy tỷ lệ token đầu ra được tạo bởi các agent ở khách hàng doanh nghiệp đã tăng từ 38% (tháng 5/2026) lên 76% (tháng 11/2026). Tất cả các ngành được theo dõi đều ghi nhận agent chiếm hơn một nửa lượng token đầu ra, dẫn đầu là ngành sản xuất (82%) và tài chính/bảo hiểm (62%).
    *   Hệ sinh thái AI đang chuyển dịch từ các chatbot đơn thuần sang các "AI Agent" có khả năng thực thi tác vụ thực tế. Cộng đồng phát triển đang tạo ra các "Skill" (kỹ năng) cho agent, cho phép chúng điều khiển máy tính, chỉnh sửa video (như dự án của Li Shanglong), hoặc thực hiện các tác vụ kỹ thuật chuyên sâu.
    *   Người dùng vẫn phản hồi trái chiều về độ tin cậy và tính "thú vị" của các sản phẩm do AI tạo ra, cho thấy sự cần thiết của việc giám sát và can thiệp từ con người.

*   **Anthropic:** 
    *   Ra mắt trang "Explore" dành cho khách hàng Team và Enterprise, cho phép nhân viên tìm kiếm, sao chép và tùy biến các bảng điều khiển, máy tính hoặc ứng dụng nhỏ (Artifacts) do Claude tạo ra.
    *   Tính đến tháng 10/2026, ghi nhận có tới 43.000 agent hoạt động song song so với 5.300 nhân viên. Thời lượng và độ phức tạp của nhiệm vụ giao cho agent tăng mạnh: tỷ lệ sản lượng dành cho các tác vụ kéo dài trên một tuần làm việc của con người tăng từ 4% (tháng 3) lên 70% (tháng 10).
    *   Giới thiệu chỉ số "Team scaling factor" (từ 0,38 đến 0,91 qua 14 bài kiểm tra), chứng minh tính hiệu quả của mô hình phối hợp đa agent: đội 100 agent đạt 95% điểm số mục tiêu nhanh gấp 10 lần đội 10 agent nhưng chi phí token chỉ tăng 1,14 lần. Khả năng này đã được thử nghiệm thực tế trong thiết kế thuốc chống thể và điều khiển kính hiển vi quan sát sinh học.
    *   Phối hợp cùng Arm phát triển giải pháp MHS (Model Hardware Standard), mở rộng khả năng cho phép các AI agent điều khiển trực tiếp các thiết bị vật lý.
    *   Dẫn đầu với dòng model 5.6, tập trung mạnh vào khả năng lập trình và suy luận không gian, với chi phí vận hành thấp hơn đáng kể.

*   **[[NVIDIA]]:**
    *   Phát triển các khung làm việc (framework) như OpenShell và NeMo Relay, tập trung vào tính bền vững, khả năng kiểm toán và bảo mật cho các agent vận hành trong môi trường mô phỏng hoặc thực tế.

*   **Google:** 
    *   Cho phép các trợ lý Gemini Team Minis sở hữu tài khoản Google Workspace độc lập. Điều này giúp AI có thể tham gia vào các tài liệu làm việc chung như một cộng sự mà vẫn duy trì ranh giới bảo mật, không tự động truy cập vào thông tin cá nhân riêng tư của nhân viên khác.

*   **IBM:** 
    *   Các nhà nghiên cứu ra mắt mô hình kiến trúc CUGA Agent với khả năng vận hành dựa trên tín hiệu sự kiện (event-driven). Ví dụ ứng dụng GitHub Watcher có thể tự động "thức dậy" định kỳ, quét các pull request/issue trên GitHub và chủ động gửi báo cáo tổng hợp vào kênh Discord của nhóm phát triển mà không cần bất kỳ ai nhập câu lệnh kích hoạt.

*   **Hạ tầng và quản trị:** 
    *   Các nhà cung cấp hạ tầng như AWS đang tập trung vào việc giải quyết vấn đề "chi phí không thể dự đoán" và "[[Radar — Quản trị và an toàn AI|rủi ro]] dữ liệu cũ" thông qua các công cụ quản trị tập trung.
    *   Tăng cường các giải pháp kỹ thuật (như OpenShell, NeMo Relay) nhằm đảm bảo tính bền vững, khả năng kiểm toán và bảo mật cho mô hình agent trong môi trường doanh nghiệp.
    *   Các nền tảng như Lody (workspace cho agent) và Future AGI (hạ tầng đánh giá và cải thiện agent) cho thấy nhu cầu quản lý vòng đời của agent đang trở nên cấp thiết.

## Nguồn (44)
- [[2026-12-28_radar_Claude_Sonnet_56_Becomes_the_D|Claude Sonnet 5.6 Becomes the Default Free Model: What More Can Users do with It?]] · [link](https://digestai.news/story/claude-sonnet-5-6-becomes-the-default-free-model-what-more-can-users-d?utm_source=rss) · 📅 Wed, 23 Dec 2026 12:00:00 GMT
- [[2026-12-28_radar_LodyAILody|LodyAI/Lody]] · [link](https://github.com/LodyAI/Lody)
- [[2026-12-28_radar_Anthropic_ships_Claude_Opus_56|Anthropic ships Claude Opus 5.6 and Sonnet 5.6 with updated coding benchmark claims]] · [link](https://digestai.news/story/anthropic-ships-claude-opus-5-6-and-sonnet-5-6-with-updated-coding-ben?utm_source=rss) · 📅 Wed, 23 Dec 2026 07:42:00 GMT
- [[2026-12-28_radar_Zdnet_reviews_popular_AI_tools|Zdnet reviews popular AI tools and experiments of 2026]] · [link](https://digestai.news/story/zdnet-reviews-popular-ai-tools-and-experiments-of-2026?utm_source=rss) · 📅 Fri, 25 Dec 2026 04:00:00 GMT
- [[2026-12-28_radar_OpenAI_unveils_Ada_model_in_Pr|OpenAI unveils Ada model in Project Voyager and Anthropic restricts Claude 5.6]] · [link](https://digestai.news/story/openai-unveils-ada-model-in-project-voyager-and-anthropic-restricts-cl?utm_source=rss) · 📅 Sun, 27 Dec 2026 02:46:00 GMT
- [[2026-12-28_radar_AI_tools_enable_vibe_printing_|AI tools enable 'vibe printing' of custom objects at home]] · [link](https://digestai.news/story/ai-tools-enable-vibe-printing-for-home-3d-manufacturing?utm_source=rss) · 📅 Sun, 27 Dec 2026 11:00:00 GMT
- [[2026-12-28_radar_Creators_build_games_in_hours_|Creators build games in hours with Claude Opus 5.6, Reddit users skeptical]] · [link](https://digestai.news/story/creators-build-games-in-hours-with-claude-opus-5-6-reddit-users-skepti?utm_source=rss) · 📅 Wed, 23 Dec 2026 08:10:00 GMT
- [[2026-12-28_radar_lusor-ailusor|lusor-ai/lusor]] · [link](https://github.com/lusor-ai/lusor)
- [[2026-12-28_radar_DenisSergeevitchex-ussr-kinshi|DenisSergeevitch/ex-ussr-kinship-research]] · [link](https://github.com/DenisSergeevitch/ex-ussr-kinship-research)
- [[2026-12-27_radar_future-agifuture-agi|future-agi/future-agi]] · [link](https://github.com/future-agi/future-agi)
- [[2026-12-28_radar_lishanglong90koubou-video-edit|lishanglong90/koubou-video-edit]] · [link](https://github.com/lishanglong90/koubou-video-edit) · 📅 2026-12-26T19:41:05Z
- [[2026-12-28_radar_danielwh2improve|danielwh2/improve]] · [link](https://github.com/danielwh2/improve) · 📅 2026-12-26T01:00:09Z
- [[2026-12-28_radar_SSS-SunshineQwenDive|SSS-Sunshine/QwenDive]] · [link](https://github.com/SSS-Sunshine/QwenDive) · 📅 2026-12-26T10:37:48Z
- [[2026-12-28_radar_inclusionAIAgent-Venus-35BA3B_|inclusionAI/Agent-Venus-35BA3B — model image-text-to-text đang nổi trên Hugging Face]] · [link](https://huggingface.co/inclusionAI/Agent-Venus-35BA3B) · 📅 2026-12-22T08:24:24.000Z
- [[2026-12-28_radar_SiddDevZlaunch-video-skill|SiddDevZ/launch-video-skill]] · [link](https://github.com/SiddDevZ/launch-video-skill) · 📅 2026-12-26T12:53:40Z
- [[2026-12-18_radar_Anthropic_adds_quick_write_dic|Anthropic adds quick write dictation across desktop apps]] · [link](https://www.aiaffairs.com/technology/anthropic-quick-write-desktop-dictation-voice/) · 📅 Thu, 17 Dec 2026 21:05:55 +0000
- [[2026-12-18_radar_Anthropic_adds_quick_write_and|Anthropic adds quick write and live translation features to Claude desktop and mobile]] · [link](https://digestai.news/story/anthropic-adds-quick-write-and-live-translation-features-to-claude-des?utm_source=rss) · 📅 Thu, 17 Dec 2026 19:25:02 GMT
- [[2026-12-18_radar_Perplexity_releases_coding_age|Perplexity releases coding agent for local, remote and cloud use]] · [link](https://digestai.news/story/perplexity-releases-coding-agent-for-local-remote-and-cloud-use?utm_source=rss) · 📅 Thu, 17 Dec 2026 21:20:00 GMT
- [[2026-12-18_radar_BlinkAgent_Rethinking_On-Devic|BlinkAgent: Rethinking On-Device VLM Inference for Low-Latency Mobile GUI Agents]] · [link](https://arxiv.org/abs/2612.26032) · 📅 Thu, 17 Dec 2026 00:00:00 -0500
- [[2026-12-18_radar_Controlling_and_Tracing_Durabl|Controlling and Tracing Durable Simulation Agents with OpenShell and NVIDIA NeMo Relay]] · [link](https://developer.nvidia.com/blog/controlling-and-tracing-durable-simulation-agents-with-nvidia-openshell-and-nvidia-nemo-relay/) · 📅 2026-12-17T21:44:29Z
- [[2026-12-18_radar_Ground_Agents_in_Business_Cont|Ground Agents in Business Context with NVIDIA Auto-Ontology]] · [link](https://developer.nvidia.com/blog/ground-agents-in-business-context-with-nvidia-auto-ontology/) · 📅 2026-12-16T22:54:13Z
- [[2026-12-18_radar_Ramp_raises_3B_at_78B_valuatio|Ramp raises $3B at $78B valuation to build AI tools]] · [link](https://digestai.news/story/ramp-raises-3b-at-78b-valuation-to-build-ai-tools?utm_source=rss) · 📅 Wed, 16 Dec 2026 17:09:05 GMT
- [[2026-12-18_radar_Execs_New_Playbook_AI_Agents_f|Execs' New Playbook: AI Agents for Digital Labor]] · [link](https://digestai.news/story/execs-new-playbook-ai-agents-for-digital-labor?utm_source=rss) · 📅 Wed, 16 Dec 2026 15:18:46 GMT
- [[2026-12-18_radar_JPMorgan_rolls_out_more_than_2|JPMorgan rolls out more than 25 AI agents to nearly 11,000 advisers]] · [link](https://www.aiaffairs.com/corporate/jpmorgan-wealth-advisers-25-ai-agents/) · 📅 Thu, 17 Dec 2026 17:55:55 +0000
- [[2026-12-18_radar_Nexosai_Survey_Finds_One_in_Si|Nexos.ai Survey Finds One in Six Workers Use Own AI Agents]] · [link](https://digestai.news/story/nexos-ai-survey-finds-one-in-six-workers-use-own-ai-agents?utm_source=rss) · 📅 Wed, 16 Dec 2026 15:46:44 GMT
- [[2026-12-18_radar_Meta_opens_the_voice_model_beh|Meta opens the voice model behind Muse to outside app developers]] · [link](https://www.aiaffairs.com/technology/meta-muse-voice-model-developers-api/) · 📅 Thu, 17 Dec 2026 20:45:55 +0000
- [[2026-12-18_radar_Meta_expands_Muse_personal_AI_|Meta expands Muse personal AI agent to Israel]] · [link](https://digestai.news/story/meta-expands-muse-personal-ai-agent-to-israel?utm_source=rss) · 📅 Thu, 17 Dec 2026 08:41:06 GMT
- [[2026-12-18_radar_Anthropic_and_Arm_extend_AI_ag|Anthropic and Arm extend AI agent standard to chips and robots]] · [link](https://digestai.news/story/anthropic-expands-model-hardware-standard-with-arm?utm_source=rss) · 📅 Wed, 16 Dec 2026 00:00:00 GMT
- [[2026-12-18_radar_ExtraHops_Kanaiya_Vasani_outli|ExtraHop’s Kanaiya Vasani outlines AI-driven SOC redesign for machine-speed threats]] · [link](https://digestai.news/story/extrahops-kanaiya-vasani-outlines-ai-driven-soc-redesign-for-machine-s?utm_source=rss) · 📅 Wed, 16 Dec 2026 16:24:01 GMT
- [[2026-12-17_radar_OpenAI_says_agents_made_76_of_|OpenAI says agents made 76% of enterprise output tokens in November 2026]] · [link](https://www.aiaffairs.com/corporate/openai-agentic-tools-enterprise-output-november-2026/) · 📅 Wed, 16 Dec 2026 13:45:55 +0000
- [[2026-12-17_radar_Anthropic_has_43000_AI_agents_|😺 Anthropic has 43,000 AI agents at work]] · [link](https://www.theneuron.ai/newsletter/anthropic-has-43-000-ai-agents-at-work/) · 📅 2026-12-16T09:30:16.909Z
- [[2026-12-17_radar_Everything_That_Happened_in_AI|Everything That Happened in AI Today (Wednesday, December 16, 2026)]] · [link](https://www.theneuron.ai/digest/everything-that-happened-in-ai-today-december-16-2026/) · 📅 2026-12-15T16:00:00.000Z
- [[2026-12-17_radar_Anthropic_reports_43000_agents|Anthropic reports 43,000 agents outnumber employees 8-to-1 and speed research]] · [link](https://digestai.news/story/anthropic-reports-43-000-agents-outnumber-employees-8-to-1-and-speed-r?utm_source=rss) · 📅 Tue, 15 Dec 2026 00:00:00 GMT
- [[2026-12-16_radar_OpenAI_report_gap_between_typi|OpenAI report: gap between typical and frontier firms in AI usage widened in 2026]] · [link](https://digestai.news/story/openai-report-gap-between-typical-and-frontier-firms-in-ai-usage-widen?utm_source=rss) · 📅 Tue, 15 Dec 2026 06:00:00 GMT
- [[2026-12-16_radar_Anthropic_says_43000_agents_ra|Anthropic says 43,000 agents ran at once; it had 5,300 staff]] · [link](https://www.aiaffairs.com/news/anthropic-43000-ai-agents-5300-staff/) · 📅 Tue, 15 Dec 2026 15:05:56 +0000
- [[2026-12-16_radar_OpenAI_rolls_out_Skydive_for_C|OpenAI rolls out Skydive for ChatGPT to control computers via live video]] · [link](https://digestai.news/story/openai-rolls-out-skydive-for-chatgpt-to-control-computers-via-live-vid?utm_source=rss) · 📅 Mon, 14 Dec 2026 20:08:32 GMT
- [[2026-12-16_radar_OpenAI_merges_ChatGPT_Work_int|OpenAI merges ChatGPT Work into regular chat, sharing token limits with Codex]] · [link](https://digestai.news/story/openai-merges-chatgpt-work-into-regular-chat-sharing-token-limits-with?utm_source=rss) · 📅 Mon, 14 Dec 2026 19:48:19 GMT
- [[2026-12-16_radar_AWS_announces_Bedrock_AgentCor|AWS announces Bedrock, AgentCore and Strands to cut AI agent costs and risks]] · [link](https://digestai.news/story/aws-announces-bedrock-agentcore-and-strands-to-cut-ai-agent-costs-and?utm_source=rss) · 📅 Mon, 14 Dec 2026 18:44:07 GMT
- [[2026-12-16_radar_Google_launches_Gemini_agent_f|Google launches Gemini agent for US, Canada, Australia, South Korea]] · [link](https://digestai.news/story/google-launches-gemini-agent-for-us-canada-australia-south-korea?utm_source=rss) · 📅 Mon, 14 Dec 2026 17:00:00 GMT
- [[2026-12-16_radar_PylTech_automated_project_deli|Pyl.Tech automated project delivery governance with the Gemini agent, case study says]] · [link](https://digestai.news/story/pyl-tech-automated-project-delivery-governance-with-the-gemini-agent-c?utm_source=rss) · 📅 Mon, 14 Dec 2026 14:00:00 GMT
- [[2026-12-16_radar_Google_Cloud_details_approach_|Google Cloud details approach to preventing stale data errors in autonomous AI agents]] · [link](https://digestai.news/story/google-cloud-details-approach-to-preventing-stale-data-errors-in-auton?utm_source=rss) · 📅 Mon, 14 Dec 2026 13:00:00 GMT
- [[2026-12-10_radar_Anthropic_adds_Explore_so_team|Anthropic adds Explore so teams can find and reuse Claude artifacts]] · [link](https://www.aiaffairs.com/technology/anthropic-explore-claude-artifacts-company-sharing/) · 📅 Thu, 10 Dec 2026 04:50:56 +0000
- [[2026-12-10_radar_Googles_New_Gemini_Minis_Can_H|Google’s New Gemini Minis Can Have Their Own Work Accounts]] · [link](https://www.theneuron.ai/news/google-gemini-minis-workspace-accounts/) · 📅 2026-12-10T07:30:00.000Z
- [[2026-12-10_radar_Agents_That_Wake_Up_How_CUGA_L|Agents That Wake Up: How CUGA Listens, Acts and Reports Back]] · [link](https://huggingface.co/blog/ibm-research/cuga-agents-that-wake-up) · 📅 Wed, 09 Dec 2026 17:04:49 GMT
