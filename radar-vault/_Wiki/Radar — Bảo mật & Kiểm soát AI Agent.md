---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-summary]
aliases: ["Sandbox Runtime", "Hallmark", "Shepherd Model Gateway", "Otari", "ARTEMIS", "guardrail", "chính sách agent", "ngữ cảnh triển khai"]
updated: 2026-12-04
status: draft
source_count: 6
---

# Bảo mật & Kiểm soát AI Agent

> 🔬 Nghiên cứu · 6 nguồn · 🗓 🔄 Cập nhật 2026-12-04

## Điểm chính

- Tập trung vào việc tạo ra "vùng an toàn" (sandbox) để ngăn chặn Agent thực hiện các hành vi độc hại hoặc sai sót.
- Các giải pháp như Sandbox Runtime (của Anthropic) giúp giới hạn quyền truy cập hệ thống tệp và mạng ở cấp độ OS.
- Hallmark cung cấp bộ lọc thiết kế để tránh các sản phẩm đầu ra mang tính "AI-slop" (kém chất lượng, máy móc).
- Các Gateway ([[Radar — Hạ tầng & Gateway cho LLM|SMG]], Otari) đóng vai trò trung gian kiểm soát chi phí, bảo mật và định tuyến yêu cầu cho các mô hình ngôn ngữ lớn.
- Đánh giá rào chắn an toàn của agent trong đúng ngữ cảnh triển khai, vì kết quả benchmark tĩnh không chuyển được sang môi trường sản xuất [[2026-12-03_radar_Guardrailing_in_Context_How_Ag|nguồn]].

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Bảo mật & Kiểm soát AI Agent (chi tiết)|Bảo mật & Kiểm soát AI Agent — chi tiết]]

## Nguồn (6)
- [[2026-12-03_radar_Guardrailing_in_Context_How_Ag|Guardrailing in Context: How Agentic Behavior with Policy Design Protects Users in Context]] · [link](https://arxiv.org/abs/2612.02844) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-10-26_radar_anthropicssandbox-runtime|anthropics/sandbox-runtime]] · [link](https://github.com/anthropics/sandbox-runtime)
- [[2026-10-26_radar_Nutlopehallmark|Nutlope/hallmark]] · [link](https://github.com/Nutlope/hallmark)
- [[2026-10-21_radar_smg-projectsmg|smg-project/smg]] · [link](https://github.com/smg-project/smg)
- [[2026-10-20_radar_mozilla-aiotari|mozilla-ai/otari]] · [link](https://github.com/mozilla-ai/otari)
- [[2026-10-18_radar_googleartemis|google/artemis]] · [link](https://github.com/google/artemis)
