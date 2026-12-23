---
type: note
aliases:
- Manifold Recrystallization
- SFT Safety Collapse
- Local Intrinsic Dimension
- LoRA Frustration
- Weight Landscape
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-summary
updated: '2026-12-23'
---

# Hiện tượng Manifold Recrystallization gây suy giảm đột ngột an toàn và suy luận

> ⚠️ Vấn đề · 1 nguồn · 🗓 🆕 Mới 2026-12-15

## Vấn đề

- Tinh chỉnh có giám sát (SFT) dù làm giảm loss đều đặn nhưng có thể kích hoạt sự sụt giảm đột ngột, không thể đảo ngược về năng lực an toàn hoặc suy luận toán học. · 🗓 2026-12-15
- Hiện tượng này kéo dài ngay cả khi đã bổ sung 50.000 mẫu huấn luyện sạch. · 🗓 2026-12-15
- Phương pháp tinh chỉnh thứ cấp LoRA gặp phải tình trạng "trở ngại hình học" (geometric frustration) nghiêm trọng khi cố gắng ngăn chặn hiện tượng này. · 🗓 2026-12-15

## Điểm chính

- Phát hiện hiện tượng "Tái tinh thể hóa đa thức" (Manifold Recrystallization): các biểu diễn lớp sâu bất ngờ xoay một góc từ $41^\circ$ đến $61^\circ$ vào một không gian con bị nén mới.
- Khi góc xoay vượt quá $60^\circ$, năng lực suy luận sụt giảm thảm hại; xoay dưới $58^\circ$ giữ được GSM8K nhưng bào mòn tính năng an toàn.
- Dịch chuyển 20% trọng số cuối cùng có thể gây rớt 50 điểm an toàn dù loss hầu như không thay đổi (dưới 0.01 NLL).
- Giới thiệu bộ dò hình học 8 câu lệnh (eight-prompt geometric probe) có khả năng [[Radar — Chuỗi thời gian và luồng dữ liệu — mô hình nền, drift, autoscaling|cảnh báo sớm]] 1.500 mẫu trước khi mô hình bị sụp đổ hành vi.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Hiện tượng Manifold Recrystallization gây suy giảm đột ngột an toàn và suy luận (chi tiết)|Hiện tượng Manifold Recrystallization gây suy giảm đột ngột an toàn và suy luận — chi tiết]]

## Nguồn (1)
- [[2026-12-15_radar_Manifold_Recrystallization_Pha|Manifold Recrystallization: Phase Transitions, Geometric Barriers, and Capability Survival in Large Language Models]] · [link](https://arxiv.org/abs/2612.17909) · 📅 Mon, 14 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Phương pháp huấn luyện, tối ưu không gian biểu diễn và tinh chỉnh LLM]]
- [[Radar — Lý thuyết suy thoái đệ quy và bảo tồn mẫu hiếm khi AI tự huấn luyện]]
- [[Radar — Kỹ thuật GGCA nâng cấp tinh chỉnh tham số hiệu quả (PEFT)]]
- [[Radar — Phân tích hiệu quả phân bổ Rank trong tinh chỉnh LoRA]]
- [[Radar — Động lực hình học hai giai đoạn giải thích hiện tượng bộc phát ở LLM]]