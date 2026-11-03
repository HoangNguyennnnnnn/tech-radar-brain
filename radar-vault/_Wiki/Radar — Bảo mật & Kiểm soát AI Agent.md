---
type: note
aliases:
- Sandbox Runtime
- Hallmark
- Shepherd Model Gateway
- Otari
- ARTEMIS
source_count: 5
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
updated: '2026-11-03'
---

# Bảo mật & Kiểm soát AI Agent

> 🔬 Nghiên cứu · 5 nguồn · 🗓 🆕 Mới 2026-10-27

## Điểm chính

- Tập trung vào việc tạo ra "vùng an toàn" (sandbox) để ngăn chặn Agent thực hiện các hành vi độc hại hoặc sai sót.
- Các giải pháp như Sandbox Runtime (của Anthropic) giúp giới hạn quyền truy cập hệ thống tệp và mạng ở cấp độ OS.
- Hallmark cung cấp bộ lọc thiết kế để tránh các sản phẩm đầu ra mang tính "AI-slop" (kém chất lượng, máy móc).
- Các Gateway ([[Radar — Hạ tầng LLM, Gateway và Engine Suy luận (Inference)|SMG]], Otari) đóng vai trò trung gian kiểm soát chi phí, bảo mật và định tuyến yêu cầu cho các mô hình ngôn ngữ lớn.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Bảo mật & Kiểm soát AI Agent (chi tiết)|Bảo mật & Kiểm soát AI Agent — chi tiết]]

## Nguồn (5)
- [[2026-10-26_radar_anthropicssandbox-runtime|anthropics/sandbox-runtime]] · [link](https://github.com/anthropics/sandbox-runtime)
- [[2026-10-26_radar_Nutlopehallmark|Nutlope/hallmark]] · [link](https://github.com/Nutlope/hallmark)
- [[2026-10-21_radar_smg-projectsmg|smg-project/smg]] · [link](https://github.com/smg-project/smg)
- [[2026-10-20_radar_mozilla-aiotari|mozilla-ai/otari]] · [link](https://github.com/mozilla-ai/otari)
- [[2026-10-18_radar_googleartemis|google/artemis]] · [link](https://github.com/google/artemis)

## Liên quan
- [[Radar — Suy luận LLM Cục bộ, Bảo mật AI và Môi trường Sandbox]]
- [[Radar — AI Cục bộ, Thực thi An toàn và Bộ nhớ Agent]]
- [[Radar — Đánh giá hiệu năng và Bảo mật cho AI Agent doanh nghiệp]]
- [[Radar — Môi trường Thực thi An toàn & Cô lập cho AI Agent]]
- [[Radar — Hạ tầng, Bảo mật và Quản lý AI Agent]]