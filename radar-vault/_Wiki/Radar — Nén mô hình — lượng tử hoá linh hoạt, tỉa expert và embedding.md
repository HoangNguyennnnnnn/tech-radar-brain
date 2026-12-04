---
aliases:
- lượng tử hoá
- tỉa MoE
- linear attention
- mô hình gợi ý
- mixed precision
source_count: 5
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
type: note
updated: 2026-12-03
---

# Nén mô hình — lượng tử hoá linh hoạt, tỉa expert và embedding

> 🔬 Nghiên cứu · 5 nguồn · 🗓 🆕 Mới 2026-12-03

## Điểm chính

- Lượng tử hoá: một checkpoint cho nhiều mức bit theo bước nửa bit (Any-Rate) [[2026-11-28_radar_Any-Rate_Half-Bit_Multi-Precis|nguồn]]; CNN thị giác dưới 4-bit sụp độ chính xác và mixed precision chỉ cứu được tới một mức [[2026-11-21_radar_Why_Sub-4-Bit_Vision_CNNs_Coll|nguồn]]; trạng thái hồi quy của [[Radar — Kiến trúc mô hình ngôn ngữ — linear attention, bảng n-gram, RoPE, residual|linear attention]] cần lượng tử hoá cẩn thận theo thời điểm, vị trí (STEPQuant) [[2026-11-21_radar_STEPQuant_When_and_Where_Error|nguồn]].
- Tỉa: expert MoE không cần huấn luyện dựa trên nhiễu RMSNorm (FN-Prune) [[2026-11-27_radar_FN-Prune_Training-Free_Expert_|nguồn]]; [[Radar — Nghiên cứu RAG và truy xuất — mâu thuẫn tri thức, embedding, reranker|embedding]] của mô hình gợi ý quy mô lớn ngay trong lúc huấn luyện [[2026-11-21_radar_Intelligent_Embedding_Pruning_|nguồn]].

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Nén mô hình — lượng tử hoá linh hoạt, tỉa expert và embedding (chi tiết)|Nén mô hình — lượng tử hoá linh hoạt, tỉa expert và embedding — chi tiết]]

## Nguồn (5)
- [[2026-11-28_radar_Any-Rate_Half-Bit_Multi-Precis|Any-Rate: Half-Bit Multi-Precision LLM Quantization with Coded Bit-Planes]] · [link](https://arxiv.org/abs/2611.34402) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_FN-Prune_Training-Free_Expert_|FN-Prune: Training-Free Expert Pruning with Finite RMSNorm Perturbations]] · [link](https://arxiv.org/abs/2611.31747) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Why_Sub-4-Bit_Vision_CNNs_Coll|Why Sub-4-Bit Vision CNNs Collapse and Where Mixed-Precision Recovery Stops]] · [link](https://arxiv.org/abs/2611.23445) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_STEPQuant_When_and_Where_Error|STEPQuant: When and Where Errors Matter in Delta-Rule Recurrent State Quantization]] · [link](https://arxiv.org/abs/2609.38169) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Intelligent_Embedding_Pruning_|Intelligent Embedding Pruning for Large-Scale Recommendation Models]] · [link](https://arxiv.org/abs/2611.25288) · 📅 Fri, 20 Nov 2026 00:00:00 -0500