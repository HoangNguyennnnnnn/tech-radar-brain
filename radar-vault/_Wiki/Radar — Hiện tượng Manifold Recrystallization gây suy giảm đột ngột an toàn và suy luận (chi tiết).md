---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-detail
updated: '2026-12-23'
status: draft
source_count: 1
---

# Hiện tượng Manifold Recrystallization gây suy giảm đột ngột an toàn và suy luận — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Hiện tượng Manifold Recrystallization gây suy giảm đột ngột an toàn và suy luận]] · 1 nguồn · 🗓 2026-12-15

## Tổng hợp đầy đủ

Nghiên cứu trên các dòng Qwen2.5, Phi-3.5 và Llama-3.1 giải mã ẩn số vì sao các mô hình SFT đôi khi bị "ngáo" hoặc mất an toàn bất ngờ. Khi tinh chỉnh, không gian biểu diễn nội bộ duy trì trạng thái siêu ổn định cho đến khi chạm điểm biến động tới hạn, toàn bộ không gian bị nén và xoay sang hướng khác. Việc rút lùi trọng số nhận biết rào cản (barrier-aware retraction) có thể khôi phục lại 50 điểm an toàn đã mất với chi phí tổn thất loss cực kỳ nhỏ.

---

## Nguồn (1)
- [[2026-12-15_radar_Manifold_Recrystallization_Pha|Manifold Recrystallization: Phase Transitions, Geometric Barriers, and Capability Survival in Large Language Models]] · [link](https://arxiv.org/abs/2612.17909) · 📅 Mon, 14 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Lý thuyết suy thoái đệ quy và bảo tồn mẫu hiếm khi AI tự huấn luyện]]
- [[Radar — Động lực hình học hai giai đoạn giải thích hiện tượng bộc phát ở LLM]]