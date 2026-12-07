---
source_count: 47
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
type: note
updated: 2026-12-03
---

# Hệ sinh thái Kỹ năng và Quản lý Kỹ năng cho AI Agent — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Hệ sinh thái Kỹ năng và Quản lý Kỹ năng cho AI Agent]] · 47 nguồn · 🗓 2026-12-03

## Tổng hợp đầy đủ

- **Quản lý kỹ năng tập trung**: Dự án `skills-manager` cung cấp một ứng dụng desktop gọn nhẹ để quản lý, đồng bộ và tổ chức các kỹ năng của [[AI Agent]] trên hơn 50 công cụ lập trình (Claude Code, Codex, Cursor, Copilot, [[Radar — Nền tảng và Công cụ Phát triển AI Agent|Gemini]] CLI...). Người dùng có thể cài đặt kỹ năng từ kho lưu trữ Git, thư mục cục bộ, tệp nén hoặc chợ ứng dụng skills.sh, đồng thời quản lý theo các thiết lập sẵn (presets) cho từng phạm vi dự án.
- **Tối ưu hóa mã nguồn và ngữ cảnh**:
  - `ponytail` là kỹ năng giúp [[AI Agent]] tư duy tối giản ("như một lập trình viên kỳ cựu lười biếng"). Thử nghiệm trên các phiên làm việc thực tế của Claude Code chỉnh sửa kho lưu trữ FastAPI + React cho thấy ponytail giúp giảm trung bình 54% lượng code viết ra (lên tới 94% ở một số tác vụ), tiết kiệm ~20% chi phí và tăng tốc ~27% nhờ tận dụng tối đa các tính năng sẵn có của trình duyệt hoặc hệ thống thay vì cài đặt thêm thư viện ngoài.
  - `context-engineering-kit` (CEK) cung cấp các kỹ năng tối ưu hóa ngữ cảnh (context engineering) được thiết kế thủ công cho Claude Code, OpenCode, Cursor... giúp cải thiện chất lượng và tính nhất quán của kết quả đầu ra với lượng tiêu thụ token tối thiểu.
- **Kỹ năng chuyên môn hóa**:
  - `claude-seo`: Plugin phân tích SEO mã nguồn mở cho Claude Code, vận hành 25 kỹ năng phụ và 18 agent chuyên biệt chạy song song để kiểm tra kỹ thuật SEO, chất lượng nội dung (E-E-A-T), cấu trúc Schema, tối ưu hóa tìm kiếm AI (GEO/AEO), bản đồ và báo cáo.
  - `archify`: Kỹ năng biên dịch mã nguồn hoặc mô tả hệ thống thành sơ đồ kiến trúc, luồng dữ liệu, hoặc vòng đời tương tác dưới dạng tệp HTML/SVG tự chứa, hỗ trợ so sánh các thay đổi kiến trúc trước và sau khi hợp nhất (merge).
  - `open-slide` & `garden-skills` (web-video-presentation): Khung làm việc thiết kế slide chuyên dụng cho agent. Người dùng mô tả yêu cầu bằng ngôn ngữ tự nhiên, [[AI Agent]] sẽ tự động viết mã nguồn React/Vite/TypeScript để kết xuất ra khung hình chuẩn 1920 × 1080 phục vụ trình chiếu hoặc quay video chất lượng cao.
  - `compound-engineering-plugin`: Bộ 33 kỹ năng dành cho 14 nền tảng chạy agent, cấu trúc hóa công việc lập trình theo chu trình khép kín: động não, [[Radar — Nghiên cứu AI- Hệ thống Agent, lập kế hoạch và chất lượng mã nguồn|lập kế hoạch]], xây dựng, đánh giá và ghi nhận bài học.
  - `awesome-llm-apps`: Thư viện tổng hợp hơn 100 [[AI Agent]], kỹ năng và ứng dụng RAG mã nguồn mở, cho phép tích hợp nhanh vào các coding agent chỉ bằng một dòng lệnh npx.
