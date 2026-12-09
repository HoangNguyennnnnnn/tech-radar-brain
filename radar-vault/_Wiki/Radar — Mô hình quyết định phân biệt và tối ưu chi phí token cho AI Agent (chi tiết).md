---
source_count: 3
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-09
---

# Mô hình quyết định phân biệt và tối ưu chi phí token cho AI Agent — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Mô hình quyết định phân biệt và tối ưu chi phí token cho AI Agent]] · 3 nguồn · 🗓 2026-12-09

## Tổng hợp đầy đủ

Nghiên cứu về chi phí token trong agent lập trình cho thấy phần lớn token bị tiêu tốn do khung điều khiển ([[Radar — Agent tự cải thiện — tiến hoá harness và thiết kế agent tự động|harness]]) chứ không phải do chính mô hình. Bài báo về agent *[[Radar — Mô hình quyết định phân biệt và tối ưu chi phí token cho AI Agent|puq code]]* chỉ ra rằng việc hạ mức nỗ lực (effort) từ cao xuống trung bình giúp tiết kiệm 17–40% chi phí, trong khi các bộ tối ưu hoá cấu trúc bộ nhớ đệm giúp giảm 51% chi phí trên Claude Opus 5.5. 

Để giải quyết vấn đề này, kiến trúc mô hình quyết định phân biệt (Discriminative Decision Models) nổi lên như giải pháp thay thế hiệu quả. Dự án mã nguồn mở *Kev* ra mắt các mô hình nhỏ (từ 0.8B chạy trên laptop đến 27B cho GPU dữ liệu) xử lý các câu hỏi đúng/sai, chọn lọc và chấm điểm trong cùng một yêu cầu, tương thích trực tiếp với SDK của TypeSafe. Tương tự, nghiên cứu về *MedDecisionBench* cho thấy với 9 bước quyết định phổ biến trong AI y tế, việc chuyển từ LLM sinh văn bản sang mô hình phân biệt Jev giúp giảm chi phí 228 lần và tăng tốc độ xử lý hơn 10 lần mà vẫn duy trì độ chính xác tiệm cận mô hình thương mại hàng đầu.

---

## Nguồn (3)
- [[2026-12-09_radar_Where_the_Tokens_Go_Decision_M|Where the Tokens Go: Decision Models and Harness Optimizations in a Production Coding Agent]] · [link](https://arxiv.org/abs/2612.11850) · 📅 Wed, 09 Dec 2026 00:00:00 -0500
- [[2026-12-09_radar_jaredpalmerkev|jaredpalmer/kev]] · [link](https://github.com/jaredpalmer/kev)
- [[2026-12-09_radar_Where_Decisions_End_and_Genera|Where Decisions End and Generation Begins: Discriminative Decision Primitives for Medical Agents]] · [link](https://arxiv.org/abs/2612.11744) · 📅 Wed, 09 Dec 2026 00:00:00 -0500