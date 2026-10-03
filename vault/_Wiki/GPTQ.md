---
type: concept
aliases:
- GPTQ Quantization
tags:
- type/concept
sources:
- 2026-09-19_arxiv_221017323_GPTQ_Accurate_Post-Training_Qu
updated: '2026-10-03'
status: draft
source_count: 1
summary: 'PTQ một lần cho trọng số LLM dựa trên thông tin bậc hai (mở rộng OBQ): OPT-175B
  xuống 3–4 bit trong ~4 giờ GPU, gần như không mất perplexity.'
---

# GPTQ

**GPTQ** là phương pháp **[[Post-Training Quantization]]** *một lần* (one-shot) cho **trọng số** của
mô hình [[Transformer (deep learning)|Transformer]] sinh (GPT/OPT/BLOOM), dựa trên **thông tin bậc hai xấp xỉ**: nó mở rộng
[[Optimal Brain Quantization (OBQ)]] để chạy được ở quy mô trăm tỷ tham số [GPTQ paper](https://arxiv.org/abs/2210.17323). Tên ghép họ mô hình
OPT với viết tắt PTQ. Tác giả: Elias Frantar, Saleh Ashkboos, Torsten Hoefler, Dan Alistarh
(IST Austria, ETH Zurich, NeuralMagic) — ICLR 2023; mã nguồn: https://github.com/IST-DASLab/gptq.

## Vấn đề
- Tham số GPT3-175B chiếm 326GB ở FP16 → vượt mọi GPU đơn, suy luận phải chạy đa GPU [GPTQ paper](https://arxiv.org/abs/2210.17323).
- PTQ chính xác (AdaRound, BRECQ, OBQ) khó mở rộng tới hàng tỷ tham số; các công trình cho mô hình
  lớn (ZeroQuant, LLM.int8(), nuQmm) chỉ làm tròn tới mức gần nhất (**RTN**) — ổn ở 8-bit nhưng mất
  chính xác khi nén mạnh hơn [GPTQ paper](https://arxiv.org/abs/2210.17323).

## Phương pháp
Lượng tử **từng lớp**: với trọng số $\mathbf{W}$ và đầu vào lớp $\mathbf{X}$ của vài mẫu hiệu chỉnh,
tìm $\text{argmin}_{\mathbf{\widehat{W}}}\,||\mathbf{W}\mathbf{X}-\mathbf{\widehat{W}}\mathbf{X}||_{2}^{2}$;
lưới lượng tử cố định trước. Khởi điểm là OBQ (lượng tử từng trọng số theo thứ tự tham lam, bù sai số
cho trọng số còn lại; chi phí $O(d_{\text{row}}\cdot d_{\text{col}}^{3})$). GPTQ thêm 3 bước [GPTQ paper](https://arxiv.org/abs/2210.17323):
1. **Arbitrary Order Insight** — thứ tự tham lam chỉ hơn thứ tự bất kỳ một chút trên lớp lớn, nên
   GPTQ lượng tử **mọi hàng theo cùng một thứ tự cột**. Khi đó $\mathbf{H}_{F}^{-1}$ chung cho mọi
   hàng (chỉ phụ thuộc $\mathbf{X}$), chỉ cập nhật $d_{\text{col}}$ lần thay vì
   $d_{\text{row}}\cdot d_{\text{col}}$ lần → chi phí
   $O(\text{max}\,\{d_{\text{row}}\cdot d_{\text{col}}^{2},d_{\text{col}}^{3}\})$, nhanh hơn
   $\text{min}\,\{d_{\text{row}},d_{\text{col}}\}$ lần.
2. **Lazy Batch-Updates** — cách làm trực tiếp bị nghẽn băng thông bộ nhớ (ít FLOP trên mỗi phần tử).
   GPTQ xử lý $B=128$ cột một lần, chỉ cập nhật trong khối đó và khối $B\times B$ của
   $\mathbf{H}^{-1}$, rồi mới cập nhật toàn cục. Không giảm lượng tính toán nhưng nhanh hơn khoảng
   một bậc độ lớn trên mô hình rất lớn.
3. **Cholesky Reformulation** — sai số số học tích luỹ làm $\mathbf{H}_{F}^{-1}$ mất xác định dương
   (gần như chắc chắn ở mô hình trên vài tỷ tham số), cập nhật trọng số sai hướng. GPTQ tính trước
   mọi thông tin cần từ $\mathbf{H}^{-1}$ bằng phân rã Cholesky, kèm dampening $\lambda$ = 1% trung
   bình đường chéo của $\mathbf{H}$.

Toàn bộ [[Bản đồ — Thuật toán & Kỹ thuật (toàn bộ)|thuật toán]] dùng $\mathbf{H}^{-1}=(2\mathbf{X}\mathbf{X}^{\top}+\lambda\mathbf{I})^{-1}$ và
khối $B$ cột (Algorithm 1 trong paper) [GPTQ paper](https://arxiv.org/abs/2210.17323).

## Thiết lập thực nghiệm
- PyTorch + HuggingFace (OPT, BLOOM); mọi mô hình, kể cả 175B, lượng tử trên **1 GPU A100 80GB**.
- Dữ liệu hiệu chỉnh: **128 đoạn ngẫu nhiên × 2048 token từ C4** — không dùng dữ liệu của tác vụ,
  nên kết quả vẫn là "zero-shot".
- Lưới per-row asymmetric min-max (như LLM.int8()); nạp từng Transformer block (6 lớp) vào GPU; đầu
  vào mỗi lớp lấy từ mô hình **đã lượng tử một phần** (cải thiện rõ, chi phí không đáng kể).
- Baseline chính: RTN trên đúng lưới đó [GPTQ paper](https://arxiv.org/abs/2210.17323).

## Kết quả chính
| | Mô hình | FP16 | RTN 4-bit | GPTQ 4-bit | RTN 3-bit | GPTQ 3-bit |
|---|---|---|---|---|---|---|
| Perplexity WikiText2 | OPT-175B | 8.34 | 10.54 | 8.37 | 7.3e3 | 8.68 |
| Perplexity WikiText2 | BLOOM-176B | 8.11 | 8.37 | 8.21 | 571 | 8.64 |

- **Thời gian lượng tử** (1 A100): OPT-13B 20.9 phút · OPT-30B 44.9 phút · OPT-66B 1.6 giờ · OPT-175B
  4.2 giờ · BLOOM-176B 3.8 giờ. So sánh: ZeroQuant-LKD mất 3 giờ cho mô hình 1.3B [GPTQ paper](https://arxiv.org/abs/2210.17323).
- Ở 4-bit, OPT-175B chỉ tăng 0.03 perplexity (RTN tăng 2.2, kém cả mô hình 13B FP16). Ở 3-bit RTN sụp
  đổ, GPTQ vẫn giữ tốt. Mô hình càng lớn càng dễ lượng tử (ngoại lệ OPT-66B, nhiều unit chết ở các
  lớp đầu) [GPTQ paper](https://arxiv.org/abs/2210.17323).
- **Grouping** (lượng tử độc lập từng nhóm $g$ trọng số liên tiếp): g1024 (~0.02 bit thêm) giảm
  perplexity khoảng 0.2; g128 (~0.15 bit) giảm thêm khoảng 0.1 [GPTQ paper](https://arxiv.org/abs/2210.17323).
- **Lượng tử cực độ**: ~2.2 bit (g128) tăng perplexity dưới 1.5; ~2.6 bit (g32) tăng 0.6–0.7;
  **ternary** (−1, 0, +1; g8) cho OPT-175B đạt 9.20 perplexity WikiText2 (giảm dưới 1 điểm) [GPTQ paper](https://arxiv.org/abs/2210.17323).
- Mô hình nhỏ: ngang PTQ tốt nhất ở 4-bit (ResNet18/50), hơi kém ở 3-bit, nhưng mất dưới 1 phút thay
  vì khoảng 1 giờ; so với OBQ trên BERT-base và OPT-125M thì 4-bit tương đương, 3-bit nhỉnh hơn [GPTQ paper](https://arxiv.org/abs/2210.17323).
- Zero-shot (LAMBADA, ARC, PIQA): cùng xu hướng — ở 4-bit RTN còn ổn, ở 3-bit RTN sụp, GPTQ vẫn tốt [GPTQ paper](https://arxiv.org/abs/2210.17323).

## Suy luận thực tế
- OPT-175B 3-bit ≈ 63GB (embedding và output layer giữ FP16) cộng khoảng 9GB [[KV Cache]] cho 2048
  token → vừa **1 A100 80GB** (FP16 cần 5×A100; LLM.int8() cần 3) [GPTQ paper](https://arxiv.org/abs/2210.17323).
- Kernel nhân ma-trận-lượng-tử × vector-FP16 giải lượng tử động (không cần lượng tử activation); vì
  sinh token bị giới hạn bởi băng thông bộ nhớ nên đọc ít dữ liệu hơn là nhanh hơn [GPTQ paper](https://arxiv.org/abs/2210.17323):

| GPU | FP16 | GPTQ 3-bit | Tăng tốc | Số GPU |
|---|---|---|---|---|
| A100 80GB | 230 ms/token | 71 ms/token | 3.24× | 5 → 1 |
| A6000 48GB | 589 ms/token | 130 ms/token | 4.53× | 8 → 2 |

## Hạn chế (theo tác giả)
- Tăng tốc đến từ **giảm di chuyển bộ nhớ**, không giảm lượng tính toán — phần cứng phổ biến chưa hỗ
  trợ nhân hỗn hợp độ chính xác (FP16 × INT4) [GPTQ paper](https://arxiv.org/abs/2210.17323).
- Chỉ lượng tử **trọng số**, không lượng tử activation; nghiên cứu tập trung vào tác vụ sinh văn bản [GPTQ paper](https://arxiv.org/abs/2210.17323).

## Liên quan
- [[AWQ (Activation-aware Weight Quantization)]]
- [[Post-Training Quantization]] — nhóm phương pháp mà GPTQ thuộc về
- [[Optimal Brain Quantization (OBQ)]] — nền bậc hai mà GPTQ mở rộng
- [[Nén mô hình ngôn ngữ lớn]]
- [[LLM Serving]] — GPTQ giảm số GPU và độ trễ sinh token khi phục vụ LLM