---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-summary
aliases:
- Action-in-Transit
- SmolVLA
- pi0
- Cyber-physical security
- VLA Inference
updated: '2026-12-18'
status: draft
source_count: 1
---

# Lỗ hổng an ninh mạng Action-in-Transit trong điều khiển robot từ xa

> ⚠️ Vấn đề · 1 nguồn · 🗓 🆕 Mới 2026-12-15

## Vấn đề

- Việc truyền các khối hành động (action chunks) trong suy luận VLA từ xa tạo ra khoảng trống thời gian dễ bị can thiệp giữa lúc dự đoán và thực thi. · 🗓 2026-12-15
- Các đòn tấn công can thiệp dữ liệu làm sụt giảm nghiêm trọng tỷ lệ hoàn thành tác vụ của robot (tỷ lệ thành công của SmolVLA giảm từ 0.87 xuống 0.17, $\pi_0$ từ 0.97 xuống 0.20). · 🗓 2026-12-15
- Các cơ chế kiểm tra an toàn cục bộ trên robot (robot-local checks) dễ bị qua mặt, gặp khó khăn trong việc phát hiện đòn tấn công làm trễ (delay) và hiệu chỉnh lệch chuẩn. · 🗓 2026-12-15

## Điểm chính

- Đánh giá 5 dạng tấn công Action-in-Transit (trễ, giữ chọn lọc, phát lại, chỉnh sửa có giới hạn, bỏ tin) trên SmolVLA và $\pi_0$ trong môi trường LIBERO.
- Cuộc tấn công làm trễ 500 ms mỗi khối hành động khiến tỷ lệ thành công của $\pi_0$ giảm từ 0.97 xuống 0.20 trong điều kiện thực thi đồng bộ.
- Tăng số lượng hành động thực thi trên mỗi khối giúp $\pi_0$ chịu đựng độ trễ tốt hơn gấp đôi.
- Bộ kiểm tra an toàn tại chỗ phát hiện được hầu hết lỗi phát lại và sai số SmolVLA (29/30 và 24/30), nhưng chỉ phát hiện được 11/30 trường hợp bị làm trễ.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Lỗ hổng an ninh mạng Action-in-Transit trong điều khiển robot từ xa (chi tiết)|Lỗ hổng an ninh mạng Action-in-Transit trong điều khiển robot từ xa — chi tiết]]

## Nguồn (1)
- [[2026-12-15_radar_Man_in_the_Middle_of_the_Robot|Man in the Middle of the Robot: Action-in-Transit Attacks on Chunked Remote Vision-Language-Action Inference]] · [link](https://arxiv.org/abs/2612.17963) · 📅 Mon, 14 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Hạn chế Vật lý Trong Thao tác Robot Khi Xảy ra Tắc nghẽn Trống không]]
- [[Radar — Tối ưu hóa và Độ tin cậy cho Robot dựa trên Vision-Language-Action (VLA)]]