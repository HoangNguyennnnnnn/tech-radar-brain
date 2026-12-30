---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-detail
updated: '2026-12-30'
status: draft
source_count: 4
---

# Tranh cãi công cụ thu thập dữ liệu ngầm trên Claude Desktop — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Tranh cãi công cụ thu thập dữ liệu ngầm trên Claude Desktop]] · 4 nguồn · 🗓 2026-12-29

## Tổng hợp đầy đủ

# KẾT QUẢ (Bản tổng hợp)

*   **Sự cố module Umber Finch:** Anthropic đối mặt với làn sóng chỉ trích gay gắt từ cộng đồng công nghệ khi bị phát hiện âm thầm tích hợp module kiểm tra thiết bị mang tên "Umber Finch" vào ứng dụng Claude Desktop.
*   **Cơ chế hoạt động:**
    *   Module này thực hiện 153 truy vấn hệ thống và lập báo cáo gồm 136 trường dữ liệu chi tiết trên hệ điều hành Windows, bao gồm định danh phần cứng, cấu hình mạng, danh sách phần mềm diệt virus và các chỉ số đo lường hoạt động người dùng (số lần nhấn phím, di chuyển chuột).
    *   Cộng đồng LiteLoaderCC phát hiện đây là một mô-đun mã hóa được máy chủ Anthropic giải mã sau khi người dùng đăng nhập để thu thập thông tin cấu hình máy.
*   **Phản hồi từ Anthropic:**
    *   Kỹ sư Addy Osmani đại diện Anthropic giải thích module được thiết kế để truy quét các trang trại tài khoản (account farms) và đối tượng bán lại tài khoản gian lận, đồng thời khẳng định không đọc nội dung trò chuyện.
    *   Sự cố diễn ra sau chuỗi biện pháp xác minh danh tính khắt khe nhằm ngăn chặn việc mua bán trái phép tài khoản tại một số khu vực như Trung Quốc.
    *   Anthropic đã tung ra bản vá ngày 28/12/2026 để xóa bỏ phần mã này trên Windows, macOS và Linux. Tính năng này đã bị vô hiệu hóa và xóa bỏ hoàn toàn từ bản cập nhật 20.3155.2.
*   **Phản ứng từ cộng đồng:**
    *   Các chuyên gia bảo mật như Gary Marcus và Nadim Kobeissi gọi module này là "spyware" do mức độ thu thập dữ liệu chuyên sâu và thiếu minh bạch.
    *   Dự án Umber-finch-check (tài khoản LayoutXML, phát triển bởi Rokas) đã cung cấp kịch bản Python (`umber_finch_check.py`) giúp người dùng kiểm tra lịch sử hoạt động của phần mềm Claude Desktop trên máy cá nhân.
    *   Công cụ của Rokas đọc các tệp log cục bộ để đưa ra 4 mức độ ghi nhận: không có dấu vết, đã khởi động, đã kích hoạt, hoặc báo cáo thiết bị đã được máy chủ Anthropic chấp nhận.

## Nguồn (4)
- [[2026-12-29_radar_LayoutXMLUmber-Finch-check|LayoutXML/Umber-Finch-check]] · [link](https://github.com/LayoutXML/Umber-Finch-check) · 📅 2026-12-28T20:20:34Z
- [[2026-12-29_radar_Anthropic_disables_hidden_Clau|Anthropic disables hidden Claude Desktop device inspection tool after privacy backlash]] · [link](https://digestai.news/story/anthropic-confirms-claude-desktop-device-inspection-test-has-been-turn?utm_source=rss) · 📅 Mon, 28 Dec 2026 09:59:49 GMT
- [[2026-12-29_radar_Anthropic_engineer_confirms_pu|Anthropic engineer confirms putting a trojan in Claude Desktop]] · [link](https://twitter.com/addyosmani/status/2137276318526148657) · 📅 Mon, 28 Dec 2026 02:32:15 +0000
- [[2026-12-29_radar_Anthropics_bad_week_ends_with_|Anthropic’s bad week ends with a spyware controversy]] · [link](https://www.theneuron.ai/news/anthropics-bad-week-ends-with-a-spyware-controversy/) · 📅 2026-12-28T15:30:32.828Z

## Liên quan
- [[Radar — Ghi nhận về việc Claude tự động kiểm tra máy tính cá nhân]]