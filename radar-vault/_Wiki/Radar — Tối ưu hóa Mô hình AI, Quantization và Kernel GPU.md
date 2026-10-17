---
type: note
aliases:
- DeepGEMM
- Hy-MT2
- CUDA
- Quantization
- Token Reduction
- Tencent
source_count: 4
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
updated: '2026-10-17'
---

# Tối ưu hóa Mô hình AI, Quantization và Kernel GPU

> 🔬 Nghiên cứu · 4 nguồn · 🗓 🆕 Mới 2026-10-11

## Điểm chính

- DeepSeek phát hành DeepGEMM, thư viện kernel GPU hiệu năng cao hỗ trợ các định dạng tính toán FP8, FP4 và kiến trúc MoE.
- Tencent công bố dòng mô hình [[Radar — Mô hình AI & Ứng dụng Chuyên biệt|dịch thuật đa ngôn ngữ]] [[Radar — Tối ưu hóa và Mô hình AI chuyên biệt|Hy-MT2]] với khả năng định lượng cực hạn AngelSlim 1.25-bit.
- Các kỹ thuật tối ưu hoá bối cảnh (Headroom, [[Radar — Tối ưu hóa hiệu năng và Bộ nhớ cho AI Coding Agent|XERJ]]) giúp giảm tải chi phí API thông qua nén dữ liệu và indexing thông minh.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Tối ưu hóa Mô hình AI, Quantization và Kernel GPU (chi tiết)|Tối ưu hóa Mô hình AI, Quantization và Kernel GPU — chi tiết]]

## Nguồn (4)
- [[2026-10-11_radar_headroomlabs-aiheadroom|headroomlabs-ai/headroom]] · [link](https://github.com/headroomlabs-ai/headroom)
- [[2026-10-11_radar_Tencent-HunyuanHy-MT2|Tencent-Hunyuan/Hy-MT2]] · [link](https://github.com/Tencent-Hunyuan/Hy-MT2)
- [[2026-10-09_radar_xerj-orgxerj|xerj-org/xerj]] · [link](https://github.com/xerj-org/xerj)
- [[2026-10-08_radar_deepseek-aiDeepGEMM|deepseek-ai/DeepGEMM]] · [link](https://github.com/deepseek-ai/DeepGEMM)

## Liên quan
- [[Radar — Kiến trúc Mô hình AI, Acceleration Kernels & Nén Lượng tử hóa]]
- [[Radar — Mô hình AI & Ứng dụng Chuyên biệt]]
- [[Radar — Công cụ Lập trình, Trình biên dịch và Thư viện Hiệu năng cao (chi tiết)]]
- [[Radar — Tối ưu hóa Phần cứng, Suy luận và Xử lý Tài liệu AI (chi tiết)]]
- [[Radar — Tối ưu hóa Phần cứng, Suy luận và Xử lý Tài liệu AI]]