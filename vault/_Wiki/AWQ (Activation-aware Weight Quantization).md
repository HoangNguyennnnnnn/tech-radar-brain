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
- AWQ
- Activation-aware Weight Quantization
- Lượng tử hoá trọng số theo activation
summary: 'Lượng tử hoá chỉ-trọng-số cho LLM: bảo vệ ~1% kênh nổi bật chọn theo activation
  bằng co giãn theo kênh, không backprop — tổng quát hơn GPTQ, kèm TinyChat 3,2–3,3×
  tốc độ.'
---

# AWQ (Activation-aware Weight Quantization)

**AWQ** (Activation-aware Weight Quantization — Lượng tử hóa trọng số nhận biết kích hoạt) là phương pháp [[Post-Training Quantization|lượng tử hoá sau huấn luyện]] low-bit *chỉ-trọng-số* (weight-only) cho [[Large Language Model|mô hình ngôn ngữ lớn]] (LLM), thiết kế đặc biệt để tối ưu hóa tính thân thiện với phần cứng và chạy LLM trực tiếp trên thiết bị (on-device). Ý tưởng gốc: **không phải trọng số nào cũng quan trọng như nhau** — chỉ cần bảo vệ ~0,1%–1% "kênh trọng số nổi bật" (salient channels / salient weights) là giảm được phần lớn sai số lượng tử ([AWQ paper](https://arxiv.org/abs/2306.00978), MLSys 2024 Best Paper). Xem thêm [[Nén mô hình ngôn ngữ lớn]].

Khác với các kỹ thuật quantization-aware training hay tối ưu hoá phụ thuộc backpropagation/reconstruction, AWQ **không dùng regression, không backprop hay tái thiết lập**, chỉ thu thập thống kê kích hoạt (activation) offline. Nhờ đó, AWQ giữ được năng lực tổng quát hóa vượt trội trên nhiều miền dữ liệu, tác vụ chuyên ngành (lập trình, toán học) và phương thức (modalities) khác nhau mà không bị over-fit vào tập hiệu chỉnh (calibration set).

## Phát hiện nền: chọn kênh nổi bật theo ACTIVATION, không theo trọng số

Giữ 0,1–1% kênh ở FP16 (phần còn lại INT3, group size 128) cải thiện mạnh perplexity — **nhưng chỉ khi chọn kênh theo phân bố activation**. 
- Trên OPT-1.3B (WikiText PPL, thấp hơn là tốt hơn): FP16 14,62 · RTN 119,00 · giữ 1% theo activation 25,03 → 16,91 (0,1% → 1%); còn chọn theo chuẩn $L_2$ của trọng số hay chọn ngẫu nhiên gần như không cải thiện (98–119).
- Theo thực nghiệm trên benchmark gốc (Bảng 1, Figure 2), việc giữ 1% trọng số nổi bật dựa trên activation ở dạng FP16 giúp cải thiện perplexity của mô hình từ 43,2 xuống 13,0 so với RTN.

Lý do: đặc trưng đầu vào có magnitude lớn thì quan trọng hơn, giữ trọng số tương ứng ở FP16 sẽ bảo toàn các đặc trưng đó. Tuy nhiên, hạn chế lớn của cách này là dữ liệu **mixed-precision** (1% FP16 + 99% INT3) khiến việc thực hiện trên phần cứng vô cùng khó khăn và thiếu hiệu quả → cần cách bảo vệ kênh nổi bật mà KHÔNG thật sự phải giữ FP16.

## Cách làm: co giãn theo kênh (activation-aware scaling)

### Hàm lượng tử hóa và sai số tròn
Với một nhóm trọng số $\mathbf{w}$, hàm lượng tử hóa tiêu chuẩn là:

$$Q(\mathbf{w})=\Delta\cdot\text{Round}(\mathbf{w}/\Delta), \quad \Delta=\frac{\max(|\mathbf{w}|)}{2^{N-1}}$$

Do lỗi của hàm `Round` phân bố đồng đều trên khoảng $[0, 0,5]$, lỗi tròn trung bình kỳ vọng (expected rounding error) được ước tính khoảng $0,25$.

### Tỉ lệ co giãn (Per-channel scaling)
Nhân một trọng số nổi bật với hệ số $s>1$ rồi chia ngược activation ($x/s$), tỷ lệ sai số tương đối mới so với cũ là:

$$\frac{\Delta'}{\Delta}\cdot\frac{1}{s}$$

Vì $\Delta'\approx\Delta$ (co giãn 1 phần tử thường không đổi max của nhóm) và $s>1$ nên sai số tương đối của kênh nổi bật GIẢM đáng kể mà không phát sinh chi phí phần cứng mixed-precision. Đo trên OPT-6.7B: $s=1$ (RTN) PPL 23,54 → $s=2$ **11,92**; $s=4$ kém hơn (12,36) vì $\Delta$ tăng làm hỏng các kênh không nổi bật (21,2% kênh bị đổi $\Delta$).

### Tối ưu hóa hệ số scaling và Weight Clipping
Vì vậy, AWQ tìm hệ số co giãn tối ưu cho từng kênh đầu vào nhằm tối thiểu hoá sai lệch đầu ra của lớp:

$$\mathbf{s}^{*}=\arg\min_{\mathbf{s}} \mathcal{L}(\mathbf{s}) = \arg\min_{\mathbf{s}}\lVert Q(\mathbf{W}\cdot\text{diag}(\mathbf{s})^{-1})(\text{diag}(\mathbf{s})\mathbf{X})-\mathbf{W}\mathbf{X}\rVert$$

Để cân bằng giữa việc bảo vệ kênh quan trọng và kênh không quan trọng, không gian tìm kiếm rút về **một siêu tham số**: $\mathbf{s}=\mathbf{s_X}^{\alpha}$ với $\mathbf{s_X}$ là magnitude activation trung bình mỗi kênh, $\alpha$ được dò lưới (grid search với 20 điểm) trên $[0,1]$ ($\alpha=0$ là không scale, $\alpha=1$ là scale mạnh nhất). AWQ cũng tích hợp kỹ thuật cắt tỉa trọng số (**weight clipping**) để tối thiểu hóa sai số toàn cục MSE (Mean Squared Error) từ quá trình lượng tử hóa.

Hàm lượng tử không khả vi nên không dùng backpropagation — đây là điểm khác GPTQ: **không regression, không backprop**, chỉ cần thống kê activation offline.

## Số liệu so với RTN và GPTQ

Trên cấu hình lượng tử hóa 3-bit nhóm 128 ($INT3-g128$), AWQ đạt kết quả ấn tượng trên các mô hình dòng OPT (Table 5) và các dòng LLM phổ biến. Dưới đây là kết quả WikiText-2 PPL (thấp hơn tốt hơn) trên Llama-2 7B/13B/70B và LLaMA 7B/13B/30B/65B:

| Cấu hình | L2-7B | L2-13B | L2-70B | 7B | 13B | 30B | 65B |
|---|---|---|---|---|---|---|---|
| FP16 | 5,47 | 4,88 | 3,32 | 5,68 | 5,09 | 4,10 | 3,53 |
| RTN | 6,66 | 5,52 | 3,98 | 7,01 | 5,88 | 4,88 | 4,24 |
| [[GPTQ]] | 6,43 | 5,48 | 3,88 | 8,81 | 5,66 | 4,88 | 4,17 |
| GPTQ-R (reorder) | 6,42 | 5,41 | 3,86 | 6,53 | 5,64 | 4,74 | 4,21 |
| **AWQ** | **6,24** | **5,32** | **3,74** | **6,35** | **5,52** | **4,61** | **3,95** |

INT4-g128 AWQ cũng dẫn đầu (vd: L2-7B 5,60 vs GPTQ 5,69 · 65B 3,62 vs 3,66). 

Về tác vụ hạ nguồn (INT4-g128): 
- Tác vụ lập trình (MBPP pass@1 CodeLlama-7B-Instruct): AWQ **40,64** vs GPTQ 31,97 (FP16 38,53).
- Tác vụ toán học (GSM8K Llama-2-70B): AWQ **56,40** vs GPTQ 56,03 (FP16 56,41).

## Vì sao AWQ tổng quát hơn (điểm quyết định khi chọn phương pháp)

- **Ít phụ thuộc calibration set**: chỉ đo quy mô kích hoạt trung bình từng kênh → đạt perplexity tốt với tập calibration **nhỏ hơn 10×** so với GPTQ (trên OPT-6.7B $INT3-g128$, AWQ chỉ cần 16 sequences so với 192 sequences của GPTQ).
- **Bền với lệch phân phối (Out-of-distribution)**: khi đánh giá trên 1.000 mẫu của PubMed Abstracts và Enron Emails với phân phối tập calibration khác hoàn toàn tập đánh giá (PubMed↔Enron, OPT-6.7B INT3-g128), AWQ chỉ tăng 0,5–0,6 PPL, còn GPTQ suy giảm nghiêm trọng (**tăng 2,3–4,9 PPL**).
- **Instruction-tuned và đa phương thức**: cải thiện rõ rệt các mô hình căn chỉnh theo lệnh như Vicuna (7B/13B) theo đánh giá GPT-4; là nghiên cứu đầu tiên áp dụng thành công lượng tử hoá bit-thấp cho VLM (OpenFlamingo-9B trên COCO captioning, LLaVA-13B).
- **Trực giao với GPTQ**: ở mức lượng tử hóa cực thấp như $INT2-g64$, AWQ hoàn toàn trực giao và có thể kết hợp với GPTQ (AWQ+GPTQ đạt OPT-6.7B PPL 15,71 vs GPTQ đơn lẻ 16,65).

## Bảng so sánh tổng hợp các phương pháp

| Tiêu chí / Chỉ số | RTN (Round-to-Nearest) | Mixed-Precision (1% FP16) | [[GPTQ]] | AWQ (Activation-aware Weight Quantization) |
| :--- | :--- | :--- | :--- | :--- |
| **Cơ chế bảo vệ trọng số** | Không | Giữ 0.1%–1% salient weights ở FP16 | Tối ưu hóa sai số dòng cột bằng Hessian | Activation-aware per-channel scaling ($s>1$) |
| **Tính thân thiện phần cứng** | Cao | Khó triển khai trên phần cứng | Cao | Cao (uniform quantization) |
| **Kích thước Calibration Set (OPT-6.7B $INT3-g128$)** | Không yêu cầu | Không yêu cầu | 192 sequences | 16 sequences (nhỏ hơn $10\times$) |
| **Mức tăng Perplexity khi lệch phân phối dữ liệu (PubMed/Enron)** | Cao | N/A | Tăng 2,3 – 4,9 | Chỉ tăng 0,5 – 0,6 |
| **Mức giảm bộ nhớ & Tăng tốc (vs FP16 Huggingface)** | N/A | N/A | N/A | Nén bộ nhớ ~4×, Tăng tốc 3,2–3,3× |
| **Khả năng kết hợp** | Cơ bản | Không | Kết hợp được với AWQ ($INT2-g64$) | Trực giao, kết hợp được với GPTQ |

## Triển khai phần cứng và Ứng dụng thực tế

Lượng tử hóa [[W4A16 (Weight-Only Quantization)|W4A16]] tiết kiệm ~4× bộ nhớ VRAM nhưng phải giải nén trong vòng lặp tính toán mới đạt tốc độ thực tế. Phân tích trên Llama-7B/RTX 4090: sinh 20 token mất 310 ms trong khi đọc prompt 200 token chỉ mất 10 ms → **giai đoạn sinh token là cổ chai và bị chặn bởi băng thông bộ nhớ** (arithmetic intensity ≈ 1 ở FP16, so với ngưỡng 165 của GPU). Vì vậy, lượng tử hoá *chỉ trọng số* mang lại hiệu quả rất cao cho thiết bị.

Hệ thống [[TinyChat]] áp dụng giải nén on-the-fly, [[Kernel Fusion|kernel fusion]] và **[[SIMD-aware Weight Packing|SIMD-aware weight packing]]** (ARM NEON 128-bit) giúp AWQ đạt:
- **Tốc độ xử lý**: Nhanh hơn **3,2–3,3×** so với bản triển khai FP16 tiêu chuẩn của [[Hugging Face]] trên GPU desktop, laptop và thiết bị di động.
- **Khả năng chạy trên phần cứng hạn chế**:
  - Mô hình 13B đạt tốc độ phát sinh 30 token/giây trên laptop dùng GPU RTX 4070 (8GB VRAM).
  - Cho phép chạy trực tiếp Llama-2-70B trên một thiết bị NVIDIA Jetson Orin duy nhất (64GB RAM).
  - Triển khai mô hình Falcon-180B trên một GPU NVIDIA H200 duy nhất.
- **Hệ sinh thái hỗ trợ**: AWQ trở thành chuẩn công nghiệp, được tích hợp rộng rãi trong [[LLM Serving]] và các framework lớn: HuggingFace Transformers, [[NVIDIA]] TensorRT-LLM, Microsoft DirectML, Google Vertex AI, Intel Neural Compressor, Amazon SageMaker, AMD, FastChat, [[vLLM]], và LMDeploy.

## Tối ưu hiện thực (Implementation): Luồng dữ liệu và RMSNorm Fusion

Khi triển khai AWQ thực tế trên GPU (như [[TinyChat]], [[vLLM]]), luồng dữ liệu được tối ưu bằng cách tận dụng kiến trúc Pre-Norm (RMSNorm đứng trước lớp Linear):

1. **Fusion hệ số tỉ lệ ($1/s$) vào RMSNorm:** Việc chia dữ liệu đầu vào cho $s$ để cân bằng lại không được tính toán rời rạc lúc chạy. Thay vào đó, nó được **hợp nhất (fuse) từ trước** vào thẳng trọng số $\gamma$ của lớp RMSNorm ($\gamma' = \gamma / s$). Nhờ đó, thao tác chia $s$ tốn **0 chi phí (zero-overhead)** trong lúc suy luận.
2. **Luồng dữ liệu phần cứng (Vòng đời của 1 Layer):**
   - **(1) Đọc từ VRAM:** Bốc Activation $X$ (FP16) và trọng số RMSNorm $\gamma'$ (FP16) từ VRAM lên.
   - **(2) RMSNorm:** Tính toán chuẩn hóa ngay trên lõi xử lý, sinh ra $X_{norm}$ (FP16).
   - **(3) Linear Layer (Giải nén On-the-fly):** GPU dùng kỹ thuật Tiling bốc từng khối trọng số **INT4** từ VRAM lên SRAM. Tại đây, giải nén nó thành **FP16**, nhân với khối $X_{norm}$ tương ứng, cộng dồn kết quả. Ngay sau khi nhân xong, mảnh trọng số FP16 đó bị xóa ngay khỏi SRAM để nhường chỗ bốc khối INT4 tiếp theo.
   - **(4) Ghi về VRAM:** Sau khi cộng dồn toàn bộ, kết quả cuối cùng (Output FP16) được ghi trả lại về kho VRAM, sẵn sàng làm Input cho Layer tiếp theo.

## Liên quan
- [[AWQ (Activation-aware Weight Quantization) — Bảng số liệu (nguồn)]]
- [[Qwen3-4B-Instruct-2507]]
- [[Kỹ thuật Tokenization và Biểu diễn Không gian Vector trong LLM]]
- [[AWQ hay GPTQ — chọn mặc định cho model mới]] — ghi chú quyết định của chủ nhân vault
- [[GPTQ]] — hướng đối chiếu chính: dùng thông tin bậc hai (Hessian) + cập nhật bù sai số
- [[Post-Training Quantization]] — họ phương pháp chứa cả hai
- [[Nén mô hình ngôn ngữ lớn]] — bức tranh chung: lượng tử hoá, tỉa, chưng cất
- [[LLM Serving]] — hạ tầng phục vụ suy luận mô hình lớn
- [[TinyChat]] — framework triển khai AWQ hiệu năng cao trên thiết bị edge/on-device