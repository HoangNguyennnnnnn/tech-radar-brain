---
type: note
tags: [type/radar, domain/tech, radar-kind/thông-tin, radar-summary]
aliases: ["Linear Token Unlearning", "LTU", "MLLM Unlearning", "Multimodal Privacy", "Token-Level Optimization"]
updated: 2026-12-22
status: draft
source_count: 1
---

# Khung xóa tri thức LTU cho mô hình ngôn ngữ đa phương thức (MLLM)

> 📄 Thông tin · 1 nguồn · 🗓 🆕 Mới 2026-12-22

## Điểm chính

- LTU (Linear Token Unlearning) là khung xóa tri thức (unlearning) cấp token, tốc độ cao, không phụ thuộc vào dữ liệu lưu giữ (retain sets), mô hình phụ trợ hay gán nhãn con người.
- Có khả năng xóa đồng thời cả tri thức đơn phương thức (uni-modal) và tri thức kết hợp đa phương thức (cross-modal).
- Sử dụng xấp xỉ tuyến tính bậc nhất (first-order linear approximation) để định vị chính xác các token chịu trách nhiệm ghi nhớ chuỗi thông tin trong một lượt lan truyền ngược duy nhất.
- Đạt tốc độ và chất lượng xóa tri thức (forget quality) cải thiện tới 7 lần so với các phương pháp MLLM unlearning hiện hành.
- Duy trì nguyên vẹn hiệu suất tổng thể của mô hình đối với các tri thức không thuộc phạm vi cần xóa.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Khung xóa tri thức LTU cho mô hình ngôn ngữ đa phương thức (MLLM) (chi tiết)|Khung xóa tri thức LTU cho mô hình ngôn ngữ đa phương thức (MLLM) — chi tiết]]

## Nguồn (1)
- [[2026-12-22_radar_Linear_Token_Unlearning_A_Zero|Linear Token Unlearning: A Zero-Dependency Framework for Multimodal LLM Unlearning]] · [link](https://arxiv.org/abs/2612.30720) · 📅 Mon, 21 Dec 2026 00:00:00 -0500
