---
type: note
tags: [type/radar, domain/tech, radar-kind/thông-tin, radar-summary]
aliases: ["TraceConf", "Multimodal LLM", "Confidence Calibration", "Visual Evidence", "Counterfactual Assessment", "GRPO"]
updated: 2026-12-22
status: draft
source_count: 1
---

# Khung TraceConf định lượng độ tin cậy kết hợp bằng chứng thị giác ở MLLM

> 📄 Thông tin · 1 nguồn · 🗓 🆕 Mới 2026-12-22

## Điểm chính

- TraceConf là phương pháp sau huấn luyện (post-training) giúp MLLM tự sinh ra bằng chứng thị giác, câu trả lời và báo cáo độ tin cậy có thể truy vết được.
- Sử dụng phương pháp đánh giá phản thực tế (counterfactual assessment) để đo lường tính cần thiết và đủ của vùng ảnh được khoanh vùng bằng cách cô lập hoặc xóa chúng.
- Cổng bằng chứng (evidence gate) thưởng cho các câu trả lời có căn cứ thị giác và điều chỉnh hàm mất mát độ tin cậy cục bộ.
- Token báo độ tin cậy được tách khỏi phần thưởng GRPO cấp chuỗi để tránh việc gán nhầm điểm thưởng câu trả lời cho báo cáo tin cậy.
- Cải thiện độ hiệu chuẩn tin cậy và khả năng phân biệt lỗi sai trên 6 bộ tiêu chuẩn đa phương thức mà vẫn giữ nguyên độ chính xác.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Khung TraceConf định lượng độ tin cậy kết hợp bằng chứng thị giác ở MLLM (chi tiết)|Khung TraceConf định lượng độ tin cậy kết hợp bằng chứng thị giác ở MLLM — chi tiết]]

## Nguồn (1)
- [[2026-12-22_radar_TraceConf_Visually_Traceable_a|TraceConf: Visually Traceable and Calibrated Confidence in Multimodal Large Language Models]] · [link](https://arxiv.org/abs/2612.30194) · 📅 Mon, 21 Dec 2026 00:00:00 -0500