---
Khái niệm "Skill" đang biến các [[Radar — Công cụ lập trình AI, Tiện ích mở rộng & Chợ Plugin|AI coding agent]] từ trợ lý lập trình chung thành các chuyên gia chuyên biệt trong từng lĩnh vực:
- **An ninh mạng**: `Claude-BugHunter` tích hợp 83 kỹ năng, 15 lệnh slash và 681 mẫu báo cáo lỗ hổng thực tế, giúp Claude Code thực thi quy trình Red-team, truy vết lỗ hổng bảo mật và kết nối trực tiếp với công cụ Burp Suite qua MCP.
- **Thiết kế UI/UX & Đồ họa**: `Huashu Design 3.0` cung cấp khả năng tạo giao diện HTML-native, App prototype, slide PPTX và infographics chất lượng cao từ câu lệnh; `Agent Sprite Forge` tự động hóa việc tạo bảng sprite 2D, khung hình hoạt họa cho game từ một ảnh mẫu; `Higgsfield AI Skills` hỗ trợ tạo hệ thống nhận diện thương hiệu và dự đoán độ lan truyền của video.
- **[[Radar — Coding agent làm game và AI chơi thử game|Phát triển Game]] & Ứng dụng di động**: `Claude Code Game Studios` phân cấp 49 agent chuyên biệt và 74 kỹ năng thành một mô hình studio game thực tế; `Expo Skills` từ đội ngũ Expo giúp agent nắm vững các quy tắc xây dựng, nâng cấp và sửa lỗi ứng dụng React Native/[[Radar — Giải pháp Ký Tài liệu Mở & Kiểm tra Tuân thủ Cửa hàng Ứng dụng|iOS]]/Android.
- **Tuân thủ pháp lý & Đa phương tiện**: `App Store Compliance` tích hợp 117 mô hình từ chối ứng dụng của Apple/Google và 95 quy định pháp lý (như EU AI Act, COPPA); `Scenario Skills` kết nối agent với hệ thống MCP để sản xuất tài nguyên 3D, âm thanh và điều khiển các phần mềm đồ họa như Blender, Maya, Unreal Engine.
Định dạng tiêu chuẩn "Agent Skills" cho phép trang bị quy trình xử lý chuyên biệt cho các AI Coding Agent:
- **ScrapeCreators (social-media-research-skills)**: Cung cấp các skill như tìm bài viết nổi bật (outlier post finder), phân tích bản ghi âm thanh/video (transcript intelligence), đào xới bình luận và phân tích thư viện quảng cáo đối thủ trên 10+ nền tảng mạng xã hội.
- **SuperDesign**: Công cụ AI thiết kế sản phẩm chuyển từ dạng extension IDE sang web app canvas vô hạn, đồng thời hỗ trợ dưới dạng skill cho Claude Code và Cursor để sinh UI mockup, component và wireframe.
- **mcp-for-[[Radar — Hệ sinh thái Model Context Protocol (MCP) & Công cụ hỗ trợ AI Agent|blender]]**: Plugin cộng đồng dựa trên MCP giúp người dùng dựng cảnh, tạo mô hình 3D và thao tác trong phần mềm Blender bằng câu lệnh ngôn ngữ tự nhiên thông qua kết nối LLM.
- **Supabase Agent Skills**: Bộ hướng dẫn chính thức tương thích với 18+ agent, hỗ trợ thao tác với Postgres, Auth, Edge Functions, Realtime, Storage và áp dụng các thực hành tối ưu (best practices).
- **SwiftUI Pro**: Skill hỗ trợ viết mã SwiftUI hiện đại, bao gồm hướng dẫn về kiến trúc, hiệu năng, khả năng truy cập (VoiceOver) và tránh các API đã lỗi thời.
- **video-shotcraft**: Skill biến Claude Code/Codex thành studio dựng phim sản phẩm với Remotion, bao gồm 157 thẻ công thức góc quay, 214 bản xem trước chuyển động và các bộ theme hiệu ứng một cú nhấp.
- Hệ sinh thái Agent đang chuyển dịch mạnh mẽ sang kiến trúc "Agent-native": các công cụ như `herdr` hay `ThinkRail` đóng vai trò là runtime/IDE chuyên biệt để quản lý terminal và luồng công việc của agent.
- Các framework như `CrewAI` và các bộ sưu tập kỹ năng (Expo, Higgsfield, Scenario) cho phép agent thực hiện các tác vụ phức tạp từ lập trình, thiết kế 3D đến bán hàng tự động.
- Sự xuất hiện của các "Second Brain" cho AI (Obsidian-second-brain) giúp các agent khác nhau (Claude, Codex, Grok) chia sẻ logbook và kiến thức, đảm bảo tính liên tục của dự án.
- Các dự án như `infinite-canvas` hay `Doop` cung cấp giao diện trực quan (canvas) để con người và AI cùng thiết kế, chỉnh sửa trực tiếp thay vì chỉ dựa vào prompt.
- **Khái niệm [[Radar — Hệ sinh thái Kỹ năng và Quản lý Kỹ năng cho AI Agent|Agent Harness]]**: Dự án `learn-claude-code` nhấn mạnh rằng năng lực tự chủ (agency) đến từ việc huấn luyện mô hình, nhưng một sản phẩm agent hoạt động cần cả mô hình (người lái) và [[Radar — Agent tự cải thiện — tiến hoá harness và thiết kế agent tự động|harness]] (phương tiện). [[Radar — Agent tự cải thiện — tiến hoá harness và thiết kế agent tự động|Harness]] cung cấp hạ tầng để mô hình vận hành trong môi trường cụ thể.
- **Quản lý kỹ năng (Skills)**:
  - `skills` CLI của Vercel (`npx skills`) hỗ trợ cài đặt và sử dụng kỹ năng cho các agent như Claude Code, Codex, Cursor.
  - Dự án `skill` (Skill Store) tự động thu thập hơn 245 kỹ năng từ GitHub (bao gồm Anthropic, Vercel, Cloudflare, Google Labs) mỗi 24 giờ, phân loại theo chức năng và độ phổ biến.
  - `teamai-cli` của Tencent giúp các đội ngũ quản lý kỹ năng, quy tắc, MCP và kiến thức dùng chung trên các agent như Claude Code, Cursor, CodeBuddy.
