---
type: note
source_count: 3
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
updated: '2026-10-20'
---

# Kiến trúc Mô hình AI, Acceleration Kernels & Nén Lượng tử hóa — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Kiến trúc Mô hình AI, Acceleration Kernels & Nén Lượng tử hóa]] · 3 nguồn · 🗓 2026-10-17

## Tổng hợp đầy đủ

- **Microsoft BitNet (Bài 19):** Framework suy luận chính thức cho LLM 1-bit. Phát hành VibeASR.cpp đạt RTF < 1 trên CPU x86/ARM; ra mắt các mô hình nhúng BitNet-embedding-0.6B và 270M (2-bit mỗi weight), tăng tốc từ 1.32x đến 2.28x so với FP16.
- **Tencent Hy-MT2 (Bài 33):** Dòng mô hình dịch thuật tư duy nhanh hỗ trợ 33 ngôn ngữ với các kích thước 1.8B, 7B và 30B-A3B (MoE). Bản 1.8B qua lượng tử hóa AngelSlim 1.25-bit thu gọn còn 440 MB, chạy mượt trên thiết bị di động. Đi kèm bộ benchmark IFMTBench đánh giá khả năng tuân thủ lệnh dịch.
- **DeepSeek DeepGEMM (Bài 57):** Thư viện [[Radar — Tối ưu hóa Mô hình AI, Quantization và Kernel GPU|CUDA]] BLAS kernel hiệu năng cao hội tụ các phép tính nguyên thủy của LLM hiện đại: GEMM (FP8, FP4, BF16), fused MoE với cờ truyền thông đè phủ (Mega MoE), MQA scoring. Biên dịch tại thời điểm chạy (runtime) thông qua DeepJIT, không cần biên dịch [[Radar — Tối ưu hóa Mô hình AI, Quantization và Kernel GPU|CUDA]] khi cài đặt.

---

## Nguồn (3)
- [[2026-10-14_radar_microsoftBitNet|microsoft/BitNet]] · [link](https://github.com/microsoft/BitNet)
- [[2026-10-11_radar_Tencent-HunyuanHy-MT2|Tencent-Hunyuan/Hy-MT2]] · [link](https://github.com/Tencent-Hunyuan/Hy-MT2)
- [[2026-10-08_radar_deepseek-aiDeepGEMM|deepseek-ai/DeepGEMM]] · [link](https://github.com/deepseek-ai/DeepGEMM)

## Liên quan
- [[Radar — Mô hình AI Nhẹ, Lượng hóa 1-bit & Dịch thuật Đa ngôn ngữ]]