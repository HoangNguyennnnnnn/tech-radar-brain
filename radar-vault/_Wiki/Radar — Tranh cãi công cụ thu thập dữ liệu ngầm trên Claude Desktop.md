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
updated: '2026-12-30'
status: draft
source_count: 4
---

# Tranh cãi công cụ thu thập dữ liệu ngầm trên Claude Desktop

> ⚠️ Vấn đề · 4 nguồn · 🗓 🔄 Cập nhật 2026-12-29

## Vấn đề

- Anthropic tự ý tích hợp công cụ kiểm tra thiết bị ngầm vào Claude Desktop mà không thông báo hay xin phép người dùng. · 🗓 2026-12-29
- Công cụ thu thập sâu thông tin phần cứng, mạng, phần mềm diệt virus và chỉ số hoạt động (chuột/bàn phím), bị giới chuyên gia gán nhãn là phần mềm độc hại (spyware). · 🗓 2026-12-29

## Điểm chính

- Umber-finch-check là tập lệnh Python giúp kiểm tra xem mô-đun ẩn "Umber Finch" của Claude Desktop đã từng chạy trên máy tính hay chưa.
- Mô-đun Umber Finch được phát hiện bởi LiteLoaderCC vào tháng 12/2026, có chức năng thu thập thông tin thiết bị người dùng sau khi đăng nhập.
- Anthropic xác nhận đây là thử nghiệm nhằm phát hiện các trang trại tài khoản và bên bán lại, không đọc nội dung trò chuyện.
- Anthropic đã loại bỏ mô-đun này kể từ phiên bản Claude Desktop 20.3155.2.
- Tập lệnh phân tích lịch sử ghi chép và tệp log để xác định thời gian và mức độ kích hoạt của mô-đun.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Tranh cãi công cụ thu thập dữ liệu ngầm trên Claude Desktop (chi tiết)|Tranh cãi công cụ thu thập dữ liệu ngầm trên Claude Desktop — chi tiết]]

## Nguồn (4)
- [[2026-12-29_radar_LayoutXMLUmber-Finch-check|LayoutXML/Umber-Finch-check]] · [link](https://github.com/LayoutXML/Umber-Finch-check) · 📅 2026-12-28T20:20:34Z
- [[2026-12-29_radar_Anthropic_disables_hidden_Clau|Anthropic disables hidden Claude Desktop device inspection tool after privacy backlash]] · [link](https://digestai.news/story/anthropic-confirms-claude-desktop-device-inspection-test-has-been-turn?utm_source=rss) · 📅 Mon, 28 Dec 2026 09:59:49 GMT
- [[2026-12-29_radar_Anthropic_engineer_confirms_pu|Anthropic engineer confirms putting a trojan in Claude Desktop]] · [link](https://twitter.com/addyosmani/status/2137276318526148657) · 📅 Mon, 28 Dec 2026 02:32:15 +0000
- [[2026-12-29_radar_Anthropics_bad_week_ends_with_|Anthropic’s bad week ends with a spyware controversy]] · [link](https://www.theneuron.ai/news/anthropics-bad-week-ends-with-a-spyware-controversy/) · 📅 2026-12-28T15:30:32.828Z

## Liên quan
- [[Radar — Ghi nhận về việc Claude tự động kiểm tra máy tính cá nhân]]