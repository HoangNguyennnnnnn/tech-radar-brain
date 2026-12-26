---
source_count: 13
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-12-03
---

# Công cụ lập trình mới — ty 1.0, TLA+ trên GPU, ZAR, font và GUI Rust — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Công cụ lập trình mới — ty 1.0, TLA+ trên GPU, ZAR, font và GUI Rust]] · 13 nguồn · 🗓 2026-12-03

## Tổng hợp đầy đủ

Các công cụ và tài nguyên cho lập trình viên xuất hiện trên Hacker News và GitHub.

- ZAR (Show HN): định dạng lưu trữ thay tar/zip/7z — nén zstd song song, truy cập ngẫu nhiên tức thì, lịch sử theo commit, khử trùng lặp, mã hoá, mount FUSE; viết bằng Rust, có CLI, [[Radar — Công cụ và Framework phát triển AI|GUI]] và thư viện. [[2026-12-03_radar_Show_HN_ZAR_A_new_archive_form|nguồn]]
- SimDrop (Show HN): [[Radar — Công cụ lập trình, Tiện ích & Tin tức công nghệ đa dạng|tiện ích]] macOS đưa các iOS simulator đang chạy vào sidebar Finder để kéo-thả file vào ra. [[2026-11-28_radar_Show_HN_SimDrop_Running_iOS_si|nguồn]]
- rvoip: bộ thư viện VoIP viết bằng Rust — SIP, RTP, WebRTC, QUIC/WebTransport, Media over QUIC và agent giọng nói AI dùng chung một mô hình cuộc gọi, không cần SIP/media server bên ngoài. [[2026-11-27_radar_Rvoip_VoIP_stack_in_Rust|nguồn]]
- Intel One Mono (2023): [[Radar — Công cụ lập trình mới — ty 1.0, TLA+ trên GPU, ZAR, font và GUI Rust|font monospace]] mã nguồn mở cho lập trình viên, thiết kế (Frere-Jones Type) chú trọng người thị lực kém. [[2026-11-27_radar_Intel_One_Mono_font_2023|nguồn]]
- Emittr (Show HN): biến điện thoại Android đã root thành bàn phím/chuột USB HID thật (USB gadget ConfigFS) để thao tác máy bị khoá USB, không cần cài gì lên máy đích. [[2026-11-21_radar_Show_HN_Nobody_blocks_a_keyboa|nguồn]]
- Unref (Show HN): công cụ tìm code chết cho Python dựng trên parser của Ruff, viết bằng Rust. [[2026-11-21_radar_Show_HN_Unref_A_Python_dead_co|nguồn]]
- Warpspec (Show HN): [[Radar — Kiểm chứng hình thức và bảo đảm có chứng minh cho hệ AI|model checking]] [[Radar — Công cụ lập trình mới — ty 1.0, TLA+ trên GPU, ZAR, font và GUI Rust|TLA+]] trên GPU nhanh hơn TLC 4.600 lần (PaxosCommit trong 3,65 giây), viết bằng [[Radar — Tối ưu hóa Mô hình AI, Quantization và Kernel GPU|CUDA]]/Rust. [[2026-12-03_radar_Show_HN_Warpspec_TLA_model_che|nguồn]]
- OpenMono: [[Radar — Công cụ lập trình mới — ty 1.0, TLA+ trên GPU, ZAR, font và GUI Rust|font monospace]] mã nguồn mở của Anomaly làm cho OpenCode, dựa trên Iosevka — 9 độ đậm, 5 độ rộng, 55 ligature. [[2026-12-02_radar_OpenMono_The_open-source_mono_|nguồn]]
- [[Radar — Công cụ lập trình mới — ty 1.0, TLA+ trên GPU, ZAR, font và GUI Rust|ty 1.0]] (Astral): bộ kiểm tra kiểu và language server Python cực nhanh viết bằng Rust, thay thế mypy/Pyright/Pyrefly; đã là type checker mặc định và triển khai rộng nhất tại OpenAI. [[2026-12-02_radar_Ty_10_Fast_Python_type_checker|nguồn]]
- Show HN: sách 'Learning to Play Vim' — hướng dẫn Vim từ nền tảng đến nâng cao, viết trong 4 năm. [[2026-11-27_radar_Show_HN_I_wrote_an_entire_Vim_|nguồn]]
- Bài 'SSH is a GUI framework': SSH là luồng byte mã hoá, đa kênh, có sẵn trên mọi máy — dùng được làm nền giao diện ứng dụng qua terminal. [[2026-11-26_radar_SSH_is_a_GUI_framework|nguồn]]
- Raph Levien: 'Advice for the next 100 Rust GUIs' — khoảng 20 bộ công cụ [[Radar — Công cụ và Framework phát triển AI|GUI]] Rust ra đời trong 4,5 năm qua, mối quan tâm đang tăng nhanh. [[2026-11-22_radar_Advice_for_the_next_100_Rust_G|nguồn]]
- Alloy CSS (Show HN): dialog, menu, tab vẫn hoạt động khi tắt JavaScript. [[2026-11-21_radar_Show_HN_Alloy_CSS_dialogs_menu|nguồn]]

