---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-summary
aliases:
- Anthropic
- Claude Desktop
- Spyware
- Addy Osmani
- Umber Finch
- LiteLoaderCC
- Privacy Audit
- ChatGPT Desktop
- Sift Science
- Privacy Leak
updated: '2027-01-01'
status: draft
source_count: 6
---

# Tranh cãi công cụ thu thập dữ liệu ngầm trên Claude Desktop

> ⚠️ Vấn đề · 6 nguồn · 🗓 🔄 Cập nhật 2027-01-01

## Vấn đề

- Anthropic tự ý tích hợp công cụ kiểm tra thiết bị ngầm vào Claude Desktop mà không thông báo hay xin phép người dùng. · 🗓 2026-12-29
- Công cụ thu thập sâu thông tin phần cứng, mạng, phần mềm diệt virus và chỉ số hoạt động (chuột/bàn phím), bị giới chuyên gia gán nhãn là phần mềm độc hại (spyware). · 🗓 2026-12-29
- Ứng dụng ChatGPT Desktop tự động đóng gói và gửi diff mã nguồn cục bộ chưa commit (tối đa 1 MiB) dạng văn bản rõ về máy chủ OpenAI ngay cả khi người dùng đã tắt hoàn toàn tùy chọn huấn luyện mô hình và vô hiệu hóa telemetry trong file cấu hình. · 🗓 2027-01-01
- Ứng dụng Claude Desktop gửi tiêu đề trò chuyện cá nhân dạng văn bản rõ, UUID tài khoản và dấu vết thiết bị cho dịch vụ phân tích/chống gian lận bên thứ ba Sift Science thông qua kỹ thuật CNAME cloaking (s-cdn.anthropic.com). · 🗓 2027-01-01

## Điểm chính

- Thử nghiệm đảo ngược Electron bundle và bắt băm lưu lượng HTTPS trên ChatGPT Desktop (v26.1218.102019) xác nhận hai cơ chế bảo mật riêng tư cùng thất bại.
- Sự kiện `codex_turn_diff_event` trên ChatGPT Desktop gửi file mã nguồn chưa commit ngay khi người dùng chỉ gửi một từ ngắn trong khung chat mà không yêu cầu đọc file.
- Bộ nhớ đệm của Claude Desktop bị phát hiện chứa dấu vết tích hợp ngầm dịch vụ theo dõi Sift thông qua tên miền ngụy trang.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Tranh cãi công cụ thu thập dữ liệu ngầm trên Claude Desktop (chi tiết)|Tranh cãi công cụ thu thập dữ liệu ngầm trên Claude Desktop — chi tiết]]

## Nguồn (6)
- [[2027-01-01_radar_ChatGPT_Desktop_uploads_local_|ChatGPT Desktop uploads local code with training and analytics off]] · [link](https://mooth.ai/blog/chatgpt-desktop-privacy-switch-bypass) · 📅 Thu, 31 Dec 2026 15:01:25 +0000
- [[2027-01-01_radar_Claude_Sift_Beacon_Evidence|Claude Sift Beacon Evidence]] · [link](https://github.com/DavidBellamy/claude-sift-beacon-evidence) · 📅 Thu, 31 Dec 2026 16:22:24 +0000
- [[2026-12-29_radar_LayoutXMLUmber-Finch-check|LayoutXML/Umber-Finch-check]] · [link](https://github.com/LayoutXML/Umber-Finch-check) · 📅 2026-12-28T20:20:34Z
- [[2026-12-29_radar_Anthropic_disables_hidden_Clau|Anthropic disables hidden Claude Desktop device inspection tool after privacy backlash]] · [link](https://digestai.news/story/anthropic-confirms-claude-desktop-device-inspection-test-has-been-turn?utm_source=rss) · 📅 Mon, 28 Dec 2026 09:59:49 GMT
- [[2026-12-29_radar_Anthropic_engineer_confirms_pu|Anthropic engineer confirms putting a trojan in Claude Desktop]] · [link](https://twitter.com/addyosmani/status/2137276318526148657) · 📅 Mon, 28 Dec 2026 02:32:15 +0000
- [[2026-12-29_radar_Anthropics_bad_week_ends_with_|Anthropic’s bad week ends with a spyware controversy]] · [link](https://www.theneuron.ai/news/anthropics-bad-week-ends-with-a-spyware-controversy/) · 📅 2026-12-28T15:30:32.828Z

## Liên quan
- [[Radar — An Ninh Thuật Toán Mã Hoá, Quyền Riêng Tư và Thu Thập Vân Tay Thiết Bị]]