- **Bộ nhớ dài hạn**: `funes` của [[Hugging Face]] cung cấp bộ nhớ bền vững, có thể tìm kiếm cho các phiên làm việc của agent (Claude Code, Codex, pi, Hermes), cho phép xuất bản bộ nhớ dưới dạng dataset lên Hugging Face Hub để chia sẻ.
- **Môi trường Desktop & Công cụ chuyên biệt**:
  - `PI-Desktop` là không gian làm việc desktop local-first (Electron + Rust) cho các coding agent, hỗ trợ kiểm soát quyền hạn và xem trước thay đổi.
  - `llm-for-zotero` đưa LLM vào trình đọc Zotero để tóm tắt, đặt câu hỏi và so sánh tài liệu nghiên cứu trực tiếp.
  - `notfair-plugin` cung cấp các kỹ năng tiếp thị, SEO, GEO thực tế cho Claude Code và Codex.
  - `openai/plugins` cung cấp bộ sưu tập ví dụ plugin cho Codex (Figma, Notion, iOS/macOS/web apps).
  - `feynman` là một agent nghiên cứu AI mã nguồn mở cài đặt qua một dòng lệnh.
  - Ứng dụng ChatGPT Desktop (`lencx/ChatGPT`) đang tìm kiếm tính năng khác biệt cho phiên bản 2.0, hướng tới dự án kế nhiệm là Noi.
