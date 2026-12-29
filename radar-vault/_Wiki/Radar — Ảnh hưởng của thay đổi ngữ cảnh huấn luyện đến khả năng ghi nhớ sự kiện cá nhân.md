---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- Training Context Change
- Person-Specific Recall
- Fact Memory
- Model Probing
updated: '2026-12-29'
status: draft
source_count: 1
---

# Ảnh hưởng của thay đổi ngữ cảnh huấn luyện đến khả năng ghi nhớ sự kiện cá nhân

> 🔬 Nghiên cứu · 1 nguồn · 🗓 🆕 Mới 2026-12-29

## Điểm chính

- Đánh giá khả năng LLM ghi nhớ chính xác thực thể/sự kiện thuộc về cá nhân nào khi độ dài ngữ cảnh huấn luyện thay đổi.
- Thử nghiệm trên các mô hình 12M, 353M và 1B tham số với các độ dài chuỗi ngữ cảnh 64 và 256 token.
- Ngữ cảnh dài hơn giúp giảm tổn thất (loss) khi đoán câu trả lời đúng từ 1,8 đến 1,9 bit, nhưng phần lớn ưu thế này cũng áp dụng cho câu trả lời của... người khác.
- Việc duy trì lịch sử cùng tài liệu nguyên vẹn mang lại lợi thế ghi nhớ rõ rệt hơn so với việc chèn thêm đoạn văn bản nhiễu.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Ảnh hưởng của thay đổi ngữ cảnh huấn luyện đến khả năng ghi nhớ sự kiện cá nhân (chi tiết)|Ảnh hưởng của thay đổi ngữ cảnh huấn luyện đến khả năng ghi nhớ sự kiện cá nhân — chi tiết]]

## Nguồn (1)
- [[2026-12-15_radar_Answer_likelihood_and_person-s|Answer likelihood and person-specific recall after a training context change]] · [link](https://arxiv.org/abs/2612.17816) · 📅 Mon, 14 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Hạn chế của mô hình Reranker trong giải quyết xung đột bộ nhớ hội thoại]]
- [[Radar — Khả năng nhận biết và điều kiện hóa vector can thiệp (Injected Concepts)]]
- [[Radar — Bộ nhớ dài hạn và quản lý ngữ cảnh cho agent LLM]]