---
aliases:
- BitNet
- Hy-MT2
- DeepGEMM
- MoE
- 1-bit LLM
source_count: 3
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
type: note
updated: '2026-10-20'
---

# Kiến trúc Mô hình AI, Acceleration Kernels & Nén Lượng tử hóa

> 🔬 Nghiên cứu · 3 nguồn · 🗓 🆕 Mới 2026-10-17

## Điểm chính

- Các tối ưu hóa ở tầng toán tử (kernel) và kiến trúc mô hình giúp tăng tốc độ suy luận và giảm dung lượng phần cứng.
- Microsoft cập nhật framework [[Radar — Hạ tầng LLM, Gateway và Engine Suy luận (Inference)|bitnet.cpp]] với dòng model nhúng 1-bit và engine VibeASR trên CPU.
- [[Radar — Tối ưu hóa Mô hình AI, Quantization và Kernel GPU|Tencent]] ra mắt dòng mô hình dịch thuật Hy-MT2 (1.8B đến 30B MoE) và bộ tiêu chí IFMTBench.
- DeepSeek phát hành thư viện DeepGEMM tối ưu toán tử [[Radar — Tối ưu hóa Mô hình AI, Quantization và Kernel GPU|CUDA]] BLAS cho FP8, FP4, BF16 và MoE.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Kiến trúc Mô hình AI, Acceleration Kernels & Nén Lượng tử hóa (chi tiết)|Kiến trúc Mô hình AI, Acceleration Kernels & Nén Lượng tử hóa — chi tiết]]

## Nguồn (3)
- [[2026-10-14_radar_microsoftBitNet|microsoft/BitNet]] · [link](https://github.com/microsoft/BitNet)
- [[2026-10-11_radar_Tencent-HunyuanHy-MT2|Tencent-Hunyuan/Hy-MT2]] · [link](https://github.com/Tencent-Hunyuan/Hy-MT2)
- [[2026-10-08_radar_deepseek-aiDeepGEMM|deepseek-ai/DeepGEMM]] · [link](https://github.com/deepseek-ai/DeepGEMM)

## Liên quan
- [[Radar — Mô hình AI Nhẹ, Lượng hóa 1-bit & Dịch thuật Đa ngôn ngữ]]
- [[Radar — Mô hình AI Nhẹ, Lượng hóa 1-bit & Dịch thuật Đa ngôn ngữ]]
- [[Radar — Phát triển & Tối ưu hóa mô hình AI]]
- [[Radar — Tối ưu hóa Mô hình AI, Quantization và Kernel GPU]]
- [[Radar — Tối ưu hóa mô hình & Hiệu năng AI (chi tiết)]]
- [[Radar — Tối ưu hóa mô hình & Hiệu năng AI]]