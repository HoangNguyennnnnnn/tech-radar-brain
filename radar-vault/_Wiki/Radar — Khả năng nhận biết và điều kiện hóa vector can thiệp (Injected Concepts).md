---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- Injected Concepts
- Steering Vectors
- Activation Interventions
- In-Context Learning
- Model Biases
updated: '2026-12-29'
status: draft
source_count: 1
---

# Khả năng nhận biết và điều kiện hóa vector can thiệp (Injected Concepts)

> 🔬 Nghiên cứu · 1 nguồn · 🗓 🆕 Mới 2026-12-15

## Điểm chính

- Khảo sát khả năng của LLM trong việc nhận biết và báo cáo các "vector can thiệp" (steering vectors) được chèn trực tiếp vào trạng thái kích hoạt (activations) nội bộ.
- Thử nghiệm trên 5 mô hình nguồn mở về khả năng: (1) báo cáo độ lớn của vector can thiệp, (2) phân loại lớp bị can thiệp (sớm, giữa, muộn), và (3) điều kiện hóa đầu ra dựa trên can thiệp.
- Một số mô hình đạt độ chính xác gần như tuyệt đối trong việc phát hiện độ lớn/lớp can thiệp và tổng quát hóa tốt sang các tham số chưa từng thấy.
- Mô hình có thể học quy tắc: "chỉ nhân đôi kết quả tính toán nếu phát hiện thấy véc-tơ cảm xúc 'tức giận' bị chèn vào".

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Khả năng nhận biết và điều kiện hóa vector can thiệp (Injected Concepts) (chi tiết)|Khả năng nhận biết và điều kiện hóa vector can thiệp (Injected Concepts) — chi tiết]]

## Nguồn (1)
- [[2026-12-15_radar_Reasoning_and_learning_about_i|Reasoning and learning about injected concepts in language models]] · [link](https://arxiv.org/abs/2612.17471) · 📅 Mon, 14 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Ảnh hưởng của thay đổi ngữ cảnh huấn luyện đến khả năng ghi nhớ sự kiện cá nhân]]
- [[Radar — Điều hướng khái niệm qua trạng thái lặp Hybrid Steering trong LLM]]
- [[Radar — Tiêu chuẩn hóa đánh giá và cải tiến quy trình tinh chỉnh học tăng cường cho LLM]]
- [[Radar — Định tuyến LLM bằng kích hoạt chuyên gia nội bộ MoER]]
- [[Radar — Kỹ thuật Residual Thinking Injection tăng cường suy luận LLM]]
- [[Radar — Cơ chế bên trong LLM — ảo giác, sự thật, in-context learning, attention sink]]
- [[Radar — Động lực hình học hai giai đoạn giải thích hiện tượng bộc phát ở LLM]]