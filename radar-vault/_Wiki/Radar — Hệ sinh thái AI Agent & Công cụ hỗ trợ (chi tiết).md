---
source_count: 67
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-12-26
---

# Hệ sinh thái AI Agent & Công cụ hỗ trợ — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Hệ sinh thái AI Agent & Công cụ hỗ trợ]] · 67 nguồn · 🗓 2026-12-26

## Tổng hợp đầy đủ

# BẢN TỔNG HỢP TIN CÔNG NGHỆ: AI AGENT & HỆ SINH THÁI LÀM VIỆC

Các dự án trong danh sách này tập trung vào việc biến AI từ một chatbot đơn thuần thành các "nhân viên số", "đồng nghiệp" hoặc "thành viên" trong nhóm làm việc có khả năng thực thi công việc thực tế và có vai trò cụ thể. Các nền tảng này định nghĩa lại cách con người tương tác với AI, chuyển dịch từ các khung chat đơn lẻ sang các hệ thống vận hành (Agent OS) và không gian làm việc (workspace) có khả năng truy cập tệp tin, ghi nhớ, thực thi lệnh Bash, quản lý dự án và đảm nhận các tác vụ dài hạn.

*   **Quản lý bộ nhớ, kỹ năng và môi trường làm việc ([[Radar — Tự động hóa Agent và Tích hợp Doanh nghiệp|Workspace]] & Terminal):**
    *   **[[Radar — Quản lý Kỹ năng (Skills) & Bộ nhớ (Context-Memory) cho AI Agent|OpenViking]]**, **[[Radar — Quản lý Kỹ năng (Skills) & Bộ nhớ (Context-Memory) cho AI Agent|OpenSpace]]**, **[[Radar — Tối ưu Context & Quản lý Mã nguồn Cho LLM|dsh-context]]** và **[[Radar — Kỹ năng và Công cụ Tích hợp cho AI Agent|obsidian]]-second-brain**: Cung cấp lớp quản lý ngữ cảnh, bộ nhớ dài hạn và kỹ năng, cho phép Agent tự học, tiến hóa qua từng tác vụ và cùng truy cập vào một kho tri thức chung.
    *   *Itsaplan*, **[[Radar — Môi trường Workspace & CLI Đa tác vụ cho AI Agent|PilotDeck]]**, **Ghostex** và *OpenBot*: Cung cấp môi trường [[Radar — Tự động hóa Agent và Tích hợp Doanh nghiệp|workspace]] native và quản lý dự án, nơi AI có quyền hạn, vai trò cụ thể trong nhóm làm việc; hỗ trợ ghi nhớ, quản lý tệp tin, thực thi lệnh Bash và đảm nhận các tác vụ dài hạn.
    *   **[[Radar — Hạ tầng Điều phối, Định tuyến và Quản lý Bối cảnh Agent|herdr]]**: Công cụ quản lý terminal chuyên biệt cho agent.
    *   **Cindy** và **LibreChat**: Các nền tảng cung cấp môi trường vận hành (Agent OS) cho phép AI tương tác sâu với hệ thống.
    *   **Agent HUD**: Công cụ giám sát hàng chục phiên làm việc của agent cùng lúc.
    *   **CompanyOS**: Dự án hướng tới xây dựng hệ điều hành hoàn chỉnh cho các doanh nghiệp vận hành bằng AI.

*   **Điều phối, kết nối và hạ tầng cho Agent:**
    *   **[[Radar — Công cụ lập trình, Harness & Quản lý Token cho AI Coding Agent|Ruflo]]**, **[[Radar — Quản lý Kỹ năng (Skills) & Bộ nhớ (Context-Memory) cho AI Agent|AG Kit]]**, *HarnessRouter*, *[[Radar — Hạ tầng & Gateway cho LLM|SMG]]* (Shepherd Model Gateway) và *Otari*: Đóng vai trò là lớp hạ tầng và "hệ thần kinh" điều phối các [[Radar — Hệ đa agent — điều phối, quản trị, thông đồng và đánh giá|swarm]] (bầy) Agent làm việc song song, hỗ trợ kết nối nhiều mô hình và hạ tầng agent.
    *   *[[Radar — Môi trường & Công cụ Điều phối Coding Agent|Codync]]* và *OpenClaude*: Cho phép người dùng kết nối nhiều loại agent (Claude, Codex, Gemini, Grok) vào một giao diện thống nhất, hỗ trợ làm việc trên nhiều thiết bị.
    *   **Claude Code**, **Cursor**, và **Codex**: Các agent và công cụ chuyên biệt được tích hợp sâu vào quy trình làm việc để thực hiện các tác vụ lập trình.
    *   **Phone Harness** và **ARTEMIS**: Giải pháp cho phép agent điều khiển thiết bị di động ngoại vi (Android/iOS) để thực hiện các tác vụ thực tế.
    *   **nao** và **Decepticon**: Các agent thực hiện tác vụ chuyên biệt như phân tích dữ liệu (nao) và hacking (Decepticon).
    *   **Onlook**: Công cụ thiết kế giao diện trực quan bằng code.
    *   **e2e**: Framework hỗ trợ tự động hóa việc kiểm thử bằng ngôn ngữ tự nhiên.

