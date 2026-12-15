---
type: note
tags: [type/radar, domain/tech, radar-kind/vấn-đề, radar-detail]
updated: 2026-12-15
status: draft
source_count: 1
---

# Bẫy hoàn thành sớm ở các mô hình ngôn ngữ gọi công cụ — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Bẫy hoàn thành sớm ở các mô hình ngôn ngữ gọi công cụ]] · 1 nguồn · 🗓 2026-12-15

## Tổng hợp đầy đủ

Nghiên cứu xây dựng một khung đánh giá kiểm soát để thử nghiệm khả năng phán đoán độc lập của LLM khi gặp nhiệm vụ bất khả thi (do thiếu công cụ hoặc công cụ không đáp ứng được mục đích). Kết quả cho thấy khi chuỗi gọi công cụ kéo dài vài bước thành công nhỏ, LLM bị mất khả năng đánh giá tổng thể. Bằng cách định vị véc-tơ đại diện cho trạng thái "hoàn thành" trong residual stream, nhóm nghiên cứu đã can thiệp vào mô hình: làm mạnh véc-tơ này khiến mô hình dừng ngay lập tức dù công việc dang dở; ngược lại, dập tắt véc-tơ này giúp LLM kiên trì thực hiện đủ chuỗi thao tác chính xác.

---

## Nguồn (1)
- [[2026-12-15_radar_When_Local_Progress_Misleads_R|When Local Progress Misleads: Reachability Judgment and Premature Completion in Tool-Calling Language Models]] · [link](https://arxiv.org/abs/2612.17897) · 📅 Mon, 14 Dec 2026 00:00:00 -0500