Quy chuẩn Agent Skills (`agentskills/agentskills`) đang trở thành định dạng chuẩn để mở rộng năng lực cho các AI coding agent như Claude Code, Cursor, Codex hay OpenCode. Một skill bao gồm file `SKILL.md` đóng gói hướng dẫn thực thi, kịch bản mẫu và tài liệu tham khảo giúp agent vận hành nhất quán.
Trên nền tảng này, nhiều bộ công cụ và kỹ năng chuyên biệt đã được phát hành:
- **Tự động tạo Skill**: `microsoft/skill-recorder` là ứng dụng máy tính ghi lại thao tác màn hình, tiếng nói của người dùng và sử dụng GitHub Copilot SDK để chuyển đổi thành kịch bản thao tác hoặc tệp SKILL.md tái sử dụng.
- **Thiết kế & Giao diện**: `alchaincyf/huashu-design` hỗ trợ tạo mẫu App, web, PPTX chỉnh sửa được và hoạt họa HTML-native trực tiếp qua câu lệnh. `Nutlope/hallmark` từ Together AI là skill thiết kế chống phong cách "AI slop", tích hợp 48 bộ theme chất liệu và linter tự động kiểm tra lỗi giao diện trên trình duyệt thực.
- **Phát triển ứng dụng & Đồ họa**: `expo/skills` cung cấp tri thức chính thức từ Expo giúp agent xây dựng và debug ứng dụng React Native. `firebase/firebase-tools` tích hợp skill hướng dẫn tương tác với Firebase CLI và MCP Server. `scenario-labs/skills` và `higgsfield-ai/skills` mở rộng khả năng tạo hình ảnh, video, mô hình 3D và nhân vật nhất quán thương hiệu. `0x0funky/agent-sprite-forge` chuyển đổi một ảnh master tĩnh thành bộ sprite sheet 2D hoàn chỉnh cho game engine (Godot, Aseprite).
Hệ sinh thái kỹ năng mở mở rộng năng lực xử lý cho các [[AI Agent]] thông qua cấu trúc tiêu chuẩn:
- **Agent Skills Standard** (Bài 36): Định nghĩa chuẩn mở đóng gói tri thức chuyên môn dưới dạng thư mục chứa tệp `SKILL.md` (gồm metadata và hướng dẫn) kèm mã kịch bản, tài liệu tham khảo và mẫu tài nguyên. Cho phép tái sử dụng quy trình trên nhiều hệ thống Agent khác nhau.
- **Expo Skills** (Bài 14): Bộ kỹ năng chính thức từ đội ngũ Expo giúp Agent hiểu rõ kiến thức lập trình app Expo, EAS CLI, React Native, iOS và Android. Cài đặt dễ dàng qua plugin Claude Code/Codex hoặc lệnh `npx skills`.
- **Firebase Agent Skills** (Bài 40): Được tích hợp cùng Firebase CLI và Firebase MCP Server, cung cấp cho Agent kiến thức chuyên biệt về kiến trúc, lệnh CLI và thực hành tốt nhất trên Firebase.
- **Microsoft Skill Recorder** (Bài 18): Ứng dụng desktop ghi lại phiên làm việc màn hình (cú nhấp chuột, chuyển đổi cửa sổ, lệnh terminal, lời thoại) và dùng GitHub Copilot SDK tái cấu trúc thành các bước thực thi. Từ đó xuất ra tệp `SKILL.md` hoặc quy trình tự động hóa tái sử dụng cho Microsoft Autopilots.
- **[[Radar — Hệ sinh thái Kỹ năng và Quản lý Kỹ năng cho AI Agent|Higgsfield AI]] [[Radar — Tùy chỉnh và Mở rộng Khả năng AI|Skills]]** (Bài 17): Bộ kỹ năng thiết kế trực quan giúp Agent tương tác với hơn 30 mô hình sinh ảnh/video/3D (như Veo, Kling, Flux), huấn luyện nhân vật Soul ID và chấm điểm video truyền thông thông qua Virality Predictor.
Hệ sinh thái Agent Skills (các thư mục chứa hướng dẫn, kịch bản và tài nguyên để Agent tự khám phá) đang trở thành tiêu chuẩn giúp cải thiện độ chính xác cho AI coding agent:
- **ScrapeCreators social-media-research-skills (Bài 4):** Bộ kỹ năng nghiên cứu dữ liệu truyền thông xã hội. Cho phép agent chạy các quy trình tìm kiếm bài viết nổi bật (outlier posts), khai thác bình luận, tóm tắt video transcript, phân tích thư viện quảng cáo và đối thủ cạnh tranh trên các nền tảng TikTok, Instagram, YouTube, Reddit, X, LinkedIn, Facebook. Tương thích với lệnh `npx skills add`.
- **Supabase Agent Skills (Bài 21):** Bộ kỹ năng chính thức từ Supabase tương thích với hơn 18 AI agent. Cung cấp hướng dẫn chi tiết về phát triển ứng dụng sử dụng Supabase (Database, Auth, Edge Functions, Realtime, Storage, Vectors) và quy chuẩn tối ưu hóa cơ sở dữ liệu PostgreSQL. Hỗ trợ cài đặt nhanh qua `npx skills` hoặc plugin Claude Code.
- **SwiftUI Agent Skill (Bài 41):** Bộ kỹ năng thiết kế riêng cho phát triển ứng dụng iOS/macOS với SwiftUI. Cung cấp hướng dẫn về API, bố cục, hoạt họa, quản lý trạng thái, truy cập VoiceOver và khắc phục các API đã cũ, giải quyết trực tiếp các lỗi lập trình mà LLM thường mắc phải.
- **video-shotcraft (Bài 51):** Kỹ năng dựng video dành cho Claude Code và Codex. Bằng cách kết hợp với khung Remotion, công cụ giúp agent tự động tạo kịch bản phân cảnh, làm chuyển động 2.5D, cắt dựng theo nhịp nhạc và chèn hiệu ứng âm thanh cho các video quảng cáo sản phẩm với 157 thẻ công thức góc quay và 214 bản xem trước chuyển động.

