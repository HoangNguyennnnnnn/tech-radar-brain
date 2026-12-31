---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-detail
updated: '2026-12-31'
status: draft
source_count: 4
---

# Rủi ro bảo mật của giao thức Model Context Protocol — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Rủi ro bảo mật của giao thức Model Context Protocol]] · 4 nguồn · 🗓 2026-12-23

## Tổng hợp đầy đủ

Zapier đã đưa ra cảnh báo về việc giao thức Model Context Protocol (MCP) ngày càng được áp dụng rộng rãi nhưng thiếu đi các khung bảo mật sẵn có. Sáu rủi ro lớn được chỉ ra bao gồm: prompt injection ẩn trong dữ liệu, tool poisoning (chèn mã độc vào mô tả công cụ), cấp quyền vượt quá nhu cầu, lộ credential trong tệp cấu hình, máy chủ chưa được kiểm duyệt và thiếu nhật ký ghi nhận hành vi của agent. Zapier khuyến nghị người dùng chuyển sang cơ chế đăng nhập OAuth, khởi chạy ở chế độ chỉ đọc (read-only) và yêu cầu con người phê duyệt cho các thao tác ghi/xóa.

Cùng thời điểm, cộng đồng SEO phát hiện Google đang âm thầm thử nghiệm endpoint MCP tại địa chỉ `searchconsole.googleapis.com/mcp`, cho phép các mô hình AI trực tiếp truy vấn số lượt nhấp, lượt hiển thị, CTR và vị trí hiển thị mà không cần qua bên thứ ba. Trong khi đó, các doanh nghiệp lớn tiếp tục mở rộng MCP: AWS Quick tích hợp Harvey Legal AI connector để truy vấn dữ liệu pháp lý và luật thuế Vương quốc Anh; Amazon hợp tác với Instinct cho phép đại lý AI này tìm kiếm danh mục sản phẩm thông qua Shopping MCP trên ứng dụng tin nhắn, mặc dù người dùng vẫn phải hoàn tất giao dịch trực tiếp trên hệ thống của Amazon.

---

## Nguồn (4)
- [[2026-12-23_radar_AWS_adds_Harvey_Legal_AI_conne|AWS adds Harvey Legal AI connector to Quick for legal teams]] · [link](https://digestai.news/story/aws-adds-harvey-legal-ai-connector-to-quick-for-legal-teams?utm_source=rss) · 📅 Tue, 22 Dec 2026 19:38:45 GMT
- [[2026-12-23_radar_Amazon_partners_with_Instinct_|Amazon partners with Instinct for AI shopping recommendations]] · [link](https://digestai.news/story/instinct-partners-with-amazon-to-include-listings-in-product-recommend?utm_source=rss) · 📅 Mon, 21 Dec 2026 14:00:00 GMT
- [[2026-12-23_radar_Google_Search_Console_MCP_spot|Google Search Console MCP spotted, provides click data via undocumented endpoint]] · [link](https://digestai.news/story/google-search-console-mcp-spotted-provides-click-data-via-undocumented?utm_source=rss) · 📅 Tue, 22 Dec 2026 18:40:00 GMT
- [[2026-12-23_radar_Zapier_outlines_6_MCP_security|Zapier outlines 6 MCP security risks and mitigation strategies]] · [link](https://digestai.news/story/zapier-outlines-6-mcp-security-risks-and-mitigation-strategies?utm_source=rss) · 📅 Tue, 22 Dec 2026 00:00:00 GMT

## Liên quan
- [[Radar — Phát hiện lỗ hổng bảo mật trên MCP Server với MCP-TRIDENT]]