*   **Tiêu chuẩn hóa, tối ưu hóa và quản trị:**
    *   **Tiêu chuẩn hóa kỹ năng (Agent Skills):** Các dự án như *Agent Skills* (agentskills.io) và *[[Radar — Hệ sinh thái Kỹ năng và Quản lý Kỹ năng cho AI Agent|Skill Recorder]]* của Microsoft đang tạo ra một ngôn ngữ chung để "dạy" AI các quy trình cụ thể, áp dụng trong nhiều lĩnh vực như thiết kế (Huashu Design, Hallmark), nghiên cứu mạng xã hội (ScrapeCreators) và tác vụ văn phòng (GenOffice).
    *   **Tiêu chuẩn MCP (Model Context Protocol):** Trở thành tiêu chuẩn kết nối cốt lõi (được hỗ trợ bởi các hạ tầng như HarnessRouter, SMG, Otari), cho phép các mô hình LLM/agent truy cập an toàn vào dữ liệu cục bộ, cơ sở dữ liệu (Firebase, Medusa), công cụ lập trình, hệ thống tệp tin và ứng dụng văn phòng (GenOffice) để thực hiện tác vụ chuyên biệt.
    *   Tối ưu hóa token (như **jCodeMunch**): Trở thành ưu tiên hàng đầu để [[Radar — Xu hướng đầu tư, kinh doanh và triển khai AI trong doanh nghiệp|triển khai AI trong doanh nghiệp]].
    *   Khung quản trị ([[Radar — Hệ sinh thái AI Agent & Công cụ hỗ trợ|Governance]]): Đảm bảo Agent không thực hiện các lệnh nguy hiểm (như xóa file hệ thống).

*   **Xu hướng triển khai:**
    *   **Tự lưu trữ (Self-hosted)**: Xu hướng chung nhằm đảm bảo quyền riêng tư dữ liệu và kiểm soát chi phí vận hành cho các hệ thống [[AI Agent]].
    *   **Local-first & Code-first**: [[Radar — Xu hướng Phát triển, Hiệu năng và Ứng dụng Mô hình AI (LLM)|Xu hướng phát triển]] chủ đạo, ưu tiên khả năng vận hành cục bộ và tích hợp sâu vào mã nguồn.

