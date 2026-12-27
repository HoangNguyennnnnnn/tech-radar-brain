---
type: note
aliases:
- Safety Fragility
- Attention Bottleneck
- Harm Detection
- Refusal Mechanism
- Gate Heads
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-summary
updated: '2026-12-27'
---

# Lỗ hổng an toàn mô hình do nghẽn định tuyến trong các đầu chú ý (Attention

> ⚠️ Vấn đề · 1 nguồn · 🗓 🆕 Mới 2026-12-22

## Vấn đề

- Cơ chế từ chối yêu cầu độc hại của LLM rất dễ bị phá vỡ (safety fragility) chỉ bằng những biến đổi nhỏ ở trọng số hoặc tinh chỉnh nhẹ. · 🗓 2026-12-22
- Tính an toàn của toàn bộ mô hình phụ thuộc thắt nút vào một nhóm rất nhỏ các đầu chú ý không dư thừa (gọi là "đầu cổng" - gate heads). · 🗓 2026-12-22
- Khi các tác động bên ngoài làm đứt gãy đường liên kết định tuyến giữa đầu cổng và các lớp phát ra câu từ chối, mô hình sẽ hoàn toàn mất khả năng tự vệ dù vẫn phát hiện được tác hại. · 🗓 2026-12-22

## Điểm chính

- Phân rã cơ chế [[An toàn AI]] thành 3 phần độc lập: Phát hiện độc hại (Detection), Định tuyến tín hiệu (Routing) và Phát ra lời từ chối (Refusal).
- Thử nghiệm nhân quả chứng minh tính năng phát hiện và phát ra từ chối rất bền vững với nhiễu; điểm yếu duy nhất nằm ở bước định tuyến qua các gate heads.
- Các gate heads đọc tín hiệu độc hại tại các token mẫu hội thoại (chat-template) ngay sau tin nhắn người dùng và chuyển tiếp đến các lớp quyết định từ chối.
- Các phương pháp gán thuộc tính tính năng trực tiếp (feature attribution) thông thường bị xếp nhầm thứ tự ưu tiên của các gate heads này.
- Giải thích được cấu trúc địa hình lòng chảo (basin geometry) của không gian an toàn mô hình trong các nghiên cứu trước đây.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Lỗ hổng an toàn mô hình do nghẽn định tuyến trong các đầu chú ý (Attention (chi tiết)|Lỗ hổng an toàn mô hình do nghẽn định tuyến trong các đầu chú ý (Attention — chi tiết]]

## Nguồn (1)
- [[2026-12-22_radar_Safety_Fragility_Is_a_Routing_|Safety Fragility Is a Routing Problem: The Attention Bottleneck Between Harm Detection and Refusal]] · [link](https://arxiv.org/abs/2612.29802) · 📅 Mon, 21 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Thiên vị và rủi ro bỏ qua ràng buộc của LLM trong tuyển dụng và bảo mật]]
- [[Radar — Rủi ro mất an toàn và tính hợp lệ khi can thiệp LLM đa ngôn ngữ]]
- [[Radar — Lỗ hổng an toàn và rủi ro hành vi trong LLM và AI Agent]]
- [[Radar — Nhược điểm và hạn chế trong hành vi, lập luận của mô hình ngôn ngữ lớn]]
- [[Radar — Sự Bất ổn Phân loại Theo Dạng Diễn đạt Trong Phân luồng Y tế Bằng LLM]]
- [[Radar — Rủi ro An toàn, Học Ngầm và Lỗi Tối ưu hóa Căn chỉnh trong Mô hình Ngôn ngữ Lớn]]