---
source_count: 14
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: '2026-11-29'
---

# Công cụ Phát triển Phần mềm, Hạ tầng Hệ thống & Trực quan hóa Dữ liệu — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Công cụ Phát triển Phần mềm, Hạ tầng Hệ thống & Trực quan hóa Dữ liệu]] · 14 nguồn · 🗓 2026-11-23

## Tổng hợp đầy đủ

Cập nhật về các công cụ hạ tầng, thư viện lập trình và [[Radar — Công cụ lập trình, Tiện ích & Tin tức công nghệ đa dạng|tiện ích]] hệ thống:
- **Trực quan hóa Dữ liệu & UI:** *deck.gl* sử dụng [[Radar — Công cụ Trực quan hóa Dữ liệu & Đồ họa Web Mức cao|WebGL2]]/WebGPU để dựng các tập dữ liệu bản đồ và hình học cực lớn theo lớp; *Perspective* cung cấp thành phần bảng dữ liệu (data grid), pivot table và biểu đồ streaming thời gian thực chạy qua WebAssembly (C++) hoặc server Python/Rust; *Motion* ra mắt thư viện hoạt họa hiện đại tương thích React, JS và Vue hỗ trợ GPU 120fps.
- **Hạ tầng Server & Deployment:** *NGINX* tiếp tục duy trì vị thế máy chủ web, load balancer và reverse proxy phổ biến; *Apache Airflow* cung cấp nền tảng lập trình và quản lý luồng công việc (workflow DAGs); *Coolify* hỗ trợ triển khai ứng dụng, cơ sở dữ liệu và 360+ dịch vụ một chạm trên server riêng qua SSH (thay thế Vercel/Heroku); *honk* là engine transparent-proxy thử nghiệm cho Linux viết bằng Rust dựa trên thiết kế eBPF của dae.
- **Tiện ích Hệ thống & Terminal:** *ScanRuler* hỗ trợ đo đạc, khớp hình học và thiết kế ngược (reverse engineering) từ file quét 3D ngay trong trình duyệt; *NyaTerm* là workspace terminal từ xa viết bằng GPUI hỗ trợ SSH, SFTP và tích hợp trợ lý AI phân tích lỗi; *PR Agent* tự động review Pull Request trên Git; *Vorssaint* gom nhiều tiện ích thanh menu trên macOS vào một phần mềm; *BleachBit* cập nhật công cụ dọn dẹp hệ thống; *Microsoft-Rewards-Script* tự động hóa tích điểm Microsoft Rewards; *CS2-Bot-Improver* cải thiện trí tuệ nhân tạo cho bot trong trò chơi [[Radar — Plugin Nâng cấp Trí tuệ Nhân tạo cho Bot Game|Counter-Strike 2]].

## Nguồn (14)
- [[2026-11-21_radar_visgldeckgl|visgl/deck.gl]] · [link](https://github.com/visgl/deck.gl)
- [[2026-11-21_radar_perspective-devperspective|perspective-dev/perspective]] · [link](https://github.com/perspective-dev/perspective)
- [[2026-11-21_radar_nginxnginx|nginx/nginx]] · [link](https://github.com/nginx/nginx)
- [[2026-11-21_radar_apacheairflow|apache/airflow]] · [link](https://github.com/apache/airflow)
- [[2026-11-04_radar_CNCKitchenScanRuler|CNCKitchen/ScanRuler]] · [link](https://github.com/CNCKitchen/ScanRuler)
- [[2026-11-03_radar_motiondivisionmotion|motiondivision/motion]] · [link](https://github.com/motiondivision/motion)
- [[2026-11-03_radar_bleachbitbleachbit|bleachbit/bleachbit]] · [link](https://github.com/bleachbit/bleachbit)
- [[2026-11-03_radar_TheNetskyMicrosoft-Rewards-Scr|TheNetsky/Microsoft-Rewards-Script]] · [link](https://github.com/TheNetsky/Microsoft-Rewards-Script)
- [[2026-11-02_radar_The-PR-Agentpr-agent|The-PR-Agent/pr-agent]] · [link](https://github.com/The-PR-Agent/pr-agent)
- [[2026-11-02_radar_vorssaintvorssaint-utils|vorssaint/vorssaint-utils]] · [link](https://github.com/vorssaint/vorssaint-utils)
- [[2026-11-01_radar_nyakangnyaterm|nyakang/nyaterm]] · [link](https://github.com/nyakang/nyaterm)
- [[2026-11-01_radar_daeuniversehonk|daeuniverse/honk]] · [link](https://github.com/daeuniverse/honk)
- [[2026-10-28_radar_ed0ardCS2-Bot-Improver|ed0ard/CS2-Bot-Improver]] · [link](https://github.com/ed0ard/CS2-Bot-Improver)
- [[2026-10-27_radar_coollabsiocoolify|coollabsio/coolify]] · [link](https://github.com/coollabsio/coolify)

## Liên quan
- [[Radar — Công cụ Trực quan hóa Dữ liệu & Đồ họa Web Mức cao]]
- [[Radar — Nền Tảng Trực Quan Hóa Dữ Liệu & Đo Lường Trình Duyệt]]
- [[Radar — Nền tảng xử lý đồ họa, trực quan hóa dữ liệu và công cụ ảnh-video mở]]