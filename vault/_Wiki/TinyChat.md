---
type: concept
tags:
- type/concept
sources:
- 2026-09-20_arxiv_230600978_AWQ_Activation-aware_Weight_Qu
updated: '2026-12-06'
status: draft
source_count: 1
aliases:
- TinyChat Engine
- Khung thực thi TinyChat
- TinyChat Inference Framework
- TinyChat System
summary: "TinyChat là khung thực thi suy luận hiệu quả cho LLM nén bằng AWQ với cơ chế giải lượng tử hóa on-the-fly trên nhiều phần cứng."
---

# TinyChat

TinyChat là khung thực thi suy luận hiệu quả dành cho các [[Large Language Model|mô hình ngôn ngữ lớn]] (LLM) nén bằng [[AWQ (Activation-aware Weight Quantization)]], thực hiện giải lượng tử hóa ngay khi chạy (on-the-fly dequantization) để tối ưu hóa tốc độ trên nhiều nền tảng phần cứng từ desktop, laptop đến các thiết bị di động và di động nhúng.

## Kiến trúc Hệ thống và Cơ chế Tối ưu hóa Kernel

TinyChat là một hệ thống suy luận phục vụ cho các mô hình [[AWQ (Activation-aware Weight Quantization)]], chuyển hóa mức tiết kiệm bộ nhớ lý thuyết của AWQ thành mức tăng tốc đo được thực tế từ $3.2\text{-}3.3\times$ so với triển khai FP16 của [[Hugging Face]] trên các GPU máy tính bàn và di động.

Khung thực thi này được thiết kế theo cấu trúc hai tầng chuyên biệt:
- **Frontend PyTorch**: Cài đặt forward pass cho tất cả các mô hình AWQ bằng việc tận dụng các native PyTorch APIs, cho phép khả năng tái sử dụng mã nguồn trên nhiều kiến trúc GPU khác nhau.
- **Backend C++ & Hardware-specific**: Hạ toàn bộ đồ thị tính toán xuống C++ trên CPU, đồng thời khai thác trực tiếp các tập lệnh đặc thù của phần cứng bao gồm CUDA/PTX (cho GPU [[NVIDIA]]), Neon (cho các vi xử lý ARM) và AVX (cho các vi xử lý x86).

Về mặt tính toán toán học và bộ nhớ, TinyChat tối ưu hóa các lớp tuyến tính (linear layers) thông qua cơ chế giải lượng tử hóa trọng số ngay khi chạy (on-the-fly weight dequantization) từ INT4 sang FP16. Hệ thống ứng dụng kỹ thuật gộp kernel ([[Kernel Fusion]]) để hợp nhất kernel dequantization với kernel nhân ma trận cho cả hai dạng phép toán:
- Phép nhân ma trận với ma trận (matrix-matrix / MM).
- Phép nhân ma trận với vector (matrix-vector / MV).

Cơ chế này ngăn chặn việc ghi các trọng số đã được giải lượng tử ngược trở lại bộ nhớ DRAM. Ngoài các lớp tuyến tính chứa trọng số lượng tử hóa, TinyChat tối ưu hóa cả các lớp không chứa trọng số lượng tử hóa (non-quantized layers), cùng các kernel chú ý (attention kernels), chuẩn hóa tầng (layer normalization) và chiếu tuyến tính (linear projection). Với AWQ 4-bit, hệ thống đạt mức tăng tốc tổng thể hơn $3\times$ trên GPU so với bản cài đặt FP16 từ [[Hugging Face]] trên nhiều họ LLM.

## Hiệu năng Thực nghiệm và Benchmark

Hiệu năng của TinyChat được đo đạc và benchmark trên GPU NVIDIA RTX 4090 và Jetson Orin dưới cấu hình thử nghiệm tiêu chuẩn: batch size = 1, độ dài chuỗi gợi ý (prompt length) cố định 4 tokens và sinh 200 tokens dựa trên độ trễ trung vị (median latency).

