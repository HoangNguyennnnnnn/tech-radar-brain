---
type: note
tags: [type/radar, domain/tech, radar-kind/thông-tin, radar-detail]
updated: 2026-12-27
status: draft
source_count: 5
---

# Hệ thống biên dịch và tăng tốc thực thi mã nguồn — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Hệ thống biên dịch và tăng tốc thực thi mã nguồn]] · 5 nguồn · 🗓 2026-12-27

## Tổng hợp đầy đủ

Các dự án tập trung tối ưu hóa mức hệ thống và công cụ biên dịch:
- **FTLC (Bài 23 & 26):** Bản đầy đủ (`rysana-os/ftlc`) là trình biên dịch C23/C++23 tĩnh, không phụ thuộc thư viện ngoài, hỗ trợ plugin chạy ở tốc độ native và tạo file thực thi tối ưu cho x86-64, arm64, macOS, Windows. Bản WebAssembly (`RysanaOS/FTLC`) là trình biên dịch nhỏ gọn cho tập con C/C++, tích hợp gập hằng số (constant folding) để nén module WASM xuống chỉ vài chục byte.
- **Lone Lisp (Bài 14):** Trình thông dịch Lisp độc lập, giao tiếp trực tiếp với Linux system calls mà không cần bất kỳ dependency nào (kể cả libc).
- **Sccache (Bài 51):** Công cụ cache biên dịch từ Mozilla tương tự ccache nhưng mở rộng hỗ trợ Rust, CUDA, ROCm HIP và biên dịch phân tán an toàn (mã hóa, sandbox).
- **Wirelab (Bài 30):** Dự án máy chủ và client HTTP được thiết kế bằng các phương pháp kiểm chứng hình thức để đạt hiệu năng và độ bảo mật cao nhất.

---

## Nguồn (5)
- [[2026-12-27_radar_Show_HN_Lone_Lisp_a_Freestandi|Show HN: Lone Lisp, a Freestanding Lisp for Linux]] · [link](https://github.com/lone-lang/lone) · 📅 Tue, 22 Dec 2026 18:58:47 +0000
- [[2026-12-27_radar_rysana-osftlc|rysana-os/ftlc]] · [link](https://github.com/rysana-os/ftlc) · 📅 2026-12-25T16:00:50Z
- [[2026-12-27_radar_RysanaOSFTLC|RysanaOS/FTLC]] · [link](https://github.com/RysanaOS/FTLC) · 📅 2026-12-26T12:26:00Z
- [[2026-12-27_radar_davidfowlwirelab|davidfowl/wirelab]] · [link](https://github.com/davidfowl/wirelab) · 📅 2026-12-26T02:48:49Z
- [[2026-12-26_radar_mozillasccache|mozilla/sccache]] · [link](https://github.com/mozilla/sccache)
