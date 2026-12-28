---
type: note
source_count: 5
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
updated: '2026-12-28'
---

# Tối ưu hóa Mô hình AI, Quantization và Kernel GPU — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Tối ưu hóa Mô hình AI, Quantization và Kernel GPU]] · 5 nguồn · 🗓 2026-12-04

## Tổng hợp đầy đủ

Tập trung vào tối ưu hóa chi phí tính toán và tốc độ suy luận của LLM, **DeepSeek** ra mắt **DeepGEMM** (28), một thư viện kernel BLAS viết hoàn toàn bằng CUDA với khả năng biên dịch JIT runtime (DeepJIT). Thư viện này tối ưu hóa các thao tác tính toán cốt lõi cho kiến trúc MoE (Mega MoE), MQA scoring và hỗ trợ cả định dạng FP8/FP4 lẫn chip Huawei Ascend.

Ở mảng mô hình chuyên biệt, **Tencent** giới thiệu **Hy-MT2** (6), dòng mô hình dịch thuật nhanh hỗ trợ 33 ngôn ngữ với các kích thước 1.8B, 7B và 30B-A3B (MoE). Đáng chú ý, công nghệ định lượng AngelSlim 1.25-bit cho phép đưa mô hình 1.8B xuống dung lượng chỉ 440 MB, chạy mượt mà trên thiết bị di động nhưng vẫn vượt qua các API thương mại của Microsoft hay Doubao. Bên cạnh tối ưu mô hình, việc tối ưu dữ liệu truyền vào LLM cũng đạt tiến triển với **[[Radar — Công cụ hỗ trợ AI Coding & Agent Skills|Headroom]]** (5) và **[[Radar — Tối ưu hóa hiệu năng và Bộ nhớ cho AI Coding Agent|XERJ]]** (19), giúp giảm lượng token tiêu thụ mà không làm suy giảm chất lượng câu trả lời của AI.

---

**🔄 Bổ sung 2026-12-04:**
1 bài blog [[NVIDIA]] (3/12) về lập trình kernel GPU.

- [[Radar — Tối ưu hóa Mô hình AI, Quantization và Kernel GPU|CUDA 13.5]]: kernel [[Radar — Tối ưu hóa Mô hình AI, Quantization và Kernel GPU|CUDA Tile]] (viết theo khối dữ liệu thay vì theo luồng) giờ gọi được hàm thư viện [[Radar — Tối ưu hóa Mô hình AI, Quantization và Kernel GPU|SIMT]] ngay trong cùng kernel [[2026-12-03_radar_Combine_Tile_Code_and_SIMT_Lib|nguồn]]

## Nguồn (5)
- [[2026-12-03_radar_Combine_Tile_Code_and_SIMT_Lib|Combine Tile Code and SIMT Library Calls in One Kernel with NVIDIA CUDA Tile]] · [link](https://developer.nvidia.com/blog/combine-tile-code-and-simt-library-calls-in-one-kernel-with-nvidia-cuda-tile/) · 📅 2026-12-03T18:56:16Z
- [[2026-10-11_radar_headroomlabs-aiheadroom|headroomlabs-ai/headroom]] · [link](https://github.com/headroomlabs-ai/headroom)
- [[2026-10-11_radar_Tencent-HunyuanHy-MT2|Tencent-Hunyuan/Hy-MT2]] · [link](https://github.com/Tencent-Hunyuan/Hy-MT2)
- [[2026-10-09_radar_xerj-orgxerj|xerj-org/xerj]] · [link](https://github.com/xerj-org/xerj)
- [[2026-10-08_radar_deepseek-aiDeepGEMM|deepseek-ai/DeepGEMM]] · [link](https://github.com/deepseek-ai/DeepGEMM)

## Liên quan
- [[Radar — Tối ưu hóa và Kiến trúc mô hình AI]]
- [[Radar — Mô hình máy tính và năng lực tự chủ chip của DeepSeek]]
- [[Radar — 2. Tối ưu hóa & Hiệu suất mô hình AI]]