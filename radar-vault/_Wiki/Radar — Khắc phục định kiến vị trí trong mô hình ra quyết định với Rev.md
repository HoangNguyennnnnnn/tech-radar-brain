---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-summary
aliases:
- Position Bias
- Decision Models
- Rev
- Qwen3.5
- Gated DeltaNet
- Prefix Trie
updated: '2026-12-15'
status: draft
source_count: 1
---

# Khắc phục định kiến vị trí trong mô hình ra quyết định với Rev

> ⚠️ Vấn đề · 1 nguồn · 🗓 🆕 Mới 2026-12-15

## Vấn đề

- Các mô hình ra quyết định (decision models) bị ảnh hưởng nặng nề bởi định kiến vị trí (position bias): đảo vị trí các lựa chọn trắc nghiệm làm thay đổi từ 10% đến 41% kết quả câu trả lời của 4/5 mô hình đang triển khai. · 🗓 2026-12-15
- Việc tính trung bình kết quả qua các thứ tự tốn tốn hàng chục lượt suy luận (passes) cho mỗi câu hỏi. · 🗓 2026-12-15
- Kiến trúc lai như Qwen3.5 sử dụng các lớp Gated DeltaNet (GDN) có trạng thái lặp mà mặt nạ chú ý (attention mask) không can thiệp tới được, khiến việc cô lập vị trí đáp án thất bại. · 🗓 2026-12-15

## Điểm chính

- Giới thiệu Rev, mô hình được tinh chỉnh từ Qwen3.5 giải quyết triệt để định kiến vị trí trong 1 lượt suy luận duy nhất.
- Đặt các câu hỏi và lựa chọn vào một cây tiền tố (prefix trie) và chạy các lớp GDN dọc theo đường đi của từng lựa chọn từ một trạng thái mới (fresh state).
- Đảm bảo về mặt toán học rằng điểm số của một lựa chọn hoàn toàn không phụ thuộc vào thứ tự xuất hiện của các lựa chọn khác.
- Loại bỏ hoàn toàn sự thay đổi đáp án khi thay đổi thứ tự lựa chọn mà vẫn giữ nguyên chi phí tính toán.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Khắc phục định kiến vị trí trong mô hình ra quyết định với Rev (chi tiết)|Khắc phục định kiến vị trí trong mô hình ra quyết định với Rev — chi tiết]]

## Nguồn (1)
- [[2026-12-15_radar_Removing_Position_Bias_in_Deci|Removing Position Bias in Decision Models]] · [link](https://arxiv.org/abs/2612.17970) · 📅 Mon, 14 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Mở rộng Hệ sinh thái Mô hình Nguồn mở Qwen4]]
- [[Radar — Mở rộng Hệ sinh thái Mô hình Nguồn mở Qwen4 (chi tiết)]]
- [[Radar — Mô hình quyết định phân biệt và tối ưu chi phí token cho AI Agent]]