## Nguồn (13)
- [[2026-12-03_radar_Show_HN_ZAR_A_new_archive_form|Show HN: ZAR – A new archive format with history, deduplication, encryption]] · [link](https://github.com/brmmm3/zar-rs) · 📅 Mon, 30 Nov 2026 16:23:12 +0000
- [[2026-11-28_radar_Show_HN_SimDrop_Running_iOS_si|Show HN: SimDrop – Running iOS simulators in the macOS Finder sidebar]] · [link](https://github.com/rxliuli/sim-drop) · 📅 Thu, 26 Nov 2026 16:51:38 +0000
- [[2026-11-27_radar_Rvoip_VoIP_stack_in_Rust|Rvoip: VoIP stack in Rust]] · [link](https://github.com/eisenzopf/rvoip) · 📅 Thu, 26 Nov 2026 19:18:09 +0000
- [[2026-11-27_radar_Intel_One_Mono_font_2023|Intel One Mono font (2023)]] · [link](https://github.com/intel/intel-one-mono) · 📅 Thu, 26 Nov 2026 10:11:01 +0000
- [[2026-11-21_radar_Show_HN_Nobody_blocks_a_keyboa|Show HN: Nobody blocks a keyboard – Rooted Android as a physical USB Deck]] · [link](https://github.com/mr-anjaneyam/Emittr) · 📅 Mon, 16 Nov 2026 14:18:15 +0000
- [[2026-11-21_radar_Show_HN_Unref_A_Python_dead_co|Show HN: Unref – A Python dead code finder built on Ruff's parser]] · [link](https://github.com/Apakottur/unref) · 📅 Mon, 16 Nov 2026 13:30:30 +0000
- [[2026-12-03_radar_Show_HN_Warpspec_TLA_model_che|Show HN: Warpspec – TLA+ model checking on a GPU, 4,600× faster than TLC]] · [link](https://praveenperera.com/blog/tla-model-checking-4600x-faster-on-a-gpu/) · 📅 Wed, 02 Dec 2026 15:51:19 +0000
- [[2026-12-02_radar_OpenMono_The_open-source_mono_|OpenMono: The open-source mono font]] · [link](https://openmono.com/) · 📅 Wed, 02 Dec 2026 02:50:06 +0000
- [[2026-12-02_radar_Ty_10_Fast_Python_type_checker|Ty 1.0: Fast Python type checker and language server]] · [link](https://astral.sh/blog/ty-1.0) · 📅 Tue, 01 Dec 2026 16:55:20 +0000
- [[2026-11-27_radar_Show_HN_I_wrote_an_entire_Vim_|Show HN: I wrote an entire Vim manual over 4 years]] · [link](http://themouseless.dev/vim/) · 📅 Thu, 26 Nov 2026 14:44:22 +0000
- [[2026-11-26_radar_SSH_is_a_GUI_framework|SSH is a GUI framework]] · [link](https://zydra.sh/articles/ssh-is-a-gui-framework/) · 📅 Sat, 21 Nov 2026 14:52:41 +0000
- [[2026-11-22_radar_Advice_for_the_next_100_Rust_G|Advice for the next 100 Rust GUIs]] · [link](https://linebender.org/blog/next-100-guis/) · 📅 Sat, 21 Nov 2026 21:17:53 +0000
- [[2026-11-21_radar_Show_HN_Alloy_CSS_dialogs_menu|Show HN: Alloy CSS, dialogs, menus and tabs that work with JavaScript off]] · [link](https://alloyhtml.com/example.html) · 📅 Tue, 17 Nov 2026 15:07:09 +0000