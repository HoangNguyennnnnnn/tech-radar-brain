---
type: note
tags: [type/radar, domain/tech, radar-kind/vấn-đề, radar-summary]
aliases: ["MCP", "Zapier", "Google Search Console", "AWS Quick", "Amazon Instinct", "Bảo mật AI"]
updated: 2026-12-23
status: draft
source_count: 4
---

# Rủi ro bảo mật của giao thức Model Context Protocol

> ⚠️ Vấn đề · 4 nguồn · 🗓 🆕 Mới 2026-12-23

## Vấn đề

- Giao thức MCP không có cơ chế bảo mật nội tại, tiềm ẩn 6 rủi ro lớn: prompt injection, tool poisoning, rug pulls, cấp quyền quá mức, rò rỉ API key và thiếu nhật ký truy vết. · 🗓 2026-12-23
- Endpoint MCP không chính thức của Google Search Console có thể trả về lỗi và thiếu tính năng kiểm tra dữ liệu chuyên sâu. · 🗓 2026-12-23
- Các tích hợp MCP đòi hỏi quản lý quyền truy cập chặt chẽ để tránh agent thực hiện thao tác xóa hoặc sửa dữ liệu ngoài ý muốn. · 🗓 2026-12-23

## Điểm chính

- Zapier công bố 6 nguy cơ bảo mật chính trên MCP và khuyến nghị áp dụng nguyên tắc đặc quyền tối thiểu (least-privilege).
- Các nhà nghiên cứu SEO phát hiện endpoint MCP chưa công bố của Google Search Console (`searchconsole.googleapis.com/mcp`) cung cấp dữ liệu nhấp chuột và hiển thị.
- AWS Quick tích hợp công cụ Harvey Legal AI qua MCP để truy cập kho văn bản pháp lý.
- Amazon cấp quyền cho đại lý AI bên ngoài (Instinct) truy cập danh mục hàng hóa qua Shopping MCP nhưng bắt buộc thanh toán trên trang Amazon.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Rủi ro bảo mật của giao thức Model Context Protocol (chi tiết)|Rủi ro bảo mật của giao thức Model Context Protocol — chi tiết]]

## Nguồn (4)
- [[2026-12-23_radar_AWS_adds_Harvey_Legal_AI_conne|AWS adds Harvey Legal AI connector to Quick for legal teams]] · [link](https://digestai.news/story/aws-adds-harvey-legal-ai-connector-to-quick-for-legal-teams?utm_source=rss) · 📅 Tue, 22 Dec 2026 19:38:45 GMT
- [[2026-12-23_radar_Amazon_partners_with_Instinct_|Amazon partners with Instinct for AI shopping recommendations]] · [link](https://digestai.news/story/instinct-partners-with-amazon-to-include-listings-in-product-recommend?utm_source=rss) · 📅 Mon, 21 Dec 2026 14:00:00 GMT
- [[2026-12-23_radar_Google_Search_Console_MCP_spot|Google Search Console MCP spotted, provides click data via undocumented endpoint]] · [link](https://digestai.news/story/google-search-console-mcp-spotted-provides-click-data-via-undocumented?utm_source=rss) · 📅 Tue, 22 Dec 2026 18:40:00 GMT
- [[2026-12-23_radar_Zapier_outlines_6_MCP_security|Zapier outlines 6 MCP security risks and mitigation strategies]] · [link](https://digestai.news/story/zapier-outlines-6-mcp-security-risks-and-mitigation-strategies?utm_source=rss) · 📅 Tue, 22 Dec 2026 00:00:00 GMT
