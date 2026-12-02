---
type: note
source_count: 8
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
updated: '2026-11-02'
---

# Kỹ năng (Skill) & Tự động hóa Thiết bị dành cho AI Agent — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Kỹ năng (Skill) & Tự động hóa Thiết bị dành cho AI Agent]] · 8 nguồn · 🗓 2026-10-24

## Tổng hợp đầy đủ

- **Tự động hóa văn phòng và thiết kế**: GenOffice là bộ ứng dụng văn phòng mã nguồn mở cho phép Agent (như Claude Code, Cursor) chỉnh sửa trực tiếp các tệp native .docx, .xlsx, .pptx, PDF mà vẫn giữ nguyên cấu trúc tệp gốc byte-for-byte. SuperDesign đóng vai trò là Agent thiết kế UI/UX ngay trong IDE hoặc qua web, sinh ra mockup và component từ prompt. mcp-for-[[Radar — Hệ sinh thái Model Context Protocol (MCP) & Công cụ hỗ trợ AI Agent|blender]] tích hợp [[Radar — Hệ sinh thái Model Context Protocol (MCP) & Công cụ hỗ trợ AI Agent|Blender]] với các LLM thông qua giao thức MCP để dựng cảnh và dựng hình 3D bằng câu lệnh.
- **Điều khiển thiết bị di động**: ARTEMIS của Google chuyển đổi hướng dẫn bằng ngôn ngữ tự nhiên thành thao tác điều khiển Android thực tế với tỷ lệ thành công 99%+ trên bộ benchmark AndroidWorld, tích hợp MCP vào các IDE như Antigravity để lấy Logcat và ảnh màn hình. Phone Harness hỗ trợ kết nối Agent tới iPhone (qua iPhone Mirroring) hoặc Android (qua ADB) để thao tác chạm, gõ và đọc màn hình mà không cần jailbreak.
- **Bộ kỹ năng chuyên biệt**: Supabase ra mắt `supabase/agent-skills` tương thích với hơn 18 Agent để hỗ trợ lập trình cơ sở dữ liệu, Auth, Edge Functions. SwiftUI-Agent-Skill cung cấp tri thức tối ưu code SwiftUI cho Agent. ScrapeCreators cung cấp bộ kỹ năng nghiên cứu mạng xã hội (trích xuất bài viết nổi bật, phân tích bình luận, đọc bản ghi nội dung video) cho các nền tảng TikTok, Instagram, YouTube, Reddit, X.

---

## Nguồn (8)
- [[2026-10-24_radar_genspark-aigenoffice|genspark-ai/genoffice]] · [link](https://github.com/genspark-ai/genoffice)
- [[2026-10-19_radar_ScrapeCreatorssocial-media-res|ScrapeCreators/social-media-research-skills]] · [link](https://github.com/ScrapeCreators/social-media-research-skills)
- [[2026-10-18_radar_superdesigndevsuperdesign|superdesigndev/superdesign]] · [link](https://github.com/superdesigndev/superdesign)
- [[2026-10-18_radar_googleartemis|google/artemis]] · [link](https://github.com/google/artemis)
- [[2026-10-17_radar_ahujasidmcp-for-blender|ahujasid/mcp-for-blender]] · [link](https://github.com/ahujasid/mcp-for-blender)
- [[2026-10-17_radar_ShawnPanaphone-harness|ShawnPana/phone-harness]] · [link](https://github.com/ShawnPana/phone-harness)
- [[2026-10-15_radar_supabaseagent-skills|supabase/agent-skills]] · [link](https://github.com/supabase/agent-skills)
- [[2026-10-11_radar_twostrawsSwiftUI-Agent-Skill|twostraws/SwiftUI-Agent-Skill]] · [link](https://github.com/twostraws/SwiftUI-Agent-Skill)

## Liên quan
- [[Radar — Công cụ AI Tự động hóa Văn phòng, Bán hàng và Sáng tạo Nội dung]]
- [[Radar — AI Ứng Dụng- Văn Phòng, Thiết Kế, Sáng Tạo & Khoa Học]]