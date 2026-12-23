---
type: note
source_count: 5
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
updated: '2026-12-23'
---

# Nén mô hình — lượng tử hoá linh hoạt, tỉa expert và embedding — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Nén mô hình — lượng tử hoá linh hoạt, tỉa expert và embedding]] · 5 nguồn · 🗓 2026-12-03

## Tổng hợp đầy đủ

5 bài arXiv về giảm bộ nhớ và tính toán cho mô hình.

- Any-Rate: lượng tử hoá đa độ chính xác theo bước nửa bit bằng mặt phẳng bit mã hoá — một checkpoint dùng cho nhiều mức bộ nhớ trên thiết bị. [[2026-11-28_radar_Any-Rate_Half-Bit_Multi-Precis|nguồn]]
- FN-Prune: tỉa expert của mô hình MoE không cần huấn luyện, dựa trên nhiễu RMSNorm hữu hạn thay vì tần suất hay độ lớn. [[2026-11-27_radar_FN-Prune_Training-Free_Expert_|nguồn]]
- Vì sao CNN thị giác lượng tử dưới 4-bit sụp độ chính xác, và phục hồi bằng độ chính xác hỗn hợp dừng ở đâu. [[2026-11-21_radar_Why_Sub-4-Bit_Vision_CNNs_Coll|nguồn]]
- STEPQuant: khi nào và ở đâu lỗi quan trọng khi lượng tử hoá trạng thái hồi quy delta-rule của linear attention — trạng thái bền thành nút cổ chai bộ nhớ khi phục vụ đồng thời. [[2026-11-21_radar_STEPQuant_When_and_Where_Error|nguồn]]
- Tỉa [[Radar — Nghiên cứu RAG và truy xuất — mâu thuẫn tri thức, embedding, reranker|embedding]] thông minh trong khi huấn luyện cho [[Radar — Nén mô hình — lượng tử hoá linh hoạt, tỉa expert và embedding|mô hình gợi ý]] quy mô lớn — lớp [[Radar — Nghiên cứu RAG và truy xuất — mâu thuẫn tri thức, embedding, reranker|embedding]] thưa là nguồn áp lực bộ nhớ chính. [[2026-11-21_radar_Intelligent_Embedding_Pruning_|nguồn]]

## Nguồn (5)
- [[2026-11-28_radar_Any-Rate_Half-Bit_Multi-Precis|Any-Rate: Half-Bit Multi-Precision LLM Quantization with Coded Bit-Planes]] · [link](https://arxiv.org/abs/2611.34402) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_FN-Prune_Training-Free_Expert_|FN-Prune: Training-Free Expert Pruning with Finite RMSNorm Perturbations]] · [link](https://arxiv.org/abs/2611.31747) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Why_Sub-4-Bit_Vision_CNNs_Coll|Why Sub-4-Bit Vision CNNs Collapse and Where Mixed-Precision Recovery Stops]] · [link](https://arxiv.org/abs/2611.23445) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_STEPQuant_When_and_Where_Error|STEPQuant: When and Where Errors Matter in Delta-Rule Recurrent State Quantization]] · [link](https://arxiv.org/abs/2609.38169) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Intelligent_Embedding_Pruning_|Intelligent Embedding Pruning for Large-Scale Recommendation Models]] · [link](https://arxiv.org/abs/2611.25288) · 📅 Fri, 20 Nov 2026 00:00:00 -0500

## Liên quan
- [[Radar — Tối ưu hóa hiệu năng và Nén mô hình]]