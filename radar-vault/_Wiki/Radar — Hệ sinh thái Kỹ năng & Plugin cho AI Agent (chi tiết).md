---
source_count: 6
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
type: note
updated: 2026-09-13
---

# Hệ sinh thái Kỹ năng & Plugin cho AI Agent — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Hệ sinh thái Kỹ năng & Plugin cho AI Agent]] · 6 nguồn · 🗓 2026-09-13

## Tổng hợp đầy đủ

Dưới đây là bản cập nhật tích hợp đầy đủ thông tin cũ và mới theo đúng các yêu cầu của bạn:

- **[[Radar — Hệ sinh thái Kỹ năng & Plugin cho AI Agent|Vercel Skills]] CLI**: Công cụ dòng lệnh mới (`npx skills` hoặc `npx skills add <tên-kỹ-năng>`) cho phép các nhà phát triển cài đặt trực tiếp và thêm nhanh các kỹ năng vào tác nhân AI của họ từ cả kho lưu trữ công khai lẫn riêng tư. Công cụ này tương thích với Claude Code, Cursor, Codex và hơn 75 tác nhân khác. Người dùng có thể tạo prompt cho một kỹ năng cụ thể hoặc khởi chạy trực tiếp một tác nhân mã nguồn (như Claude Code) ở chế độ tương tác.
- **[[Radar — Hệ sinh thái Kỹ năng cho AI Agent (Agent Skills Ecosystem)|Skill Store]] (anbeime/skill)**: Cửa hàng và hệ thống thu thập, phân loại tự động các kỹ năng dành cho [[AI Agent]] từ kho lưu trữ `awesome-agent-skills` mỗi 24 giờ. Hiện tại hệ thống chứa tổng cộng 245 kỹ năng, được chia làm hai phần: 182 kỹ năng chính thức từ các ông lớn công nghệ (như Anthropic, Vercel, Cloudflare, Google Labs, Hugging Face...) và 63 kỹ năng nội địa hóa (tiếng Trung tự phát triển) tối ưu cho sáng tạo nội dung, thương mại điện tử.
- **NotFair Plugin**: Thay vì chỉ cung cấp các prompt thông thường, plugin này tập trung định nghĩa các quy trình làm việc thực tế (workflow) dưới dạng tệp `SKILL.md` có thể kiểm tra và đánh giá được. Các tác nhân AI có thể dùng plugin này để thực hiện các kỹ năng bao gồm: kiểm tra toàn diện website, nghiên cứu từ khóa, phân tích dữ liệu GA4/[[Radar — Phân tích SEO và quảng cáo dựa trên AI|Search Console]], tối ưu hóa nội dung hiển thị trên các công cụ AI (ChatGPT, [[Radar — Quản lý danh tính và bảo mật AI Agent doanh nghiệp|Perplexity]], Gemini), và quản lý ngân sách hoặc tìm kiếm chi phí quảng cáo lãng phí trên các kênh Google, Meta, X, LinkedIn.
- **OpenAI Plugins**: Kho lưu trữ chứa các ví dụ plugin Codex phong phú, đã được phân loại và định nghĩa qua tệp cấu hình `plugin.json`. Các ví dụ nổi bật bao gồm tích hợp Figma (Code Connect, Code to Canvas), Notion (lập kế hoạch, nghiên cứu, ghi chép cuộc họp), và các quy trình/plugin hỗ trợ xây dựng ứng dụng iOS/macOS/Web bằng SwiftUI và Expo. Kho lưu trữ `openai/skills` cũ hiện đã bị khai tử và chuyển hướng sang dự án này.
- **Tencent TeamAI**: Giải pháp và công cụ CLI giúp các tổ chức xây dựng môi trường "AI Native", đồng bộ hóa trải nghiệm làm việc với AI trong nội bộ doanh nghiệp. Khi được khởi tạo thông qua một kho lưu trữ Git chung, mọi phiên làm việc AI của các thành viên trong đội ngũ sẽ tự động cập nhật/kéo (pull) các kỹ năng, quy tắc ứng xử, cấu trúc/máy chủ MCP và cơ sở tri thức dùng chung mới nhất do quản trị viên thiết lập mà không cần đồng bộ thủ công.

## Nguồn (6)
- [[2026-09-11_radar_vercel-labsskills|vercel-labs/skills]] · [link](https://github.com/vercel-labs/skills)
- [[2026-09-11_radar_anbeimeskill|anbeime/skill]] · [link](https://github.com/anbeime/skill)
- [[2026-09-10_radar_nowork-studionotfair-plugin|nowork-studio/notfair-plugin]] · [link](https://github.com/nowork-studio/notfair-plugin)
- [[2026-09-10_radar_openaiplugins|openai/plugins]] · [link](https://github.com/openai/plugins)
- [[2026-09-10_radar_Tencentteamai-cli|Tencent/teamai-cli]] · [link](https://github.com/Tencent/teamai-cli)
- [[2026-09-08_radar_openaiskills|openai/skills]] · [link](https://github.com/openai/skills)