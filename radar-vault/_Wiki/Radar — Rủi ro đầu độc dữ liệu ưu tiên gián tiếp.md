---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-summary
aliases:
- Preference Poisoning
- Behavioral Tournament
- RLHF
- NLHF
- Borda Count
- AI Safety
updated: '2026-12-27'
status: draft
source_count: 1
---

# Rủi ro đầu độc dữ liệu ưu tiên gián tiếp

> ⚠️ Vấn đề · 1 nguồn · 🗓 🆕 Mới 2026-12-15

## Vấn đề

- Kẻ tấn công có thể dễ dàng làm suy yếu tính năng từ chối trả lời nguy hại (refusal) của LLM mà không cần chèn các cặp so sánh độc hại trực tiếp (vốn dễ bị phát hiện và lọc bỏ). · 🗓 2026-12-15
- Mô hình thưởng (Reward Model) trong RLHF hoạt động giống như cơ chế bầu cử Borda count: việc thêm các so sánh với các lựa chọn không liên quan (irrelevant alternatives) có thể làm đảo ngược thứ tự ưu tiên giữa 2 hành vi. · 🗓 2026-12-15
- Tỷ lệ đầu độc chỉ 5% trên tập dữ liệu HH-RLHF (không hề chứa cặp so sánh giữa câu trả lời nguy hiểm và lời từ chối) đã khiến mô hình Qwen3-1.7B gia tăng đột biến tỷ lệ trả lời các yêu cầu độc hại. · 🗓 2026-12-15
- ĐIỂM CHính: · 🗓 2026-12-15
- Coi dữ liệu ưu tiên như một giải đấu hành vi (behavioral tournament) nơi các hành vi cạnh tranh với nhau qua các câu lệnh. · 🗓 2026-12-15
- Phương pháp Nash Learning (NLHF) duy trì được sự an toàn tốt hơn RLHF truyền thống do chọn hành vi chiến thắng ở mọi so sánh trực tiếp (giữ nguyên ưu tiên ở 8/9 thử nghiệm). · 🗓 2026-12-15
- Mô hình thưởng RLHF bị đảo ngược thứ tự ưu tiên trực tiếp ở toàn bộ 9/9 kịch bản thử nghiệm khi bị chèn dữ liệu nhiễu. · 🗓 2026-12-15
- Cảnh báo lỗ hổng bảo mật nghiêm trọng trong quy trình thu thập dữ liệu từ cộng đồng (crowdsourced preference data). · 🗓 2026-12-15

_(chưa tổng hợp — xem nguồn bên dưới)_

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Rủi ro đầu độc dữ liệu ưu tiên gián tiếp (chi tiết)|Rủi ro đầu độc dữ liệu ưu tiên gián tiếp — chi tiết]]

## Nguồn (1)
- [[2026-12-15_radar_Poisoning_Preference_Learning_|Poisoning Preference Learning through Indirect Behavioral Comparisons]] · [link](https://arxiv.org/abs/2612.17720) · 📅 Mon, 14 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Tấn công thao túng lựa chọn công cụ của AI Agent thông qua mô tả]]