---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
updated: '2026-12-27'
status: draft
source_count: 2
---

# Thao tác khéo léo bằng robot hai tay và bộ kiểm thử WEDex — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Thao tác khéo léo bằng robot hai tay và bộ kiểm thử WEDex]] · 2 nguồn · 🗓 2026-12-27

## Tổng hợp đầy đủ

Thao tác khéo léo bằng nhiều ngón tay và hai cánh tay (bimanual dexterous manipulation) là bước tiến mới từ các tay gắp song song đơn giản. Khung hoạt động ProDigi giúp robot Proception 1 tự chuẩn bị mã nguồn mô phỏng trước khi thực thi nhiệm vụ. Trên bộ kiểm thử RoboLab-Dex gồm 120 bài thử, ProDigi giải quyết thành công 110 nhiệm vụ (91.7%) và đạt tỷ lệ 12/15 thành công zero-shot trên robot thực tế.

Cùng chủ đề, benchmark thực tế WEDex thử nghiệm 7 mô hình ngôn ngữ lớn tiên tiến nhất ở chế độ suy luận cao trên 33 nhiệm vụ thao tác hai bàn tay khéo léo. GPT-6.3 Astra dẫn đầu với tỷ lệ thành công 45.2% số lượt chạy, trong khi mô hình yếu nhất chỉ đạt 4.8%. Kết quả WEDex cho thấy khả năng duy trì độ ổn định qua các lần lặp lại vẫn còn kém (chỉ 5 nhiệm vụ được giải hoàn hảo 10/10 lần), và hơn 40% số lần chạy không hoàn thành nổi bước đầu tiên trong tiêu chí chấm điểm.

---

## Nguồn (2)
- [[2026-12-26_radar_ProDigi_Towards_Generalized_De|ProDigi: Towards Generalized Dexterous Manipulation with Agentic Policies]] · [link](https://arxiv.org/abs/2612.41434) · 📅 Fri, 25 Dec 2026 00:00:00 -0500
- [[2026-12-26_radar_WEDex_Can_Frontier_Models_Cont|WEDex: Can Frontier Models Control Two Dexterous Hands in the Real World?]] · [link](https://arxiv.org/abs/2612.40532) · 📅 Fri, 25 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — EvoDex- Agent tự tiến hóa cho các thao tác tay robot khéo léo]]