## Nguồn (67)
- [[2026-12-26_radar_AgentlyLabsOpenFactory|AgentlyLabs/OpenFactory]] · [link](https://github.com/AgentlyLabs/OpenFactory) · 📅 2026-12-24T15:28:49Z
- [[2026-12-26_radar_wanshuiyinAuto-claude-code-res|wanshuiyin/Auto-claude-code-research-in-sleep]] · [link](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep)
- [[2026-12-26_radar_kortix-aiCompanyOS|kortix-ai/CompanyOS]] · [link](https://github.com/kortix-ai/CompanyOS)
- [[2026-12-26_radar_jazzenchenagent-hud-open|jazzenchen/agent-hud-open]] · [link](https://github.com/jazzenchen/agent-hud-open)
- [[2026-12-25_radar_adaptyteampaywall-expert|adaptyteam/paywall-expert]] · [link](https://github.com/adaptyteam/paywall-expert) · 📅 2026-12-24T01:17:11Z
- [[2026-12-26_radar_ConnorAILaurentPawMuse|ConnorAILaurent/PawMuse]] · [link](https://github.com/ConnorAILaurent/PawMuse) · 📅 2026-12-22T08:07:57Z
- [[2026-12-25_radar_21aropen-ui|21ar/open-ui]] · [link](https://github.com/21ar/open-ui) · 📅 2026-12-21T06:15:06Z
- [[2026-12-25_radar_aimrdydotta-experiments|aimrdy/dotta-experiments]] · [link](https://github.com/aimrdy/dotta-experiments) · 📅 2026-12-24T06:10:45Z
- [[2026-12-25_radar_Abomination81magic-scraper|Abomination81/magic-scraper]] · [link](https://github.com/Abomination81/magic-scraper) · 📅 2026-12-24T22:23:31Z
- [[2026-12-26_radar_mizunoreisukeAI-Video-Workflow|mizunoreisuke/AI-Video-Workflow]] · [link](https://github.com/mizunoreisuke/AI-Video-Workflow) · 📅 2026-12-24T00:06:28Z
- [[2026-12-26_radar_onlook-devonlook|onlook-dev/onlook]] · [link](https://github.com/onlook-dev/onlook)
- [[2026-12-26_radar_e2e-ince2e|e2e-inc/e2e]] · [link](https://github.com/e2e-inc/e2e)
- [[2026-10-28_radar_nicobailonpi-subagents|nicobailon/pi-subagents]] · [link](https://github.com/nicobailon/pi-subagents)
- [[2026-10-28_radar_microsoftskill-recorder|microsoft/skill-recorder]] · [link](https://github.com/microsoft/skill-recorder)
- [[2026-10-28_radar_HarnessRouterharnessrouter|HarnessRouter/harnessrouter]] · [link](https://github.com/HarnessRouter/harnessrouter)
- [[2026-10-28_radar_higgsfield-aiskills|higgsfield-ai/skills]] · [link](https://github.com/higgsfield-ai/skills)
- [[2026-10-28_radar_eugeniughelburobsidian-second-|eugeniughelbur/obsidian-second-brain]] · [link](https://github.com/eugeniughelbur/obsidian-second-brain)
- [[2026-10-28_radar_alchaincyfhuashu-design|alchaincyf/huashu-design]] · [link](https://github.com/alchaincyf/huashu-design)
- [[2026-10-27_radar_nightly-labsopenbot|nightly-labs/openbot]] · [link](https://github.com/nightly-labs/openbot)
- [[2026-10-27_radar_MoonshotAIkimi-code|MoonshotAI/kimi-code]] · [link](https://github.com/MoonshotAI/kimi-code)
- [[2026-10-27_radar_JetBrainsthinkrail|JetBrains/thinkrail]] · [link](https://github.com/JetBrains/thinkrail)
- [[2026-10-26_radar_crewAIInccrewAI|crewAIInc/crewAI]] · [link](https://github.com/crewAIInc/crewAI)
- [[2026-10-26_radar_herdrdevherdr|herdrdev/herdr]] · [link](https://github.com/herdrdev/herdr)
- [[2026-10-26_radar_basketikuninfinite-canvas|basketikun/infinite-canvas]] · [link](https://github.com/basketikun/infinite-canvas)
- [[2026-10-26_radar_agentskillsagentskills|agentskills/agentskills]] · [link](https://github.com/agentskills/agentskills)
- [[2026-10-26_radar_Nutlopehallmark|Nutlope/hallmark]] · [link](https://github.com/Nutlope/hallmark)
- [[2026-10-25_radar_liguobaods-harness-remote|liguobao/ds-harness-remote]] · [link](https://github.com/liguobao/ds-harness-remote)
- [[2026-10-26_radar_anthropicssandbox-runtime|anthropics/sandbox-runtime]] · [link](https://github.com/anthropics/sandbox-runtime)
- [[2026-10-26_radar_firebasefirebase-tools|firebase/firebase-tools]] · [link](https://github.com/firebase/firebase-tools)
- [[2026-10-25_radar_logto-iologto|logto-io/logto]] · [link](https://github.com/logto-io/logto)
- [[2026-10-25_radar_Anil-matchaopen-duet|Anil-matcha/open-duet]] · [link](https://github.com/Anil-matcha/open-duet)
- [[2026-10-24_radar_bowenliang123dsh-context|bowenliang123/dsh-context]] · [link](https://github.com/bowenliang123/dsh-context)
- [[2026-10-24_radar_genspark-aigenoffice|genspark-ai/genoffice]] · [link](https://github.com/genspark-ai/genoffice)
- [[2026-10-24_radar_CopilotKitOpenBot|CopilotKit/OpenBot]] · [link](https://github.com/CopilotKit/OpenBot)
- [[2026-10-22_radar_JamailarBeav|Jamailar/Beav]] · [link](https://github.com/Jamailar/Beav)
- [[2026-10-21_radar_trycompaicrm|trycompai/crm]] · [link](https://github.com/trycompai/crm)
- [[2026-10-21_radar_croffasiaitsaplan|croffasia/itsaplan]] · [link](https://github.com/croffasia/itsaplan)
- [[2026-10-21_radar_leepokaiCodync|leepokai/Codync]] · [link](https://github.com/leepokai/Codync)
- [[2026-10-20_radar_LibreChat-AILibreChat|LibreChat-AI/LibreChat]] · [link](https://github.com/LibreChat-AI/LibreChat)
- [[2026-10-19_radar_maddadaGhostex|maddada/Ghostex]] · [link](https://github.com/maddada/Ghostex)
- [[2026-10-19_radar_OpenBMBPilotDeck|OpenBMB/PilotDeck]] · [link](https://github.com/OpenBMB/PilotDeck)
- [[2026-10-19_radar_elie222rakazo|elie222/rakazo]] · [link](https://github.com/elie222/rakazo)
- [[2026-10-18_radar_googleartemis|google/artemis]] · [link](https://github.com/google/artemis)
- [[2026-10-17_radar_ShawnPanaphone-harness|ShawnPana/phone-harness]] · [link](https://github.com/ShawnPana/phone-harness)
- [[2026-10-16_radar_isairjarvis|isair/jarvis]] · [link](https://github.com/isair/jarvis)
- [[2026-10-15_radar_Twigpineopenclaude|Twigpine/openclaude]] · [link](https://github.com/Twigpine/openclaude)
- [[2026-10-13_radar_getnaonao|getnao/nao]] · [link](https://github.com/getnao/nao)
- [[2026-10-12_radar_BitterSecurityDecepticon|BitterSecurity/Decepticon]] · [link](https://github.com/BitterSecurity/Decepticon)
- [[2026-10-12_radar_Yeachan-Heooh-my-claudecode|Yeachan-Heo/oh-my-claudecode]] · [link](https://github.com/Yeachan-Heo/oh-my-claudecode)
- [[2026-10-15_radar_supabaseagent-skills|supabase/agent-skills]] · [link](https://github.com/supabase/agent-skills)
- [[2026-10-11_radar_headroomlabs-aiheadroom|headroomlabs-ai/headroom]] · [link](https://github.com/headroomlabs-ai/headroom)
- [[2026-10-11_radar_makecindycindy|makecindy/cindy]] · [link](https://github.com/makecindy/cindy)
- [[2026-07-30_radar_agentscope-aiQwenPaw|agentscope-ai/QwenPaw]] · [link](https://github.com/agentscope-ai/QwenPaw)
- [[2026-07-30_radar_volcengineOpenViking|volcengine/OpenViking]] · [link](https://github.com/volcengine/OpenViking)
- [[2026-07-30_radar_HKUDSOpenSpace|HKUDS/OpenSpace]] · [link](https://github.com/HKUDS/OpenSpace)
- [[2026-07-29_radar_openclawopenclaw|openclaw/openclaw]] · [link](https://github.com/openclaw/openclaw)
- [[2026-07-29_radar_sickn33agentic-awesome-skills|sickn33/agentic-awesome-skills]] · [link](https://github.com/sickn33/agentic-awesome-skills)
- [[2026-07-29_radar_vudovnag-kit|vudovn/ag-kit]] · [link](https://github.com/vudovn/ag-kit)
- [[2026-07-29_radar_ruvnetruflo|ruvnet/ruflo]] · [link](https://github.com/ruvnet/ruflo)
- [[2026-07-29_radar_nesquenahermes-webui|nesquena/hermes-webui]] · [link](https://github.com/nesquena/hermes-webui)
- [[2026-07-29_radar_junhoyeotokscale|junhoyeo/tokscale]] · [link](https://github.com/junhoyeo/tokscale)
- [[2026-07-29_radar_mvanhornlast30days-skill|mvanhorn/last30days-skill]] · [link](https://github.com/mvanhorn/last30days-skill)
- [[2026-07-29_radar_arc53DocsGPT|arc53/DocsGPT]] · [link](https://github.com/arc53/DocsGPT)
- [[2026-07-29_radar_NanmiCoderMediaCrawler|NanmiCoder/MediaCrawler]] · [link](https://github.com/NanmiCoder/MediaCrawler)
- [[2026-07-28_radar_virgiliojr94book-to-skill|virgiliojr94/book-to-skill]] · [link](https://github.com/virgiliojr94/book-to-skill)
- [[2026-07-28_radar_xbtlinai-berkshire|xbtlin/ai-berkshire]] · [link](https://github.com/xbtlin/ai-berkshire)
- [[2026-07-28_radar_jgravellejcodemunch-mcp|jgravelle/jcodemunch-mcp]] · [link](https://github.com/jgravelle/jcodemunch-mcp)