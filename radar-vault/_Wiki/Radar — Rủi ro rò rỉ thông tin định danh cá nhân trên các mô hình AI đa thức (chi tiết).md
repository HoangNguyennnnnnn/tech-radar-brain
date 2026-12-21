---
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-detail
type: note
updated: '2026-12-15'
---

# Rủi ro rò rỉ thông tin định danh cá nhân trên các mô hình AI đa thức — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Rủi ro rò rỉ thông tin định danh cá nhân trên các mô hình AI đa thức]] · 1 nguồn · 🗓 2026-12-15

## Tổng hợp đầy đủ

Nghiên cứu từ Bài 57 đánh giá [[Radar — Quản trị và an toàn AI|rủi ro]] [[Radar — Rủi rủi vận hành, bảo mật dữ liệu và gánh nặng chi phí của các mô hình AI lớn|bảo mật dữ liệu]] [[Radar — Riêng tư trong AI — unlearning, rò rỉ của agent, suy luận trên dữ liệu mã hoá|riêng tư]] trong quy trình huấn luyện LMM:
- Thách thức: Khác với mô hình ngôn ngữ đơn thức (unimodal LLM), các mô hình đa thức LMM hiện đại trải qua nhiều giai đoạn huấn luyện kết hợp hình ảnh, âm thanh và văn bản. [[Radar — Quản trị và an toàn AI|Rủi ro]] bảo mật PII trên các đường ống phức tạp này trước đây chưa được nghiên cứu đầy đủ.
- Phương pháp kiểm thử [[Radar — Rủi ro rò rỉ thông tin định danh cá nhân trên các mô hình AI đa thức|P4Ms]]: Nhóm tác giả xây dựng [[Radar — Rủi ro rò rỉ thông tin định danh cá nhân trên các mô hình AI đa thức|P4Ms]] chứa thông tin PII tổng hợp và tiến hành kiểm tra bảo mật ([[Radar — Rủi ro rò rỉ thông tin định danh cá nhân trên các mô hình AI đa thức|privacy audit]]) trên 158 mô hình LMM. Kết quả xác nhận rằng giai đoạn multimodal adaptation cùng với hai phương thức đầu vào là hình ảnh và tiếng nói là nguyên nhân chính gây rò rỉ dữ liệu.
- Hiện tượng rò rỉ chéo và trích xuất: Nghiên cứu phát hiện hiện tượng bất đối xứng: khi dùng truy vấn bằng hình ảnh, kẻ tấn công có thể trích xuất các dữ liệu PII vốn được nạp vào mô hình dưới dạng âm thanh dễ dàng hơn chiều ngược lại. Khi áp dụng kỹ thuật trích xuất tham lam (greedy extraction), mô hình làm lộ tới 42.0% PII huấn luyện sau khi vượt qua ngưỡng số epoch nhất định.

---

## Nguồn (1)
- [[2026-12-15_radar_P4Ms_Privacy_Measurements_for_|P4Ms: Privacy Measurements for Multistage and Multimodal Models]] · [link](https://arxiv.org/abs/2612.17696) · 📅 Mon, 14 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Lỗ hổng an toàn và rủi ro hành vi trong LLM và AI Agent]]