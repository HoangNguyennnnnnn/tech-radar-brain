---
type: note
tags: [type/radar, domain/tech, radar-kind/thông-tin, radar-detail]
updated: 2026-12-03
status: draft
source_count: 8
---

# Trợ lý AI desktop cục bộ, ứng dụng bàn làm việc và tự động hóa tác vụ — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Trợ lý AI desktop cục bộ, ứng dụng bàn làm việc và tự động hóa tác vụ]] · 8 nguồn · 🗓 2026-12-03

## Tổng hợp đầy đủ

Xu hướng cá nhân hóa và bảo mật dữ liệu thúc đẩy sự phát triển của các công cụ AI chạy cục bộ và trợ lý chuyên biệt:
- **Ứng dụng AI cá nhân & Ghi chú:** Jan AI cho phép người dùng tải và vận hành các mô hình LLM mở (Llama, Gemma, Qwen) hoàn toàn ngoại tuyến, hỗ trợ máy chủ tương thích OpenAI API tại localhost. anarlog cung cấp giải pháp ghi chép cuộc họp riêng tư không cần bot tham dự cuộc gọi, xử lý âm thanh và trích xuất tệp Markdown cục bộ. EdgeEver ra đời như giải pháp thay thế Evernote/Obsidian, kết hợp luồng công việc 3 ngăn truyền thống với kiến trúc dữ liệu mở và tích hợp [[AI Agent]].
- **Công cụ làm việc chuyên dụng:** NyaTerm là phần mềm terminal (SSH, Telnet, RDP) viết bằng GPUI tích hợp AI Assistant hỗ trợ giải thích lỗi, phân tích đầu ra terminal và đề xuất lệnh theo thời gian thực. Đối với mảng kinh doanh, Harvey vận hành như một đại lý bán hàng tự động, tự thực hiện quy trình tìm kiếm lead, soạn email cá nhân hóa và xử lý phản hồi mà không mất phí API riêng biệt.
- **Tương tác nhà thông minh và trợ lý ảo:** Dự án ha-mcp cung cấp máy chủ Model Context Protocol (MCP) chính thức cho Home Assistant, giúp người dùng điều khiển thiết bị thông minh và quản lý tự động hóa bằng ngôn ngữ tự nhiên. Trong khi đó, OpenMausBot mang lại trải nghiệm làm việc với nhóm chatbot AI nhiều cá tính trên giao diện máy tính cá nhân.
---
Xu hướng chuyển dịch xử lý dữ liệu về máy cá nhân (local-first) nhằm đảm bảo quyền riêng tư và loại bỏ chi phí duy trì hàng tháng:
- **Quản lý tri thức & Ghi chú**: `EdgeEver` là giải pháp thay thế cho Evernote/Obsidian với kiến trúc 3 ngăn truyền thống, hỗ trợ đồng bộ đa nền tảng và tích hợp MCP; `anarlog` (thay thế Granola) ghi lại âm thanh hệ thống trực tiếp để tóm tắt cuộc họp mà không cần bot truy cập vào phòng họp, dữ liệu lưu trữ dưới dạng file SQLite local.
- **Trợ lý LLM và Terminal Offline**: `Jan` cung cấp giao diện desktop thay thế ChatGPT, hỗ trợ tải và vận hành mô hình từ HuggingFace offline hoàn toàn hoặc kết nối qua API. `NyaTerm` là terminal tích hợp sẵn AI Assistant giúp giải thích output, phân tích lỗi và đề xuất lệnh thực thi an toàn.
- **Kết nối IoT/Smart Home**: `ha-mcp` triển khai máy chủ Model Context Protocol (MCP) cho Home Assistant, cho phép các trợ lý AI điều khiển thiết bị thông minh, truy vấn trạng thái và quản lý kịch bản tự động hóa bằng ngôn ngữ tự nhiên.
Xu hướng local-first mang lại khả năng làm việc riêng tư, độc lập với đám mây:
- **Ghi chú & Năng suất:** *EdgeEver* là ứng dụng ghi chú AI mã nguồn mở thay thế Evernote/Obsidian với giao diện 3 ngăn truyền thống, hỗ trợ đồng bộ đa nền tảng và có thể chạy miễn phí trên Cloudflare Quota hoặc Docker; *Anarlog* là giải pháp ghi chú cuộc họp riêng tư thay thế Granola, ghi âm trực tiếp từ thiết bị (không gửi bot vào họp), chuyển văn bản và tóm tắt bằng các mô hình chạy nội bộ trên máy.
- **Trợ lý AI Cục bộ:** *Jan* cung cấp giao diện thay thế ChatGPT chạy offline 100%, hỗ trợ tải các mô hình mã nguồn mở từ HuggingFace (Llama, Gemma, Qwen), tích hợp giao thức MCP và dựng máy chủ API tương thích OpenAI tại localhost:1337; *OpenMausBot* là ứng dụng chat đa đại lý mã nguồn mở (thay thế Grok Bot / Manus), cho phép mỗi đại lý chạy trên mô hình local hoặc cloud riêng với không gian làm việc độc lập.
- **Trình duyệt Web:** *Ardia* là trình duyệt Chromium miễn phí cho macOS kết hợp thiết kế thanh bên của Arc, tích hợp sẵn uBlock Origin, loại bỏ các kết nối theo dõi của Google và hỗ trợ chia đa màn hình.

## Nguồn (8)
- [[2026-11-21_radar_tianma-ifedgeever|tianma-if/edgeever]] · [link](https://github.com/tianma-if/edgeever)
- [[2026-11-02_radar_fastreplanarlog|fastrepl/anarlog]] · [link](https://github.com/fastrepl/anarlog)
- [[2026-11-01_radar_nyakangnyaterm|nyakang/nyaterm]] · [link](https://github.com/nyakang/nyaterm)
- [[2026-11-01_radar_milind-soniOpenMausBot|milind-soni/OpenMausBot]] · [link](https://github.com/milind-soni/OpenMausBot)
- [[2026-11-01_radar_janhqjan|janhq/jan]] · [link](https://github.com/janhq/jan)
- [[2026-11-01_radar_ethanplusaiharvey|ethanplusai/harvey]] · [link](https://github.com/ethanplusai/harvey)
- [[2026-10-28_radar_homeassistant-aiha-mcp|homeassistant-ai/ha-mcp]] · [link](https://github.com/homeassistant-ai/ha-mcp)
- [[2026-10-27_radar_mantrakp04ardia|mantrakp04/ardia]] · [link](https://github.com/mantrakp04/ardia)
