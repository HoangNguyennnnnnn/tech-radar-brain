---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
updated: '2026-12-26'
status: draft
source_count: 2
---

# Mô hình thế giới trong dự đoán động lực học robot — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Mô hình thế giới trong dự đoán động lực học robot]] · 2 nguồn · 🗓 2026-12-12

## Tổng hợp đầy đủ

Mô hình thế giới (World Models) đóng vai trò nền tảng trong việc dự đoán sự tiến hóa của cảnh quan và tương tác vật thể:
- RelWorld giới thiệu kiến trúc plug-in đồ thị ẩn tổ chức các phụ thuộc giữa các vật thể thông qua hai thành phần: mô hình hóa tương tác rời rạc theo thời gian (routing tin nhắn quan hệ) và tinh chỉnh trạng thái liên tục theo trọng số quan hệ. Việc thử nghiệm trên 6 mô hình gốc cho thấy RelWorld vượt trội hơn các mô hình gốc chưa chỉnh sửa và các plug-in hiện có trong các tác vụ dự đoán video, hiểu cảnh quan vật lý và lập kế hoạch theo mục tiêu.
- EgoExoWM giải quyết việc lãng phí dung lượng mô hình khi bắt mạng thần kinh học lại các quy tắc động lực học đã biết của bản thân robot. Bằng cách sử dụng một mô hình ego giải tích nhỏ để dự đoán trạng thái tương lai của chính robot, sau đó dùng kết quả này làm điều kiện cho mô hình exo học các tương tác phức tạp với môi trường xung quanh, EgoExoWM vừa tiết kiệm đáng kể tài nguyên tính toán vừa duy trì tính linh hoạt khi cấu hình robot thay đổi.

---

## Nguồn (2)
- [[2026-12-10_radar_Back_to_Structure_Refining_Obj|Back to Structure: Refining Object State Predictions in World Models with Latent Graph Representations]] · [link](https://arxiv.org/abs/2612.14321) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_EgoExoWM_Agent-Environment_Fac|EgoExoWM: Agent-Environment Factorization for World Models]] · [link](https://arxiv.org/abs/2612.13857) · 📅 Thu, 10 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Robot, AI Thể hóa & Bộ nhớ Mô hình Thế giới]]