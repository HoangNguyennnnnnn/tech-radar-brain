---
source_count: 6
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-detail
type: note
updated: 2026-11-27
---

# An Ninh AI, Bảo Mật Mạng & Tuân Thủ Xuất Bản Ứng Dụng — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — An Ninh AI, Bảo Mật Mạng & Tuân Thủ Xuất Bản Ứng Dụng]] · 6 nguồn · 🗓 2026-11-27

## Tổng hợp đầy đủ

- **[[An toàn AI]] & Red-Teaming:**
  - AiSOC (Bài 29) hệ thống SOC mã nguồn mở tự host, chuẩn hóa dữ liệu telemetry, chạy quy tắc phát hiện sự cố và sử dụng LLM agent tự điều tra sự cố bảo mật với nhật ký quyết định có thể phát lại (replayable).
  - Claude-BugHunter (Bài 15) gói kỹ năng tích hợp cho Claude Code chuyển đổi trợ lý thành công cụ đánh giá an ninh mạng: chứa 15 lệnh slash, 681 mẫu báo cáo lỗ hổng thuộc 24 lớp bảo mật và tích hợp Burp MCP.
  - Bộ sưu tập Jailbreaks (Bài 41) tổng hợp 32 prompt hệ thống, persona lock và chính sách không gian làm việc nhằm nghiên cứu xung đột chỉ thị và chống [[Radar — An ninh mạng AI, Đội ngũ SOC và Nghiên cứu Mẫu Prompt Jailbreak|Prompt Injection]] trên 26+ mô hình lớn.
- **Tuân thủ xuất bản & Công cụ Mạng:**
  - `app-store-compliance` (Bài 13) tài liệu hướng dẫn và công cụ quét mã tự động giúp các nhà phát triển và AI agent tránh các lỗi từ chối phổ biến khi nộp ứng dụng lên App Store / [[Radar — Giải pháp Ký Tài liệu Mở & Kiểm tra Tuân thủ Cửa hàng Ứng dụng|Google Play]].
  - AIVPN (Bài 48) dự án nghiên cứu phương thức ngụy trang lưu lượng UDP tunnel chống hệ thống DPI (Deep Packet Inspection) dựa trên resonance tag $O(1)$ và PFS.
  - `honk` (Bài 50) engine transparent-proxy thử nghiệm trên Linux viết bằng Rust, tích hợp TC eBPF, hỗ trợ các giao thức Shadowsocks, Trojan, Hysteria2, TUIC, Juicity.

---

## Nguồn (6)
- [[2026-11-21_radar_mjmirzaapp-store-compliance|mjmirza/app-store-compliance]] · [link](https://github.com/mjmirza/app-store-compliance)
- [[2026-11-21_radar_elementalsoulsClaude-BugHunter|elementalsouls/Claude-BugHunter]] · [link](https://github.com/elementalsouls/Claude-BugHunter)
- [[2026-11-03_radar_beenuarAiSOC|beenuar/AiSOC]] · [link](https://github.com/beenuar/AiSOC)
- [[2026-11-01_radar_togg53192-cmdjailbreaks|togg53192-cmd/jailbreaks]] · [link](https://github.com/togg53192-cmd/jailbreaks)
- [[2026-11-01_radar_infosave2007aivpn|infosave2007/aivpn]] · [link](https://github.com/infosave2007/aivpn)
- [[2026-11-01_radar_daeuniversehonk|daeuniverse/honk]] · [link](https://github.com/daeuniverse/honk)