## Nguồn (47)
- [[2026-08-28_radar_1weihoopen-slide|1weiho/open-slide]] · [link](https://github.com/1weiho/open-slide)
- [[2026-08-28_radar_NeoLabHQcontext-engineering-ki|NeoLabHQ/context-engineering-kit]] · [link](https://github.com/NeoLabHQ/context-engineering-kit)
- [[2026-08-28_radar_AgriciDanielclaude-seo|AgriciDaniel/claude-seo]] · [link](https://github.com/AgriciDaniel/claude-seo)
- [[2026-08-28_radar_ConardLigarden-skills|ConardLi/garden-skills]] · [link](https://github.com/ConardLi/garden-skills)
- [[2026-08-28_radar_tt-a1iarchify|tt-a1i/archify]] · [link](https://github.com/tt-a1i/archify)
- [[2026-08-27_radar_xingkongliangskills-manager|xingkongliang/skills-manager]] · [link](https://github.com/xingkongliang/skills-manager)
- [[2026-08-27_radar_Shubhamsabooawesome-llm-apps|Shubhamsaboo/awesome-llm-apps]] · [link](https://github.com/Shubhamsaboo/awesome-llm-apps)
- [[2026-08-27_radar_EveryInccompound-engineering-p|EveryInc/compound-engineering-plugin]] · [link](https://github.com/EveryInc/compound-engineering-plugin)
- [[2026-08-27_radar_DietrichGebertponytail|DietrichGebert/ponytail]] · [link](https://github.com/DietrichGebert/ponytail)
- [[2026-11-21_radar_mjmirzaapp-store-compliance|mjmirza/app-store-compliance]] · [link](https://github.com/mjmirza/app-store-compliance)
- [[2026-11-21_radar_elementalsoulsClaude-BugHunter|elementalsouls/Claude-BugHunter]] · [link](https://github.com/elementalsouls/Claude-BugHunter)
- [[2026-11-03_radar_scenario-labsskills|scenario-labs/skills]] · [link](https://github.com/scenario-labs/skills)
- [[2026-11-02_radar_DonchitosClaude-Code-Game-Stud|Donchitos/Claude-Code-Game-Studios]] · [link](https://github.com/Donchitos/Claude-Code-Game-Studios)
- [[2026-11-02_radar_0x0funkyagent-sprite-forge|0x0funky/agent-sprite-forge]] · [link](https://github.com/0x0funky/agent-sprite-forge)
- [[2026-11-01_radar_exposkills|expo/skills]] · [link](https://github.com/expo/skills)
- [[2026-10-28_radar_higgsfield-aiskills|higgsfield-ai/skills]] · [link](https://github.com/higgsfield-ai/skills)
- [[2026-10-28_radar_alchaincyfhuashu-design|alchaincyf/huashu-design]] · [link](https://github.com/alchaincyf/huashu-design)
- [[2026-10-19_radar_ScrapeCreatorssocial-media-res|ScrapeCreators/social-media-research-skills]] · [link](https://github.com/ScrapeCreators/social-media-research-skills)
- [[2026-10-18_radar_superdesigndevsuperdesign|superdesigndev/superdesign]] · [link](https://github.com/superdesigndev/superdesign)
- [[2026-10-17_radar_ahujasidmcp-for-blender|ahujasid/mcp-for-blender]] · [link](https://github.com/ahujasid/mcp-for-blender)
- [[2026-10-15_radar_supabaseagent-skills|supabase/agent-skills]] · [link](https://github.com/supabase/agent-skills)
- [[2026-10-11_radar_twostrawsSwiftUI-Agent-Skill|twostraws/SwiftUI-Agent-Skill]] · [link](https://github.com/twostraws/SwiftUI-Agent-Skill)
- [[2026-10-10_radar_Vincentwei1021video-shotcraft|Vincentwei1021/video-shotcraft]] · [link](https://github.com/Vincentwei1021/video-shotcraft)
- [[2026-11-04_radar_kgoedeckedoop|kgoedecke/doop]] · [link](https://github.com/kgoedecke/doop)
- [[2026-11-03_radar_patchy631ai-engineering-hub|patchy631/ai-engineering-hub]] · [link](https://github.com/patchy631/ai-engineering-hub)
- [[2026-11-02_radar_Orkas-AIOrkas|Orkas-AI/Orkas]] · [link](https://github.com/Orkas-AI/Orkas)
- [[2026-11-01_radar_kirodotdevKiroCrew|kirodotdev/KiroCrew]] · [link](https://github.com/kirodotdev/KiroCrew)
- [[2026-11-01_radar_milind-soniOpenMausBot|milind-soni/OpenMausBot]] · [link](https://github.com/milind-soni/OpenMausBot)
- [[2026-11-01_radar_ethanplusaiharvey|ethanplusai/harvey]] · [link](https://github.com/ethanplusai/harvey)
- [[2026-10-28_radar_nicobailonpi-subagents|nicobailon/pi-subagents]] · [link](https://github.com/nicobailon/pi-subagents)
- [[2026-10-28_radar_microsoftskill-recorder|microsoft/skill-recorder]] · [link](https://github.com/microsoft/skill-recorder)
- [[2026-10-28_radar_eugeniughelburobsidian-second-|eugeniughelbur/obsidian-second-brain]] · [link](https://github.com/eugeniughelbur/obsidian-second-brain)
- [[2026-09-12_radar_yilewangllm-for-zotero|yilewang/llm-for-zotero]] · [link](https://github.com/yilewang/llm-for-zotero)
- [[2026-09-11_radar_vastsaPI-Desktop|vastsa/PI-Desktop]] · [link](https://github.com/vastsa/PI-Desktop)
- [[2026-09-11_radar_vercel-labsskills|vercel-labs/skills]] · [link](https://github.com/vercel-labs/skills)
- [[2026-09-11_radar_anbeimeskill|anbeime/skill]] · [link](https://github.com/anbeime/skill)
- [[2026-09-11_radar_PrimeIntellect-aiprime-agent|PrimeIntellect-ai/prime-agent]] · [link](https://github.com/PrimeIntellect-ai/prime-agent)
- [[2026-09-10_radar_shareAI-lablearn-claude-code|shareAI-lab/learn-claude-code]] · [link](https://github.com/shareAI-lab/learn-claude-code)
- [[2026-09-10_radar_lencxChatGPT|lencx/ChatGPT]] · [link](https://github.com/lencx/ChatGPT)
- [[2026-09-10_radar_nowork-studionotfair-plugin|nowork-studio/notfair-plugin]] · [link](https://github.com/nowork-studio/notfair-plugin)
- [[2026-09-10_radar_openaiplugins|openai/plugins]] · [link](https://github.com/openai/plugins)
- [[2026-09-10_radar_advaitpaliwalfeynman|advaitpaliwal/feynman]] · [link](https://github.com/advaitpaliwal/feynman)
- [[2026-09-10_radar_Tencentteamai-cli|Tencent/teamai-cli]] · [link](https://github.com/Tencent/teamai-cli)
- [[2026-09-09_radar_huggingfacefunes|huggingface/funes]] · [link](https://github.com/huggingface/funes)
- [[2026-10-26_radar_firebasefirebase-tools|firebase/firebase-tools]] · [link](https://github.com/firebase/firebase-tools)
- [[2026-10-26_radar_agentskillsagentskills|agentskills/agentskills]] · [link](https://github.com/agentskills/agentskills)
- [[2026-10-26_radar_Nutlopehallmark|Nutlope/hallmark]] · [link](https://github.com/Nutlope/hallmark)