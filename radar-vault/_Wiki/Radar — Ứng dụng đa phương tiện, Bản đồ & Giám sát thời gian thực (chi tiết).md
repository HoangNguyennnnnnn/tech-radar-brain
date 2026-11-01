---
source_count: 8
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: '2026-08-31'
---

# Ứng dụng đa phương tiện, Bản đồ & Giám sát thời gian thực — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Ứng dụng đa phương tiện, Bản đồ & Giám sát thời gian thực]] · 8 nguồn · 🗓 2026-08-30

## Tổng hợp đầy đủ

- **God's Eye View**: Trình mô phỏng vệ tinh do thám chạy trực tiếp trên trình duyệt sử dụng dữ liệu thực tế công cộng (flight transponders, ship beacons, seismographs...). Hỗ trợ điều khiển bằng giọng nói thông qua [[AI Agent]] thời gian thực.
- **World Monitor**: Bảng điều khiển thông tin tình báo toàn cầu thời gian thực. Tích hợp công cụ bản đồ kép (3D globe và WebGL flat map), chỉ số bất ổn quốc gia (CII v8), radar tài chính và khả năng chạy hoàn toàn ngoại tuyến ([[Radar — Hệ sinh thái AI Agent & Công cụ Phát triển|local AI]]) thông qua Ollama. Đóng gói ứng dụng desktop bằng Tauri 2.
- **FlightScnr Pi**: Thiết bị theo dõi radar hàng không/hàng hải cá nhân. Sử dụng màn hình cảm ứng tròn 720x720, tích hợp dữ liệu thời tiết Tomorrow.io, dữ liệu động đất USGS, bản đồ cháy rừng và âm thanh LiveATC trực tiếp.
- **GPT-SoVITS**: Công cụ chuyển đổi giọng nói (TTS) mạnh mẽ. Hỗ trợ Zero-shot TTS (chỉ cần 5 giây mẫu giọng nói) và Few-shot TTS (fine-tune với 1 phút dữ liệu). Phiên bản v2 ProPlus đạt tốc độ suy luận cực nhanh (RTF 0.014 trên card RTX 4090).
- **wacrm**: Bản mẫu CRM tự lưu trữ cho WhatsApp Business API. Hỗ trợ hộp thư chung cho nhiều nhân viên, phễu bán hàng Kanban, tự động hóa không mã (no-code) và tích hợp AI soạn thảo câu trả lời dựa trên cơ sở tri thức cục bộ (Postgres full-text hoặc pgvector).
- **OmniGet**: Ứng dụng desktop mã nguồn mở hỗ trợ tải khóa học (Udemy, Hotmart...), video (YouTube, TikTok, X...) từ hơn 1.800 trang web mà không cần dòng lệnh, tích hợp sẵn trình phát và đọc sách.
- **Music Assistant**: Trình quản lý thư viện phương tiện mã nguồn mở, kết nối các dịch vụ streaming với hệ thống loa trong nhà, hoạt động tối ưu khi kết hợp với Home Assistant.

---

## Nguồn (8)
- [[2026-08-29_radar_music-assistantserver|music-assistant/server]] · [link](https://github.com/music-assistant/server)
- [[2026-08-29_radar_koala73worldmonitor|koala73/worldmonitor]] · [link](https://github.com/koala73/worldmonitor)
- [[2026-08-29_radar_bilawalsidhugods-eye-view|bilawalsidhu/gods-eye-view]] · [link](https://github.com/bilawalsidhu/gods-eye-view)
- [[2026-08-29_radar_ArnasDonwacrm|ArnasDon/wacrm]] · [link](https://github.com/ArnasDon/wacrm)
- [[2026-08-28_radar_yashmulgaonkarFlightScnr_Pi|yashmulgaonkar/FlightScnr_Pi]] · [link](https://github.com/yashmulgaonkar/FlightScnr_Pi)
- [[2026-08-28_radar_tonhowtfomniget|tonhowtf/omniget]] · [link](https://github.com/tonhowtf/omniget)
- [[2026-08-28_radar_home-assistantcore|home-assistant/core]] · [link](https://github.com/home-assistant/core)
- [[2026-08-28_radar_RVC-BossGPT-SoVITS|RVC-Boss/GPT-SoVITS]] · [link](https://github.com/RVC-Boss/GPT-SoVITS)

## Liên quan
- [[Radar — Giám sát địa lý, Không gian & Mô phỏng thời gian thực]]