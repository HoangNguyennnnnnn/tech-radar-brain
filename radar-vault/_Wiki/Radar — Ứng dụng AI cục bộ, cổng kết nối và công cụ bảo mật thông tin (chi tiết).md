---
source_count: 6
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-11-28
---

# Ứng dụng AI cục bộ, cổng kết nối và công cụ bảo mật thông tin — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Ứng dụng AI cục bộ, cổng kết nối và công cụ bảo mật thông tin]] · 6 nguồn · 🗓 2026-11-28

## Tổng hợp đầy đủ

Các ứng dụng hướng tới việc đưa trí tuệ nhân tạo về lưu trữ và xử lý cục bộ (local-first) nhằm bảo vệ quyền riêng tư và tối ưu chi phí. Jan (Bài 43) là ứng dụng mã nguồn mở thay thế ChatGPT, cho phép tải và chạy các LLM (Llama, Gemma, Qwen) 100% offline trên máy tính cá nhân. Trong mảng ghi chú tri thức, EdgeEver (Bài 4) hỗ trợ kiến trúc ba ngăn tương tự Evernote/Obsidian, hoạt động miễn phí trên Cloudflare hoặc Docker và tích hợp MCP. Đối với cuộc họp, anarlog (Bài 40) thu âm trực tiếp từ thiết bị để tạo tóm tắt và ghi chú AI cục bộ mà không cần gửi bot tham gia cuộc gọi trực tuyến.

Về hạ tầng kết nối API và cổng dịch vụ: OmniRoute (Bài 21) là một AI Gateway mã nguồn mở hỗ trợ định tuyến đến 375 nhà cung cấp mô hình, tự động tận dụng các gói free-tier và áp dụng công nghệ nén token (RTK+Caveman) giúp tiết kiệm 15–95% chi phí token.

Đối với quản trị hệ thống và bảo mật: NyaTerm (Bài 42) tích hợp AI Assistant vào ứng dụng terminal native (GPUI), hỗ trợ giải thích đầu ra terminal và đề xuất lệnh SSH/RDP an toàn. Trong lĩnh vực an ninh mạng, AiSOC (Bài 30) là giải pháp AI SOC tự host, chuẩn hóa dữ liệu cảnh báo, phân loại bằng LLM và lưu trữ mọi bước suy luận của agent vào sổ nhật ký có thể [[Radar — Công bằng, thiên kiến và kiểm duyệt nội dung bằng AI|kiểm toán]].

---

## Nguồn (6)
- [[2026-11-21_radar_tianma-ifedgeever|tianma-if/edgeever]] · [link](https://github.com/tianma-if/edgeever)
- [[2026-11-04_radar_cheaper-inferenceOmniRoute|cheaper-inference/OmniRoute]] · [link](https://github.com/cheaper-inference/OmniRoute)
- [[2026-11-03_radar_beenuarAiSOC|beenuar/AiSOC]] · [link](https://github.com/beenuar/AiSOC)
- [[2026-11-02_radar_fastreplanarlog|fastrepl/anarlog]] · [link](https://github.com/fastrepl/anarlog)
- [[2026-11-01_radar_nyakangnyaterm|nyakang/nyaterm]] · [link](https://github.com/nyakang/nyaterm)
- [[2026-11-01_radar_janhqjan|janhq/jan]] · [link](https://github.com/janhq/jan)