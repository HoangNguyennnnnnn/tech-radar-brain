---
type: concept
tags:
- type/concept
sources:
- 2026-09-20_arxiv_230600978_AWQ_Activation-aware_Weight_Qu
updated: '2026-10-03'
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

**AWQ** là phương pháp [[Post-Training Quantization|lượng tử hoá sau huấn luyện]] *chỉ-trọng-số* (weight-only) cho [[Large Language Model|mô hình ngôn ngữ lớn]], thiết kế để chạy LLM ngay trên thiết bị (on-device). Ý tưởng gốc: **không phải trọng số nào cũng quan trọng như nhau** — chỉ cần bảo vệ ~1% "kênh trọng số nổi bật" (salient channels) là giảm được phần lớn sai số lượng tử ([AWQ paper](https://arxiv.org/abs/2306.00978), MLSys 2024 Best Paper). Xem thêm [[Nén mô hình ngôn ngữ lớn]].

## Phát hiện nền: chọn kênh nổi bật theo ACTIVATION, không theo trọng số

Giữ 0,1–1% kênh ở FP16 (phần còn lại INT3, group size 128) cải thiện mạnh perplexity — **nhưng chỉ khi chọn kênh theo phân bố activation**. Trên OPT-1.3B (WikiText PPL, thấp hơn là tốt hơn): FP16 14,62 · RTN 119,00 · giữ 1% theo activation 25,03 → 16,91 (0,1% → 1%); còn chọn theo chuẩn $L_2$ của trọng số hay chọn ngẫu nhiên gần như không cải thiện (98–119). Lý do giả định: đặc trưng đầu vào có magnitude lớn thì quan trọng hơn, giữ trọng số tương ứng ở FP16 sẽ bảo toàn các đặc trưng đó.

Hạn chế của cách này: dữ liệu **mixed-precision** (1% FP16 + 99% INT3) làm hệ thống khó hiện thực hiệu quả → cần cách bảo vệ mà KHÔNG thật sự giữ FP16.

## Cách làm: co giãn theo kênh (activation-aware scaling)

Với một nhóm trọng số $\mathbf{w}$, phép lượng tử là $Q(\mathbf{w})=\Delta\cdot\text{Round}(\mathbf{w}/\Delta)$, $\Delta=\max(|\mathbf{w}|)/2^{N-1}$. Nhân một trọng số nổi bật với $s>1$ rồi chia ngược activation ($x/s$) cho tỉ lệ sai số mới trên cũ là $\frac{\Delta'}{\Delta}\cdot\frac{1}{s}$; vì $\Delta'\approx\Delta$ (co giãn 1 phần tử thường không đổi max của nhóm) và $s>1$ nên sai số của kênh nổi bật GIẢM. Đo trên OPT-6.7B: $s=1$ (RTN) PPL 23,54 → $s=2$ **11,92**; $s=4$ kém hơn (12,36) vì $\Delta$ tăng làm hỏng các kênh không nổi bật (21,2% kênh bị đổi $\Delta$).

Vì vậy AWQ **tìm** hệ số co giãn tối ưu cho từng kênh đầu vào, tối thiểu hoá sai lệch đầu ra của lớp:

$$\mathbf{s}^{*}=\arg\min_{\mathbf{s}}\lVert Q(\mathbf{W}\cdot\text{diag}(\mathbf{s}))(\text{diag}(\mathbf{s})^{-1}\mathbf{X})-\mathbf{W}\mathbf{X}\rVert$$

Không gian tìm kiếm rút về **một siêu tham số**: $\mathbf{s}=\mathbf{s_X}^{\alpha}$ với $\mathbf{s_X}$ là magnitude activation trung bình mỗi kênh, $\alpha$ dò lưới trên $[0,1]$; kèm weight clipping để giảm MSE. Hàm lượng tử không khả vi nên không dùng backpropagation — đây là điểm khác GPTQ: **không regression, không backprop**, chỉ cần thống kê activation offline.

## Số liệu so với RTN và GPTQ

INT3-g128, WikiText-2 PPL (thấp hơn tốt hơn) — Llama-2 7B/13B/70B và LLaMA 7B/13B/30B/65B:

| Cấu hình | L2-7B | L2-13B | L2-70B | 7B | 13B | 30B | 65B |
|---|---|---|---|---|---|---|---|
| FP16 | 5,47 | 4,88 | 3,32 | 5,68 | 5,09 | 4,10 | 3,53 |
| RTN | 6,66 | 5,52 | 3,98 | 7,01 | 5,88 | 4,88 | 4,24 |
| [[GPTQ]] | 6,43 | 5,48 | 3,88 | 8,81 | 5,66 | 4,88 | 4,17 |
| GPTQ-R (reorder) | 6,42 | 5,41 | 3,86 | 6,53 | 5,64 | 4,74 | 4,21 |
| **AWQ** | **6,24** | **5,32** | **3,74** | **6,35** | **5,52** | **4,61** | **3,95** |

INT4-g128 AWQ cũng dẫn (vd L2-7B 5,60 vs GPTQ 5,69 · 65B 3,62 vs 3,66). Tác vụ hạ nguồn (INT4-g128): MBPP pass@1 CodeLlama-7B-Instruct AWQ **40,64** vs GPTQ 31,97 (FP16 38,53); GSM8K Llama-2-70B AWQ **56,40** vs GPTQ 56,03 (FP16 56,41).

## Vì sao AWQ tổng quát hơn (điểm quyết định khi chọn phương pháp)

- **Ít phụ thuộc calibration set**: chỉ đo magnitude trung bình mỗi kênh → đạt perplexity tốt với tập calibration **nhỏ hơn 10×** so với GPTQ.
- **Bền với lệch phân bố**: đổi miền calibration (PubMed↔Enron, OPT-6.7B INT3-g128) AWQ chỉ tăng 0,5–0,6 PPL, còn GPTQ tệ hơn **2,3–4,9** PPL.
- **Instruction-tuned và đa phương thức**: cải thiện Vicuna (7B/13B) so với RTN/GPTQ theo đánh giá GPT-4; là nghiên cứu đầu tiên lượng tử hoá bit-thấp cho VLM (OpenFlamingo-9B trên COCO captioning, LLaVA-13B).
- **Trực giao với GPTQ**: ở INT2-g64, AWQ+GPTQ tốt hơn GPTQ đơn lẻ (OPT-6.7B 15,71 vs 16,65).

## TinyChat: biến tiết kiệm bộ nhớ thành tốc độ thật

W4A16 tiết kiệm ~4× bộ nhớ nhưng phải giải nén trong vòng lặp tính toán mới nhanh. Phân tích trên Llama-7B/RTX 4090: sinh 20 token mất 310 ms trong khi đọc prompt 200 token chỉ 10 ms → **giai đoạn sinh là cổ chai và bị chặn bởi băng thông bộ nhớ** (arithmetic intensity ≈ 1 ở FP16, so với ngưỡng 165 của GPU). Vì vậy lượng tử hoá *chỉ trọng số* mới hiệu quả cho on-device. TinyChat dùng giải nén on-the-fly, kernel fusion và **SIMD-aware weight packing** (ARM NEON 128-bit) → **3,2–3,3× nhanh hơn** FP16 trên GPU desktop/laptop/mobile, và chạy được Llama-2-70B trên GPU di động.

## Liên quan
- [[Qwen3-4B-Instruct-2507]]
- [[Kỹ thuật Tokenization và Biểu diễn Không gian Vector trong LLM]]
- [[AWQ hay GPTQ — chọn mặc định cho model mới]] — ghi chú quyết định của chủ nhân vault
- [[GPTQ]] — hướng đối chiếu chính: dùng thông tin bậc hai (Hessian) + cập nhật bù sai số
- [[Post-Training Quantization]] — họ phương pháp chứa cả hai
- [[Nén mô hình ngôn ngữ lớn]] — bức tranh chung: lượng tử hoá, tỉa, chưng cất

## Cập nhật [2026-09-20]

## Tối ưu hiện thực (Implementation): Luồng dữ liệu và RMSNorm Fusion

Khi triển khai AWQ thực tế trên GPU (như TinyChat, [[vLLM]]), luồng dữ liệu được tối ưu cực kỳ khôn ngoan bằng cách tận dụng kiến trúc Pre-Norm (RMSNorm đứng trước lớp Linear):

1. **Fusion hệ số tỉ lệ ($1/s$) vào RMSNorm:** Việc chia dữ liệu đầu vào cho $s$ để cân bằng lại không được tính toán rời rạc lúc chạy. Thay vào đó, nó được **hợp nhất (fuse) từ trước** vào thẳng trọng số $\gamma$ của lớp RMSNorm ($\gamma' = \gamma / s$). Nhờ đó, thao tác chia $s$ tốn **0 chi phí (zero-overhead)** trong lúc suy luận.
2. **Luồng dữ liệu phần cứng (Vòng đời của 1 Layer):**
   - **(1) Đọc từ VRAM:** Bốc Activation $X$ (FP16) và trọng số RMSNorm $\gamma'$ (FP16) từ VRAM lên.
   - **(2) RMSNorm:** Tính toán chuẩn hóa ngay trên lõi xử lý, sinh ra $X_{norm}$ (FP16).
   - **(3) Linear Layer (Giải nén On-the-fly):** GPU dùng kỹ thuật Tiling bốc từng khối trọng số **INT4** từ VRAM lên SRAM. Tại đây, giải nén nó thành **FP16**, nhân với khối $X_{norm}$ tương ứng, cộng dồn kết quả. Ngay sau khi nhân xong, mảnh trọng số FP16 đó bị xóa ngay khỏi SRAM để nhường chỗ bốc khối INT4 tiếp theo.
   - **(4) Ghi về VRAM:** Sau khi cộng dồn toàn bộ, kết quả cuối cùng (Output FP16) được ghi trả lại về kho VRAM, sẵn sàng làm Input cho Layer tiếp theo.