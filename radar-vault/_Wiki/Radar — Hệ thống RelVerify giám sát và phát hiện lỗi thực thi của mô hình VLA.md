---
aliases:
- RelVerify
- VLA Failure Detection
- Relational State
- Execution Monitoring
- Task Progress
- LIBERO-10
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-summary
type: note
updated: 2026-12-22
---

# Hệ thống RelVerify giám sát và phát hiện lỗi thực thi của mô hình VLA

> 📄 Thông tin · 1 nguồn · 🗓 🆕 Mới 2026-12-22

## Điểm chính

- RelVerify là công cụ giám sát bên ngoài phát hiện lỗi thực thi của mô hình VLA bằng cách theo dõi sự thay đổi quan hệ giữa các vật thể (object-relation changes).
- LLM tự động tạo bản tả tiến trình kỳ vọng về sự thay đổi quan hệ vật thể dựa trên câu lệnh và trạng thái ban đầu.
- Bộ xác minh định hình (deterministic [[Radar — Kiểm chứng, đánh giá và an toàn AI|verifier]]) so sánh thực tế với bản tả tiến trình để duy trì diễn giải tiến độ và phát hiện sai lệch ngữ nghĩa.
- Đạt tỷ lệ khớp chính xác 91.0% trong việc theo dõi bước hoàn thành và đạt độ gợi nhớ lỗi cấp episode 93.7% trên LIBERO-10 mà không có báo động giả (false positive).
- Kiểm chứng thành công trong môi trường thử nghiệm với robot thực tế.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Hệ thống RelVerify giám sát và phát hiện lỗi thực thi của mô hình VLA (chi tiết)|Hệ thống RelVerify giám sát và phát hiện lỗi thực thi của mô hình VLA — chi tiết]]

## Nguồn (1)
- [[2026-12-22_radar_RelVerify_Detecting_VLA_Execut|RelVerify: Detecting VLA Execution Failures via Task-Critical Relational State Specifications]] · [link](https://arxiv.org/abs/2612.30140) · 📅 Mon, 21 Dec 2026 00:00:00 -0500