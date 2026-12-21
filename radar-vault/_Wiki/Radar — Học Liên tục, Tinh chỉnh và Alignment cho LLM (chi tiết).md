---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-12-21
status: draft
source_count: 3
---

# Học Liên tục, Tinh chỉnh và Alignment cho LLM — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Học Liên tục, Tinh chỉnh và Alignment cho LLM]] · 3 nguồn · 🗓 2026-12-21

## Tổng hợp đầy đủ

Việc duy trì tri thức cũ trong quá trình tinh chỉnh liên tục (Continual Learning) là thách thức lớn của các mô hình ngôn ngữ. Khung làm việc Gradient Skill Decomposition (GSD) giải quyết vấn đề này bằng cách nén đạo hàm loss theo từng ví dụ, đối sánh với các nhãn kỹ năng do con người định nghĩa và bảo tồn các hướng kỹ năng đó trong không gian tham số. Khi thực hiện tinh chỉnh liên tục qua 6 tác vụ toán và lập trình trên MiniCPM5-1B, GSD giúp tăng độ chính xác cuối cùng từ 12.5 đến 18.0 điểm phần trăm so với LoRA tiêu chuẩn mà không cần lưu trữ hay phát lại dữ liệu cũ (replay).

Trong mảng kiểm soát hành vi mô hình, kỹ thuật Persona Prompting thường khiến LLM rò rỉ định kiến khi gặp các định danh không liên quan hoặc bỏ qua định danh phù hợp. Kỹ thuật học tăng cường CIFR đưa ra cơ chế thưởng/phạt dựa trên kiểm chứng phản thực tế (counterfactual invariance) và thứ tự độ trung thực (fidelity ordering). CIFR giúp cắt giảm tỷ lệ đưa ra quyết định sai do nhân vật không liên quan từ 23.4% xuống 6.1%, đồng thời nâng chỉ số trung thực Kendall's $\tau$ từ 0.31 lên 0.58.

Tuy nhiên, việc đánh giá sự đóng góp của từng bước suy luận (credit assignment) trong học tăng cường với phần thưởng xác minh được (RLVR) vẫn còn nhiều hạn chế. Kết quả từ bộ benchmark CA-VAL (gồm ~3,000 bước suy luận toán học từ OLMo-3-7B) chứng minh các tín hiệu tự dẫn xuất từ chính mô hình như token entropy hay OPSD có tương quan rất thấp (tối đa 0.246) với giá trị thực tế Monte Carlo, đồng thời không hiệu quả hơn xác suất thông thường trong việc phát hiện các bước toán học bị lỗi.

---

## Nguồn (3)
- [[2026-12-17_radar_CIFR_Reinforcing_Persona_Robus|CIFR: Reinforcing Persona Robustness and Fidelity]] · [link](https://arxiv.org/abs/2612.23695) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_CA-VAL_Can_Language_Models_The|CA-VAL: Can Language Models Themselves Provide Reliable Step-Level Credit Assignment Signals?]] · [link](https://arxiv.org/abs/2612.23691) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_Aligning_Human_and_Machine_Ski|Aligning Human and Machine Skills for Continual Learning]] · [link](https://arxiv.org/abs/2612.23431) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
