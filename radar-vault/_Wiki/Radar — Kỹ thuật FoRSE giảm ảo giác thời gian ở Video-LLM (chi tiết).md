---
type: note
tags: [type/radar, domain/tech, radar-kind/thông-tin, radar-detail]
updated: 2026-12-27
status: draft
source_count: 1
---

# Kỹ thuật FoRSE giảm ảo giác thời gian ở Video-LLM — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Kỹ thuật FoRSE giảm ảo giác thời gian ở Video-LLM]] · 1 nguồn · 🗓 2026-12-27

## Tổng hợp đầy đủ

Video-LLM thường xuyên nhận diện đúng vật thể nhưng lại đoán sai thứ tự trước sau hoặc hướng diễn biến của sự kiện (ảo giác thời gian). FoRSE can thiệp trực tiếp vào biểu diễn thị giác bằng cách giữ lại thông tin đối tượng tiền cảnh biến đổi qua các khung hình và truyền các tín hiệu chênh lệch này trực tiếp vào mô hình ngôn ngữ. Phương pháp này không làm thay đổi trọng số mô hình gốc nhưng giúp LLM truy xuất chính xác bằng chứng thời gian khi tạo câu trả lời.

---

## Nguồn (1)
- [[2026-12-23_radar_FoRSE_Foreground-Guided_Residu|FoRSE: Foreground-Guided Residual Spatiotemporal Enhancement for Mitigating Temporal Hallucinations in Video-LLMs]] · [link](https://arxiv.org/abs/2612.32055) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