### Tăng tốc trên GPU Desktop và Laptop
Trên GPU RTX 4090, TinyChat đạt tốc độ thực thi nhanh hơn lên tới $3.9\times$ so với bản cài đặt FP16 từ [[Hugging Face]]. Khi đánh giá trên ba họ mô hình gồm Llama-2, MPT và Falcon, TinyChat mang lại mức tăng tốc dao động từ $2.7\text{-}3.9\times$:
- **Llama-2-7B**: Tối ưu hóa FP16 kernel fusion cải thiện tốc độ suy luận từ 52 tokens/s lên 62 tokens/s; đồng thời việc tích hợp các fast quantized linear kernels giúp mang lại thêm $3.1\times$ tăng tốc.
- **Falcon-7B**: Các tối ưu FP16 của TinyChat mang lại mức tăng tốc $1.6\times$ (nguyên nhân do triển khai chính thức của Falcon không hỗ trợ [[KV Cache]] đúng cách trong quá trình suy luận).
- **VILA-7B và VILA-13B**: Nhờ tận dụng lượng tử hóa 4-bit AWQ, TinyChat tăng tốc VILA-7B lên tới $3.1\times$ và VILA-13B lên tới $2.9\times$ trên nhiều nền tảng GPU khác nhau.

Ngoài ra, TinyChat hỗ trợ mở rộng trên nhiều họ mô hình phổ biến bao gồm StarCoder, StableCode (GPT-NeoX), Mistral và Falcon.

### So sánh với các Khung Suy luận Hiện hành
Trong môi trường [[LLM Serving]], TinyChat thể hiện sự vượt trội về mặt tốc độ so với các giải pháp hiện tại:
- **So với AutoGPTQ**: TinyChat đạt mức tăng tốc ít nhất $2.6\times$ và mang lại mức tăng tốc đáng kể trên đa dạng khối lượng công việc LLM (phân biệt với agent [[AutoGPT]]).
- **So với llama.cpp**: TinyChat đạt mức tăng tốc lên tới $1.7\times$ trên GPU Orin.
- **So với các hệ thống 4-bit hiện có trên Orin**: TinyChat cung cấp tốc độ tăng tốc từ $1.2\text{--}3.0\times$ khi thực thi các mô hình Llama được lượng hóa 4-bit trên NVIDIA Jetson Orin.

## Triển khai trên Thiết bị Di động và Hệ thống Biên

TinyChat mở rộng khả năng đưa các mô hình LLM kích thước lớn lên các thiết bị hạn chế về phần cứng, năng lượng và bộ nhớ:

| Phần cứng / Thiết bị | Mô hình triển khai | Cấu hình & Điều kiện thử nghiệm | Hiệu năng / Tốc độ đạt được |
| :--- | :--- | :--- | :--- |
| **NVIDIA Jetson Orin Nano** | Llama-2-70B | Bộ nhớ 8 GB RAM, công suất tiêu thụ 15 W | Triển khai thành công |
| **NVIDIA Jetson Orin** | Orin GPU (Tổng quát) | AWQ 4-bit / Mô hình VILA-7B & VILA-13B | Tăng tốc $3.5\times$ so với HF FP16; tăng tốc khoảng $3\times$ cho VILA-7B và VILA-13B |
| **Laptop GPU RTX 4070** | Llama-2-13B | Dung lượng bộ nhớ 8 GB VRAM | Đạt tốc độ 33 tokens/s (trong khi bản HF FP16 không thể chứa nổi mô hình 7B) |
| **Raspberry Pi 4B** | Các mô hình LLM 7B | Nền tảng vi xử lý nhúng | Đạt tốc độ 0.7 tokens/s |

Tổng hợp trên các nền tảng desktop, laptop và mobile GPUs, TinyChat đạt mức tăng tốc trung bình $3.2\text{--}3.3\times$ (và đạt từ 3 đến 4 lần tổng quát) so với triển khai FP16 của [[Hugging Face]].