---
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-29
---

# Học tăng cường BDRL tối ưu hóa phân bổ ngân sách lấy mẫu khi thử nghiệm — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Học tăng cường BDRL tối ưu hóa phân bổ ngân sách lấy mẫu khi thử nghiệm]] · 1 nguồn · 🗓 2026-12-29

## Tổng hợp đầy đủ

Học tăng cường từ phần thưởng xác minh được (RLVR) thường chỉ tập trung tối ưu hóa tỷ lệ thành công ở lần thử đầu tiên (pass@1). Tuy nhiên, các hệ thống AI thực tế khi triển khai thường rút nhiều mẫu (pass@k) cho mỗi câu hỏi. Bài báo (arXiv:2612.18022v1) giới thiệu phương pháp [[Radar — Học tăng cường BDRL tối ưu hóa phân bổ ngân sách lấy mẫu khi thử nghiệm|BDRL]], cho phép huấn luyện mô hình tối ưu hóa tỷ lệ thành công kỳ vọng dựa trên một phân phối ngân sách dự kiến tại thời điểm thử nghiệm.

BDRL gán trọng số lại cho từng gợi ý (prompt) dựa trên xác suất thành công của nó, giúp các gợi ý khó nhận được nhiều tín hiệu học tập hơn khi ngân sách mẫu tăng lên. Thử nghiệm so sánh với GRPO và MaxRL trên các bài toán lý luận toán (SmolLM2, Qwen3) và sinh mã (LiveCodeBench với Qwen3.5-9B) cho thấy: GRPO tuy tăng pass@1 nhưng làm suy giảm nghiêm trọng khả năng giải bài toán khi cấp ngân sách mẫu lớn (pass@4096). Trái lại, BDRL cải thiện mạnh pass@1 mà không làm mất đi độ phủ giải toán ở ngân sách cao.

---

## Nguồn (1)
- [[2026-12-15_radar_Budget-Distribution_Reinforcem|Budget-Distribution Reinforcement Learning (BDRL)]] · [link](https://arxiv.org/abs/2612.18022) · 📅 Mon, 14 Dec 2026 00:00:00 -0500