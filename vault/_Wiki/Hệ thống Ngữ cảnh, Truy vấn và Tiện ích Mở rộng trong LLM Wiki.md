---
source_count: 1
sources:
- '[[2026-06-20_GitHub_-_nashsullm_wiki_LLM_Wiki_is_a_cr|2026-06-20 GitHub - nashsullm
  wiki LLM Wiki is a cr]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
summary: "Cấu hình cửa sổ ngữ cảnh, phân bổ ngân sách token và các tính năng truy xuất trong hệ thống LLM Wiki."
aliases: []
---

# Hệ thống Ngữ cảnh, Truy vấn và Tiện ích Mở rộng trong LLM Wiki

Cấu hình cửa sổ ngữ cảnh, phân bổ ngân sách token, tính năng Deep Research và tích hợp tiện ích mở rộng trong LLM Wiki.

## Cửa sổ Ngữ cảnh và Phân bổ Ngân sách Token
Hệ thống [[LLM Wiki]] cung cấp khả năng cấu hình linh hoạt cửa sổ ngữ cảnh (Context window) thông qua thanh trượt dao động từ $4,000$ đến $1,000,000$ tokens ($4\text{K}$ đến $1\text{M}$ tokens) 37, 49. Pipeline truy xuất và phân bổ ngân sách token (Budget Control) được chia theo tỷ lệ cố định để tối ưu hóa hiệu năng sinh dữ liệu:
- **Wiki Pages:** $60\%$ dung lượng ngữ cảnh 38, 50.
- **Chat History:** $20\%$ dung lượng ngữ cảnh 38, 50.
- **System Prompts:** $15\%$ dung lượng ngữ cảnh 38, 50.
- **[[Wiki Index]]:** $5\%$ dung lượng ngữ cảnh 38, 50.

Độ sâu lịch sử mặc định cho các phiên trò chuyện (Chat history) là $10$ thông điệp, đồng thời giới hạn mặc định cho số lượng tin nhắn được gửi dưới dạng ngữ cảnh cũng được ấn định là $10$ 40, 41. Việc kích hoạt Vector Search đã cải thiện đáng kể độ hồi tưởng tổng thể (Recall) của pipeline truy xuất từ $58.2\%$ lên $71.4\%$ 39.

## Tính năng Nghiên cứu Sâu và Giao diện Hiển thị
Tính năng nghiên cứu sâu (Deep Research) tích hợp khả năng tìm kiếm web đa truy vấn thông qua các nhà cung cấp như Tavily, SerpApi hoặc SearXNG 11. Hàng đợi tác vụ cho Deep Research hỗ trợ xử lý đồng thời tối đa 3 tác vụ 45. 

Trong quá trình sinh nội dung, tính năng hiển thị suy nghĩ dòng chảy ([[Thinking display]]) cung cấp màn hình cuộn 5 dòng kèm hiệu ứng mờ dần theo độ mờ (opacity fade) 42. Hệ thống hỗ trợ định dạng công thức toán học nội tuyến và khối thông qua thư viện KaTeX (`remark-math` và `rehype-katex`) 43, kết hợp với hệ thống dự phòng ký tự Unicode (Unicode fallback) gồm hơn 100 ánh xạ ký tự cho các kýý hiệu đơn giản bên ngoài khối toán học 44.

## Tích hợp Hệ sinh thái và Công cụ Hỗ trợ
Ứng dụng tích hợp máy chủ MCP cục bộ nằm trong thư mục `mcp-server/` 66. Người dùng có thể cài đặt sẵn kỹ năng tác nhân (LLM Wiki Skill) thông qua câu lệnh:
\[ \text{npx skills add https://github.com/nashsu/llm\_wiki\_skill.git --skill llm\_wiki\_skill} \]
67

Để đảm bảo tính tương thích đa nền tảng trên hơn 22 tệp mã nguồn, hệ thống áp dụng một hàm chuẩn hóa đường dẫn thống nhất gọi là `normalizePath` 51, cùng với khả năng tương thích hoàn toàn với hệ thống kho lưu trữ ghi chú [[Obsidian]] để các thư mục wiki được sinh ra có thể hoạt động như một vault [[Obsidian (software)|Obsidian]] chuẩn mực 9.

## Liên quan
- [[Prompt engineering]]
- [[Large Language Model]]
- [[LLM Wiki v2 và Các Mở rộng Nâng cao]]
- [[LLM Agent and Tool Integration in LCLM]]
- [[LLM Wiki Graph & Search Signals]]
- [[Mem0]]
- [[LLM Wiki Pattern by Andrej Karpathy]]
- [[LLM Wiki Compiler]]
- [[LLM Wiki API & Local Server]]
- [[Kiến trúc Tự động hóa và Kiểm tra Sức khỏe LLM Wiki]]
- [[LLM Wiki Context Window & Budget Control]]