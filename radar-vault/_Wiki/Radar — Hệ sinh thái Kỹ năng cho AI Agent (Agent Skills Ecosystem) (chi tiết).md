---
source_count: 6
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
type: note
updated: 2026-09-14
---

# Hệ sinh thái Kỹ năng cho AI Agent (Agent Skills Ecosystem) — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Hệ sinh thái Kỹ năng cho AI Agent (Agent Skills Ecosystem)]] · 6 nguồn · 🗓 2026-09-14

## Tổng hợp đầy đủ

- **Khái niệm và cơ chế hoạt động**: Kỹ năng ([[Radar — Tùy chỉnh và Mở rộng Khả năng AI|Skills]]) là các tệp ngữ cảnh nhẹ (như [[Radar — Hệ sinh thái Kỹ năng và Quản lý Kỹ năng cho AI Agent|SKILL.md]]) giúp [[AI Agent]] vượt qua giới hạn kiến thức tĩnh. Chúng được tải theo nhu cầu dựa trên từ khóa kích hoạt trong hội thoại, giúp tiết kiệm dung lượng cửa sổ ngữ cảnh (context window).
- **Thư viện chính thức từ Google**: `google-gemini/gemini-skills` cung cấp ngữ cảnh phát triển ứng dụng với Gemini API (bao gồm gọi hàm, xuất dữ liệu cấu trúc, Deep Research). Thử nghiệm cho thấy kỹ năng này nâng cao hiệu suất viết code API đúng chuẩn của Gemini 3 Flash lên 87% và Gemini 3.1 Pro lên 96%.
- **Công cụ quản lý của Vercel**: CLI `skills` (`npx skills`) hỗ trợ cài đặt (`skills add`) hoặc chạy thử (`skills use`) trực tiếp các kỹ năng với các agent như Claude Code. Công cụ hỗ trợ cả kho lưu trữ riêng tư thông qua cấu hình xác thực sẵn có của Git.
- **Các bộ kỹ năng nổi bật**:
  - `SnailSploit/claude-red`: Thư viện kỹ năng bảo mật tấn công (SQLi, shellcode, vượt rào EDR, lạm dụng ADCS) biến Claude thành một chuyên gia kiểm thử xâm nhập.
  - `petergyang/no-ai-slop`: Loại bỏ hơn 20 mẫu câu sáo rỗng thường gặp của AI (ví dụ: "The future isn't coming. It's already here.") trong khi vẫn giữ nguyên giọng văn cá nhân.
  - `cathrynlavery/diagram-design`: Cung cấp 38 loại biểu đồ biên tập (Sankey, Wardley map, kanban, v.v.) dưới dạng HTML + SVG tự chứa, không dùng hiệu ứng đổ bóng hay Mermaid.
- **Cửa hàng kỹ năng tổng hợp**: Trang `skill.miyucaicai.cn` tự động quét GitHub mỗi 24 giờ, lưu trữ 182 kỹ năng chính thức (từ Anthropic, Vercel, Cloudflare, v.v.) và 63 kỹ năng tiếng Trung chuyên biệt cho sáng tạo nội dung, marketing.

---

## Nguồn (6)
- [[2026-09-14_radar_google-geminigemini-skills|google-gemini/gemini-skills]] · [link](https://github.com/google-gemini/gemini-skills)
- [[2026-09-14_radar_petergyangno-ai-slop|petergyang/no-ai-slop]] · [link](https://github.com/petergyang/no-ai-slop)
- [[2026-09-14_radar_SnailSploitClaude-Red|SnailSploit/Claude-Red]] · [link](https://github.com/SnailSploit/Claude-Red)
- [[2026-09-12_radar_cathrynlaverydiagram-design|cathrynlavery/diagram-design]] · [link](https://github.com/cathrynlavery/diagram-design)
- [[2026-09-11_radar_vercel-labsskills|vercel-labs/skills]] · [link](https://github.com/vercel-labs/skills)
- [[2026-09-11_radar_anbeimeskill|anbeime/skill]] · [link](https://github.com/anbeime/skill)