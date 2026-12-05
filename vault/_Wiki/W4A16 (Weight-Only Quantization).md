---
type: concept
tags:
- type/concept
sources:
- 2026-09-20_arxiv_230600978_AWQ_Activation-aware_Weight_Qu
updated: '2026-12-06'
status: draft
source_count: 1
summary: "W4A16 là phương pháp lượng tử hóa trọng số 4-bit kết hợp activation 16-bit, tích hợp dequantization vào vòng lặp tính toán cho LLM."
aliases: ["Weight-Only Quantization 4-bit / Activation-16-bit", "W4A16", "Weight-Only Quantization"]
---

# W4A16 (Weight-Only Quantization)

W4A16 (Weight‑Only Quantization) là phương pháp lượng tử hoá trọng số 4‑bit kết hợp với activation 16‑bit, cho phép giảm lưu lượng bộ nhớ trọng số và tích hợp dequantization trực tiếp vào vòng lặp tính toán, thích hợp cho các mô hình LLM trên GPU hiện đại.

W4A16 (**Weight‑Only Quantization 4‑bit / Activation‑16‑bit**) xuất hiện như một bước tiến quan trọng so với các kỹ thuật lượng tử hoá truyền thống như **W8A8** (được sử dụng trong SmoothQuant). Trong W8A8, trọng số và activation cùng dùng một kiểu dữ liệu (thường là 8‑bit), cho phép lưu trữ và tính toán đồng nhất. Ngược lại, W4A16 tách biệt **weight** (4‑bit) và **activation** (16‑bit), do đó bộ nhớ truy cập trọng số giảm đáng kể, nhưng yêu cầu **dequantization** phải được thực hiện ngay trong vòng lặp tính toán chính để tránh chi phí chuyển đổi dữ liệu phụ.  

Đối với các mô hình lớn như **LLaMA‑7B** chạy ở chế độ FP16 trên **GPU RTX 4090**, các số liệu thực nghiệm cho thấy:  
\[
\text{Generation latency} = 310\ \text{ms} \; (\text{20 token}),\qquad
\text{Prompt summarization latency} = 10\ \text{ms} \; (\text{200 token})
\]  
Điều này phản ánh sự chênh lệch lớn giữa **generation** (công việc memory‑bound) và **prompt processing** (công việc compute‑bound).  

RTX 4090 cung cấp **165 TFLOPS** tính toán và **1 TB/s** băng thông bộ nhớ, nghĩa là bất kỳ tác vụ nào có *arithmetic intensity* $I < 165\ \text{FLOP/Byte}$ sẽ bị giới hạn bởi băng thông bộ nhớ. Trong thực tế, giai đoạn generation của LLM ở FP16 có $I \approx 1\ \text{FLOP/Byte}$, do đó nó hoàn toàn **memory‑bound**.  

Áp dụng **AWQ** (Activation‑aware Weight Quantization) vào W4A16 giúp giảm **4×** lưu lượng bộ nhớ trọng số, nâng $I$ lên khoảng **4 FLOP/Byte**. Khi $I$ tăng, mô hình tiếp cận mức hiệu năng lý thuyết:
\[
\text{Peak TFLOPS}_{\text{AWQ}} \approx 4\ \text{TFLOPS} \; (\text{tăng tốc } 4\times)
\]  
Nhờ đó, W4A16 kết hợp với AWQ có tiềm năng giảm thời gian generation đáng kể trên RTX 4090, đặc biệt khi *arithmetic intensity* được nâng lên gần mức giới hạn bộ nhớ.

### So sánh nhanh W4A16 ↔ W8A8  

| Đặc điểm | **W4A16** | **W8A8** (SmoothQuant) |
|---|---|---|
| Trọng số (weight) | 4 bit | 8 bit |
| Activation | 16 bit | 8 bit |
| Kiểu dữ liệu lưu trữ | Khác nhau (weight vs activation) | Đồng nhất |
| Yêu cầu dequantization | **Có** (nhúng trong vòng tính) | Không |
| Giảm lưu lượng trọng số | ~4× (so với FP16) | ~2× (so với FP16) |
| Arithmetic intensity (sau quant) | ≈ 4 FLOP/Byte (với AWQ) | ≈ 2 FLOP/Byte |
| Tốc độ lý thuyết trên RTX 4090 | 4 TFLOPS ($4\times$) | 2 TFLOPS ($2\times$) |

Như vậy, **W4A16** không chỉ giảm nhu cầu bộ nhớ mà còn tạo tiền đề cho các kỹ thuật như **AWQ** tối ưu hoá *arithmetic intensity*, giúp các mô hình LLM đạt hiệu năng gần với giới hạn phần cứng trên các GPU mạnh như RTX 4090.  

Liên quan: [[AWQ (Activation-aware Weight Quantization)]].