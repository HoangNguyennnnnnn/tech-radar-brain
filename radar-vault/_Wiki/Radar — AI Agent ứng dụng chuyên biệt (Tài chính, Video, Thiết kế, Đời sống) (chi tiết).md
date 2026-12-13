---
source_count: 8
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
type: note
updated: 2026-08-27
---

# AI Agent ứng dụng chuyên biệt (Tài chính, Video, Thiết kế, Đời sống) — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — AI Agent ứng dụng chuyên biệt (Tài chính, Video, Thiết kế, Đời sống)]] · 8 nguồn · 🗓 2026-08-27

## Tổng hợp đầy đủ

- **Tài chính và Thanh toán tự động**:
  - **[[Radar — AI Agent ứng dụng chuyên biệt (Tài chính, Video, Thiết kế, Đời sống)|Stripe Link CLI]]**: Giải pháp bảo mật cho phép [[AI Agent]] mua sắm thay thế người dùng. CLI này tạo ra thông tin thanh toán dùng một lần (thẻ ảo PAN hoạt động ở mọi cổng thanh toán tiêu chuẩn, không giới hạn trong hệ thống Stripe) hoặc Shared Payment Token (SPT) cho các giao thức thanh toán máy (Machine Payment Protocols). Hiện tại tính năng này mới chỉ áp dụng cho các tài khoản Link tại Mỹ.
  - **Vibe-Trading**: Tác nhân giao dịch cá nhân hỗ trợ tích hợp tài khoản thực qua cổng IBKR (Interactive Brokers). Phiên bản mới đã giải quyết được lỗi xác thực OAuth của IBKR gateway, cho phép agent sử dụng các công cụ đọc tóm tắt tài khoản và vị thế thực tế một cách an toàn.
  - **Tick-Stock-Panel (TSP)**: Môi trường làm việc định lượng tự lưu trữ cho thị trường cổ phiếu A-share (Trung Quốc). TSP tích hợp công cụ quét Polars siêu nhanh, 18 chiến lược có sẵn, hệ thống kiểm thử lịch sử (backtest), phân tích 4 chiều bằng LLM và hệ thống cảnh báo thời gian thực qua Feishu.
- **Sáng tạo nội dung và Thiết kế**:
  - **OpenMontage**: Hệ thống sản xuất video mã nguồn mở dựa trên AI Agent. Người dùng chỉ cần mô tả yêu cầu bằng ngôn ngữ tự nhiên, hệ thống sẽ tự động thực hiện nghiên cứu, viết kịch bản, tạo tài nguyên (hình ảnh/video), biên tập và kết xuất video hoàn chỉnh.
  - **UI Skills**: Thư viện kỹ năng dành cho các kỹ sư thiết kế giao diện (Design Engineers), cho phép duyệt và tải các kỹ năng UI trực tiếp từ terminal hoặc kết nối qua giao thức MCP.
  - **Awesome GPT-Image-2**: Thư viện mẫu và công cụ tạo prompt công nghiệp (Prompt as Code) cho GPT-Image-2 với hơn 500 trường hợp đảo ngược mã nguồn (reverse-engineered) và 20 mẫu công nghiệp.
- **Trợ lý cá nhân và Đời sống**:
  - **Midday**: Trợ lý doanh nghiệp AI tất cả trong một dành cho người làm việc tự do (freelancer) và doanh nhân độc lập. Ứng dụng tích hợp các tính năng theo dõi thời gian, xuất hóa đơn, Magic Inbox (tự động khớp hóa đơn với giao dịch tài chính), lưu trữ tài liệu bảo mật (Vault) và trợ lý phân tích chi tiêu.
  - **AIRI**: Trợ lý ảo đồng hành tự lưu trữ, hỗ trợ Live2D, trò chuyện giọng nói thời gian thực và có khả năng tương tác trong các trò chơi như [[Radar — Dự án tái cấu trúc game Minecraft bằng ngôn ngữ Rust|Minecraft]] hay Factorio.

---

## Nguồn (8)
- [[2026-08-27_radar_midday-aimidday|midday-ai/midday]] · [link](https://github.com/midday-ai/midday)
- [[2026-08-27_radar_stripelink-cli|stripe/link-cli]] · [link](https://github.com/stripe/link-cli)
- [[2026-08-25_radar_calesthioOpenMontage|calesthio/OpenMontage]] · [link](https://github.com/calesthio/OpenMontage)
- [[2026-08-25_radar_HKUDSVibe-Trading|HKUDS/Vibe-Trading]] · [link](https://github.com/HKUDS/Vibe-Trading)
- [[2026-08-24_radar_shy3130tick-stock-panel|shy3130/tick-stock-panel]] · [link](https://github.com/shy3130/tick-stock-panel)
- [[2026-08-24_radar_moeru-aiairi|moeru-ai/airi]] · [link](https://github.com/moeru-ai/airi)
- [[2026-08-24_radar_ibelickui-skills|ibelick/ui-skills]] · [link](https://github.com/ibelick/ui-skills)
- [[2026-08-24_radar_freestyleflyawesome-gpt-image-|freestylefly/awesome-gpt-image-2]] · [link](https://github.com/freestylefly/awesome-gpt-image-2)