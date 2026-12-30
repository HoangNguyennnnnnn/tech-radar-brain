---
source_count: 3
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-detail
type: note
updated: 2026-12-26
---

# An toàn và Bảo mật mô hình AI — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — An toàn và Bảo mật mô hình AI]] · 3 nguồn · 🗓 2026-12-26

## Tổng hợp đầy đủ

Nghiên cứu về **[[Radar — Chip AI Jalapeño của OpenAI|Inference]]-Time [[Radar — An toàn và Bảo mật mô hình AI|Attention Manipulation]]** (bài 2) chỉ ra một [[Radar — Cloudflare ra mắt Autonomous WAF ứng phó đợt tấn công bằng đại lý AI|lỗ hổng bảo mật]] nghiêm trọng: kẻ tấn công có thể điều hướng hoặc cắt đứt các vùng chú ý trong mô hình để ép nó thực hiện các yêu cầu độc hại. Điều này cho thấy các đánh giá an toàn hiện nay chưa đủ khi chỉ tập trung vào adversarial prompts.

Trong lĩnh vực thị giác, **FLAME** (bài 25) và **InpaintTrace** (bài 27) tập trung vào việc phát hiện các sản phẩm giả mạo từ AI. FLAME tận dụng sự khác biệt về thống kê năng lượng giữa ảnh thật và ảnh do diffusion tạo ra để định vị pixel giả mạo. InpaintTrace đóng vai trò là một benchmark quan trọng, giúp đo lường khả năng của các hệ thống phát hiện giả mạo trước các mô hình chỉnh sửa ảnh thế hệ mới, vốn đang ngày càng tinh vi và khó nhận diện.

## Nguồn (3)
- [[2026-12-26_radar_Inference-Time_Attention_Manip|Inference-Time Attention Manipulation]] · [link](https://arxiv.org/abs/2612.39943) · 📅 Fri, 25 Dec 2026 00:00:00 -0500
- [[2026-12-26_radar_Order_within_Chaos_Capturing_I|Order within Chaos: Capturing Intrinsic Energy Anomalies for AI-Manipulated Image Forgery Localization]] · [link](https://arxiv.org/abs/2606.02178) · 📅 Fri, 25 Dec 2026 00:00:00 -0500
- [[2026-12-26_radar_InpaintTrace_An_Object-Level_B|InpaintTrace: An Object-Level Benchmark for Inpainting Localization Across Time]] · [link](https://arxiv.org/abs/2612.40548) · 📅 Fri, 25 Dec 2026 00:00:00 -0500