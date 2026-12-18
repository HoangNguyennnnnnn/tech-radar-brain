---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- DeepGEMM
- Hy-MT2
- CUDA
- Quantization
- Token Reduction
- Tencent
- CUDA Tile
- CUDA 13.5
- SIMT
updated: '2026-12-18'
status: draft
source_count: 5
---

# Tối ưu hóa Mô hình AI, Quantization và Kernel GPU

> 🔬 Nghiên cứu · 5 nguồn · 🗓 🔄 Cập nhật 2026-12-04

## Điểm chính

- DeepSeek phát hành DeepGEMM, thư viện kernel GPU hiệu năng cao hỗ trợ các định dạng tính toán FP8, FP4 và kiến trúc MoE.
- Tencent công bố dòng mô hình [[Radar — Mô hình AI & Ứng dụng Chuyên biệt|dịch thuật đa ngôn ngữ]] [[Radar — Tối ưu hóa và Mô hình AI chuyên biệt|Hy-MT2]] với khả năng định lượng cực hạn AngelSlim 1.25-bit.
- Các kỹ thuật tối ưu hoá bối cảnh (Headroom, [[Radar — Tối ưu hóa hiệu năng và Bộ nhớ cho AI Coding Agent|XERJ]]) giúp giảm tải chi phí API thông qua nén dữ liệu và indexing thông minh.
- Từ CUDA 13.5, kernel CUDA Tile gọi được hàm thư viện SIMT ngay trong cùng kernel [[2026-12-03_radar_Combine_Tile_Code_and_SIMT_Lib|nguồn]].

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Tối ưu hóa Mô hình AI, Quantization và Kernel GPU (chi tiết)|Tối ưu hóa Mô hình AI, Quantization và Kernel GPU — chi tiết]]

## Nguồn (5)
- [[2026-12-03_radar_Combine_Tile_Code_and_SIMT_Lib|Combine Tile Code and SIMT Library Calls in One Kernel with NVIDIA CUDA Tile]] · [link](https://developer.nvidia.com/blog/combine-tile-code-and-simt-library-calls-in-one-kernel-with-nvidia-cuda-tile/) · 📅 2026-12-03T18:56:16Z
- [[2026-10-11_radar_headroomlabs-aiheadroom|headroomlabs-ai/headroom]] · [link](https://github.com/headroomlabs-ai/headroom)
- [[2026-10-11_radar_Tencent-HunyuanHy-MT2|Tencent-Hunyuan/Hy-MT2]] · [link](https://github.com/Tencent-Hunyuan/Hy-MT2)
- [[2026-10-09_radar_xerj-orgxerj|xerj-org/xerj]] · [link](https://github.com/xerj-org/xerj)
- [[2026-10-08_radar_deepseek-aiDeepGEMM|deepseek-ai/DeepGEMM]] · [link](https://github.com/deepseek-ai/DeepGEMM)

## Liên quan
- [[Radar — Phát triển & Tối ưu hóa mô hình AI]]