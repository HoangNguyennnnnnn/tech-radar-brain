---
type: note
source_count: 4
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
updated: '2026-10-14'
---

# Tối ưu hóa Mô hình AI, Quantization và Kernel GPU — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Tối ưu hóa Mô hình AI, Quantization và Kernel GPU]] · 4 nguồn · 🗓 2026-10-11

## Tổng hợp đầy đủ

Tập trung vào tối ưu hóa chi phí tính toán và tốc độ suy luận của LLM, **DeepSeek** ra mắt **DeepGEMM** (28), một thư viện kernel BLAS viết hoàn toàn bằng CUDA với khả năng biên dịch JIT runtime (DeepJIT). Thư viện này tối ưu hóa các thao tác tính toán cốt lõi cho kiến trúc MoE (Mega MoE), MQA scoring và hỗ trợ cả định dạng FP8/FP4 lẫn chip Huawei Ascend.

Ở mảng mô hình chuyên biệt, **Tencent** giới thiệu **Hy-MT2** (6), dòng mô hình dịch thuật nhanh hỗ trợ 33 ngôn ngữ với các kích thước 1.8B, 7B và 30B-A3B (MoE). Đáng chú ý, công nghệ định lượng AngelSlim 1.25-bit cho phép đưa mô hình 1.8B xuống dung lượng chỉ 440 MB, chạy mượt mà trên thiết bị di động nhưng vẫn vượt qua các API thương mại của Microsoft hay Doubao. Bên cạnh tối ưu mô hình, việc tối ưu dữ liệu truyền vào LLM cũng đạt tiến triển với **[[Radar — Công cụ hỗ trợ AI Coding & Agent Skills|Headroom]]** (5) và **[[Radar — Tối ưu hóa hiệu năng và Bộ nhớ cho AI Coding Agent|XERJ]]** (19), giúp giảm lượng token tiêu thụ mà không làm suy giảm chất lượng câu trả lời của AI.

---

## Nguồn (4)
- [[2026-10-11_radar_headroomlabs-aiheadroom|headroomlabs-ai/headroom]] · [link](https://github.com/headroomlabs-ai/headroom)
- [[2026-10-11_radar_Tencent-HunyuanHy-MT2|Tencent-Hunyuan/Hy-MT2]] · [link](https://github.com/Tencent-Hunyuan/Hy-MT2)
- [[2026-10-09_radar_xerj-orgxerj|xerj-org/xerj]] · [link](https://github.com/xerj-org/xerj)
- [[2026-10-08_radar_deepseek-aiDeepGEMM|deepseek-ai/DeepGEMM]] · [link](https://github.com/deepseek-ai/DeepGEMM)

## Liên quan
- [[Radar — Phát triển & Tối ưu hóa mô hình AI]]