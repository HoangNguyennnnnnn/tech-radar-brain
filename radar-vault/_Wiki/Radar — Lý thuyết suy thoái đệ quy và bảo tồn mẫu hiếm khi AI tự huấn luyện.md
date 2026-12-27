---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- Recursive Self-Deterioration (RSD)
- Model Collapse
- Residual Verifier Weights
- Self-Training
- Rare Samples
updated: '2026-12-27'
status: draft
source_count: 2
---

# Lý thuyết suy thoái đệ quy và bảo tồn mẫu hiếm khi AI tự huấn luyện

> 🔬 Nghiên cứu · 2 nguồn · 🗓 🆕 Mới 2026-12-23

## Điểm chính

- Hiện tượng Suy thoái đệ quy (RSD) xảy ra khi hệ thống AI tự cải thiện liên tục bị suy giảm mục tiêu bảo vệ do sự kết hợp phức tạp giữa các cơ chế phản hồi nội tại.
- Việc kiểm tra từng cơ chế đơn lẻ không thể phát hiện RSD vì sự suy thoái xuất hiện từ các đường tương tác chéo (paths) giữa các cơ chế qua mô hình học.
- Chưng cất với trọng số verifier thặng dư (residual verifier weights) giúp khắc phục tình trạng sụp đổ mô hình (model collapse) và mất các câu trả lời xác suất thấp khi LLM tự huấn luyện.
- Phương pháp tách trọng số verifier giúp bảo toàn phân phối của mô hình giáo viên theo kỳ vọng và giảm tổn thất dự đoán trên dữ liệu kiểm thử.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Lý thuyết suy thoái đệ quy và bảo tồn mẫu hiếm khi AI tự huấn luyện (chi tiết)|Lý thuyết suy thoái đệ quy và bảo tồn mẫu hiếm khi AI tự huấn luyện — chi tiết]]

## Nguồn (2)
- [[2026-12-23_radar_Recursive_Self-Deterioration_W|Recursive Self-Deterioration: When Coupled Learning Mechanisms Undermine Self-Improvement]] · [link](https://arxiv.org/abs/2612.31822) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-23_radar_What_Language_Models_Forget_Wh|What Language Models Forget When They Train on Themselves]] · [link](https://arxiv.org/abs/2612.31826) · 📅 Tue, 22 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Khung ReSource tái chế dữ liệu phản hồi nhiễu để huấn luyện sau]]
- [[Radar — Hiện tượng Manifold Recrystallization gây suy giảm đột ngột an toàn và suy luận (chi tiết)]]
- [[Radar — Hiện tượng Manifold Recrystallization gây suy giảm đột ngột an toàn và suy luận]]