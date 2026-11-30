---
source_count: 11
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: '2026-11-28'
---

# Tiện ích Hệ thống, Mạng và Công cụ Phát triển Phần mềm — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Tiện ích Hệ thống, Mạng và Công cụ Phát triển Phần mềm]] · 11 nguồn · 🗓 2026-11-25

## Tổng hợp đầy đủ

Tổng hợp các [[Radar — Hệ điều hành, Lập trình & Công cụ phát triển phần mềm|công cụ phát triển phần mềm]], quản lý mạng và tiện ích hệ thống đáng chú ý:
- **Hạ tầng & Workflow**: `NGINX` tiếp tục duy trì vị thế máy chủ web/reverse proxy phổ biến mã nguồn mở dưới giấy phép BSD 2-clause; `Apache Airflow` giải quyết bài toán lập lịch, quản lý và giám sát quy trình xử lý dữ liệu tự động dưới dạng mã nguồn (DAGs).
- **Công cụ Mạng & Bảo mật Mạng**: `AIVPN` nghiên cứu bảo vệ dữ liệu truyền tải bằng cách mã hóa đường ống UDP và ngụy trang gói tin (STUN/QUIC) để chống lại các thuật toán kiểm tra gói tin sâu (DPI); `honk` triển khai proxy trong suốt hiệu năng cao trên Linux bằng Rust dựa trên thiết kế eBPF của dae và sing-box.
- **Trình duyệt & Tiện ích Desktop**: `Ardia` tái cấu trúc trải nghiệm trình duyệt Chromium trên macOS với thanh bên dạng Arc, tích hợp sẵn uBlock Origin; `Vorssaint Utils` tích hợp nhiều tiện ích hệ thống (điều chỉnh âm lượng từng app, quản lý clipboard, chụp cửa sổ) vào một biểu tượng menu bar duy nhất; `BleachBit` hỗ trợ dọn dẹp bộ nhớ đệm và bảo vệ riêng tư cho Windows/Linux; `BongoCat` cung cấp mô hình Live2D phản hồi theo bàn phím/chuột.
- **Học tập AI & Game Modding**: `AI Engineering Hub` tổng hợp 93+ dự án thực tế từ cơ bản đến nâng cao về RAG, OCR và LLM agent; `CS2-Bot-Improver` là plugin cải thiện trí tuệ nhân tạo (ngắm, di chuyển, ném bom, quản lý kinh tế) cho bot trong [[Radar — Plugin Nâng cấp Trí tuệ Nhân tạo cho Bot Game|Counter-Strike 2]].

## Nguồn (11)
- [[2026-11-21_radar_nginxnginx|nginx/nginx]] · [link](https://github.com/nginx/nginx)
- [[2026-11-21_radar_apacheairflow|apache/airflow]] · [link](https://github.com/apache/airflow)
- [[2026-11-03_radar_patchy631ai-engineering-hub|patchy631/ai-engineering-hub]] · [link](https://github.com/patchy631/ai-engineering-hub)
- [[2026-11-03_radar_bleachbitbleachbit|bleachbit/bleachbit]] · [link](https://github.com/bleachbit/bleachbit)
- [[2026-11-03_radar_TheNetskyMicrosoft-Rewards-Scr|TheNetsky/Microsoft-Rewards-Script]] · [link](https://github.com/TheNetsky/Microsoft-Rewards-Script)
- [[2026-11-02_radar_vorssaintvorssaint-utils|vorssaint/vorssaint-utils]] · [link](https://github.com/vorssaint/vorssaint-utils)
- [[2026-11-01_radar_infosave2007aivpn|infosave2007/aivpn]] · [link](https://github.com/infosave2007/aivpn)
- [[2026-11-01_radar_daeuniversehonk|daeuniverse/honk]] · [link](https://github.com/daeuniverse/honk)
- [[2026-10-28_radar_ed0ardCS2-Bot-Improver|ed0ard/CS2-Bot-Improver]] · [link](https://github.com/ed0ard/CS2-Bot-Improver)
- [[2026-10-27_radar_mantrakp04ardia|mantrakp04/ardia]] · [link](https://github.com/mantrakp04/ardia)
- [[2026-10-27_radar_ayangwebBongoCat|ayangweb/BongoCat]] · [link](https://github.com/ayangweb/BongoCat)

## Liên quan
- [[Radar — Tiện ích hệ thống, công cụ mạng và quy chuẩn phần mềm]]
- [[Radar — Hạ tầng kỹ thuật, Mạng & Hiệu năng]]