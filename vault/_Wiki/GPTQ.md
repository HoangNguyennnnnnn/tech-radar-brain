---
type: concept
aliases:
- GPTQ Quantization
tags:
- type/concept
sources:
- 2026-09-19_arxiv_221017323_GPTQ_Accurate_Post-Training_Qu
updated: '2026-12-06'
status: draft
source_count: 1
summary: 'PTQ một lần cho trọng số LLM dựa trên thông tin bậc hai (mở rộng OBQ): OPT-175B
  xuống 3–4 bit trong ~4 giờ GPU, gần như không mất perplexity.'
---

# GPTQ

**GPTQ** (còn gọi là *One-shot Second-order Weight Quantization* hay *Second-order Approximation for LLM Quantization*) là phương pháp **[[Post-Training Quantization]]** *một lần* (one-shot) cho **trọng số** của [[Large Language Model|mô hình ngôn ngữ lớn]] / [[Transformer (deep learning)|Transformer]] sinh (GPT/OPT/BLOOM), dựa trên **thông tin bậc hai xấp xỉ**: nó mở rộng [[Optimal Brain Quantization (OBQ)]] để chạy được ở quy mô trăm tỷ tham số [GPTQ paper](https://arxiv.org/abs/2210.17323). Tên ghép họ mô hình [[OPT (Open Pre-trained Transformer)|OPT]] với viết tắt PTQ. Tác giả: Elias Frantar, Saleh Ashkboos, Torsten Hoefler, Dan Alistarh (IST Austria, ETH Zurich, NeuralMagic) — ICLR 2023; mã nguồn: https://github.com/IST-DASLab/gptq.

GPTQ nén các mô hình công khai lớn xuống 3 hoặc 4 bit mỗi trọng số trên một GPU trong khoảng 4 giờ với suy giảm độ chính xác gần như không đáng kể — tăng hơn gấp đôi mức nén so với các phương pháp định lượng một lần trước đây ở cùng độ chính xác, và lượng tử hóa được mô hình lớn gấp 100 lần so với [[ZeroQuant]]. Nhờ đó, một mô hình 175 tỷ tham số (như [[OPT (Open Pre-trained Transformer)|OPT-175B]] hoặc BLOOM-176B) có thể thực thi tác vụ sinh ngôn ngữ trên một GPU duy nhất; ở chế độ định lượng cực đoan xuống ~2 bit hoặc ternary, phương pháp vẫn giữ độ chính xác hợp lý và mở đường cho các triển khai phần cứng tùy chỉnh như FPGA.

## Vấn đề
- Tham số GPT3-175B chiếm 326GB ở FP16 → vượt mọi GPU đơn, suy luận phải chạy đa GPU [GPTQ paper](https://arxiv.org/abs/2210.17323).
- PTQ chính xác (AdaRound, BRECQ, OBQ) khó mở rộng tới hàng tỷ tham số; các công trình cho mô hình lớn ([[ZeroQuant]], LLM.int8(), nuQmm) chỉ làm tròn tới mức gần nhất (**[[RTN (Round-to-Nearest)|RTN]]**) — ổn ở 8-bit nhưng mất chính xác khi nén mạnh hơn [GPTQ paper](https://arxiv.org/abs/2210.17323).

## Phương pháp
[[Layer-wise quantization|Lượng tử từng lớp]]: với trọng số $\mathbf{W}$ và đầu vào lớp $\mathbf{X}$ của vài mẫu hiệu chỉnh, tìm $\text{argmin}_{\mathbf{\widehat{W}}}\,||\mathbf{W}\mathbf{X}-\mathbf{\widehat{W}}\mathbf{X}||_{2}^{2}$; lưới lượng tử cố định trước. Khởi điểm là OBQ (lượng tử từng trọng số theo thứ tự tham lam, bù sai số cho trọng số còn lại; chi phí $O(d_{\text{row}}\cdot d_{\text{col}}^{3})$). GPTQ thêm 3 bước [GPTQ paper](https://arxiv.org/abs/2210.17323):

1. **Arbitrary Order Insight (Chia sẻ thứ tự lượng tử hóa)** — thứ tự tham lam chỉ hơn thứ tự bất kỳ một chút trên lớp lớn, nên GPTQ lượng tử **mọi hàng trong ma trận $\mathbf{W}$ theo cùng một thứ tự cột** mà vẫn đạt sai số bình phương cuối cùng tương tự giải pháp gốc. Vì ma trận Hessian $\mathbf{H}_{F}$ chỉ phụ thuộc vào đầu vào lớp $\mathbf{X}_{F}$ vốn giống nhau cho mọi hàng, $\mathbf{H}_{F}^{-1}$ dùng chung cho tất cả các hàng và chỉ cần cập nhật đúng $d_{\text{col}}$ lần (một lần mỗi cột) thay vì $d_{\text{row}}\cdot d_{\text{col}}$ lần → chi phí giảm xuống $O(\max\,\{d_{\text{row}}\cdot d_{\text{col}}^{2},d_{\text{col}}^{3}\})$, nhanh hơn $\min\,\{d_{\text{row}},d_{\text{col}}\}$ lần.
2. **Lazy Batch-Updates (Cập nhật theo lô lười)** — cách làm trực tiếp sau từng cột có tỷ lệ tính toán trên truy cập bộ nhớ thấp nên bị nghẽn băng thông bộ nhớ GPU. GPTQ xử lý từng khối $B=128$ cột một lần: chỉ giữ các cập nhật trong khối đó và khối $B\times B$ tương ứng của $\mathbf{H}^{-1}$, rồi mới cập nhật toàn cục $\mathbf{H}^{-1}$ và $\mathbf{W}$ sau khi xong khối. Phép cập nhật đa trọng số cho tập chỉ số $Q$ là:

$$\bm{\delta}_{F}=-(\mathbf{w}_{Q}-\text{quant}(\mathbf{w}_{Q}))([\mathbf{H}_{F}^{-1}]_{QQ})^{-1}(\mathbf{H}_{F}^{-1})_{:,Q}$$

$$\mathbf{H}_{-Q}^{-1}=\Big(\mathbf{H}^{-1}-\mathbf{H}^{-1}_{:,Q}([\mathbf{H}^{-1}]_{QQ})^{-1}\mathbf{H}^{-1}_{Q,:}\Big)_{-Q}$$

   Kỹ thuật này không giảm lượng tính toán lý thuyết nhưng giải quyết nút thắt băng thông bộ nhớ, nhanh hơn khoảng một bậc độ lớn trên mô hình rất lớn.
3. **Cholesky Reformulation (Ổn định số học và Dampening)** — trên các mô hình lớn hơn vài tỷ tham số, sai số số học tích lũy từ các phép cập nhật lặp lại gần như chắc chắn làm $\mathbf{H}_{F}^{-1}$ mất tính xác định dương (trở nên bất định) ở ít nhất vài lớp, khiến việc cập nhật trọng số sai hướng và làm hỏng kết quả lượng tử hóa lớp đó. Trong khi mô hình nhỏ chỉ cần *dampening* bằng cách cộng hằng số $\lambda$ = 1% trung bình đường chéo của $\mathbf{H}$ vào các phần tử đường chéo, với mô hình khổng lồ GPTQ tính trước mọi thông tin cần từ $\mathbf{H}^{-1}$ bằng phân rã Cholesky $\text{Cholesky}(\mathbf{H}^{-1})^{\top}$ trên:

$$\mathbf{H}^{-1}=(2\mathbf{X}\mathbf{X}^{\top}+\lambda\mathbf{I})^{-1}$$

   kết hợp dampening nhẹ $\lambda$ để đảm bảo ổn định số học và tăng thêm tốc độ thực thi.

Toàn bộ [[Bản đồ — Thuật toán & Kỹ thuật (toàn bộ)|thuật toán]] dùng $\mathbf{H}^{-1}$ đã phân rã Cholesky và khối $B$ cột (Algorithm 1 trong paper) [GPTQ paper](https://arxiv.org/abs/2210.17323). Trong khối $B$ bắt đầu tại cột $i$, sai số lượng tử hóa của cột $j$ và cập nhật các trọng số còn lại được tính theo:

$$\mathbf{E}_{:,j-i}\leftarrow(\mathbf{W}_{:,j}-\mathbf{Q}_{:,j})/[\mathbf{H}^{-1}]_{jj}$$

$$\mathbf{W}_{:,j:(i+B)}\leftarrow\mathbf{W}_{:,j:(i+B)}-\mathbf{E}_{:,j-i}\cdot\mathbf{H}^{-1}_{j,j:(i+B)}$$

và cập nhật toàn bộ $\mathbf{W}_{:,(i+B):}$ sau khi kết thúc khối.

**Tương thích lưới và Grouping:** GPTQ tương thích với hầu hết mọi lựa chọn quantization grid, chẳng hạn *standard grouping* trên các nhóm $g$ trọng số liên tiếp. Các tham số nhóm có thể được xác định ngay trong quá trình lượng tử hóa từng tầng dựa trên các trọng số cập nhật mới nhất, giúp cải thiện rõ rệt độ chính xác ở mức bit thấp.

## Thiết lập thực nghiệm
- PyTorch + [[Hugging Face]] ([[OPT (Open Pre-trained Transformer)|OPT]], BLOOM); mọi mô hình, kể cả 175B, lượng tử trên **1 GPU NVIDIA A100 80GB**.
- Dữ liệu hiệu chỉnh (*task-agnostic*): **128 đoạn ngẫu nhiên × 2048 token từ tập huấn luyện C4** — không dùng dữ liệu đặc thù của tác vụ, nên kết quả trên tác vụ hạ nguồn đều ở chế độ *zero-shot* (riêng đánh giá perplexity trên tập C4 không hoàn toàn là zero-shot do dữ liệu hiệu chỉnh được lấy mẫu từ tập huấn luyện C4).
- Lưới per-row asymmetric min-max (như LLM.int8()); nạp từng Transformer block (6 lớp) vào GPU tại một thời điểm để tích lũy Hessian lớp và lượng tử hóa; đầu vào mỗi lớp lấy từ mô hình **đã lượng tử một phần** (cải thiện rõ, chi phí không đáng kể).
- Baseline chính: [[RTN (Round-to-Nearest)|RTN]] trên đúng lưới đó [GPTQ paper](https://arxiv.org/abs/2210.17323).

## Kết quả chính
| | Mô hình | FP16 | RTN 4-bit | GPTQ 4-bit | RTN 3-bit | GPTQ 3-bit |
|---|---|---|---|---|---|---|
| Perplexity WikiText2 | OPT-175B | 8.34 | 10.54 | 8.37 | 7.3e3 | 8.68 |
| Perplexity WikiText2 | BLOOM-176B | 8.11 | 8.37 | 8.21 | 571 | 8.64 |

- **Thời gian lượng tử** (1 A100): mô hình 1–3B trong vài phút · OPT-13B 20.9 phút · OPT-30B 44.9 phút · OPT-66B 1.6 giờ · OPT-175B 4.2 giờ · BLOOM-176B 3.8 giờ. So sánh: ZeroQuant-LKD mất 3 giờ cho mô hình 1.3B (GPTQ xử lý mô hình lớn gấp 100 lần trong khoảng 4 giờ), còn AdaQuant mất khoảng 1 giờ trên mô hình nhỏ so với dưới 1 phút ở GPTQ [GPTQ paper](https://arxiv.org/abs/2210.17323).
- Ở **4-bit**, trên OPT-175B và BLOOM-176B các mô hình GPTQ chỉ chênh lệch perplexity $\leq 0.25$ so với full-precision (riêng OPT-175B chỉ tăng 0.03 trên WikiText2, trong khi RTN tăng 2.2 và kém cả mô hình 13B FP16). Ở **3-bit**, RTN sụp đổ còn GPTQ vẫn giữ tốt trên hầu hết tác vụ khi chỉ mất khoảng $0.3\text{–}0.6$ điểm perplexity cho mức nén $>5\times$. Mô hình càng lớn càng dễ lượng tử (ngoại lệ OPT-66B, nhiều unit chết ở các lớp đầu) [GPTQ paper](https://arxiv.org/abs/2210.17323).
- **Grouping** (lượng tử độc lập từng nhóm $g$ trọng số liên tiếp) cải thiện rõ 3-bit trên mô hình lớn nhất và giảm suy giảm 4-bit trên mô hình cỡ trung [GPTQ paper](https://arxiv.org/abs/2210.17323):

| Cấu hình grouping | Chi phí bit bổ sung | Cải thiện perplexity trung bình | Độ lệch còn lại so với mô hình không nén |
|---|---|---|---|
| Group-size 1024 (`g1024`) | $\approx 0.02$ bit | Giảm khoảng $0.2$ | — |
| Group-size 128 (`g128`) | $\approx 0.15$ bit | Giảm thêm khoảng $0.1$ | Chỉ còn cách $0.1\text{–}0.3$ |

- **Lượng tử cực độ**: ~2.2 bit (`g128`) tăng perplexity dưới 1.5; ~2.6 bit (`g32`) tăng 0.6–0.7; **ternary** (−1, 0, +1; `g8`) cho OPT-175B đạt 9.20 perplexity WikiText2 (giảm dưới 1 điểm) [GPTQ paper](https://arxiv.org/abs/2210.17323).
- **Mô hình nhỏ và Vision**: trên ResNet18/50, GPTQ ngang PTQ tốt nhất ở 4-bit, hơi kém nhẹ ở 3-bit, nhưng mất dưới 1 phút thay vì khoảng 1 giờ; so với OBQ trên BERT-base và OPT-125M thì 4-bit tương đương, 3-bit nhỉnh hơn [GPTQ paper](https://arxiv.org/abs/2210.17323).
- **Zero-shot** (LAMBADA, ARC Easy và Challenge, PIQA): cùng xu hướng — ở 4-bit RTN hoạt động tương đối ổn, ở 3-bit RTN sụp đổ còn GPTQ vẫn giữ độ chính xác tốt [GPTQ paper](https://arxiv.org/abs/2210.17323).

## Suy luận thực tế
- **Bộ nhớ**: OPT-175B 3-bit GPTQ chiếm khoảng **63GB** (embedding và output layer giữ FP16) cộng thêm khoảng **9GB** [[KV Cache]] (lưu lịch sử keys và values) cho tối đa 2048 token → vừa đủ **1 GPU A100 80GB** (FP16 cần 5×A100; 8-bit LLM.int8() cần 3×A100) [GPTQ paper](https://arxiv.org/abs/2210.17323).
- **Kernel suy luận sinh văn bản (memory-bound)**: tác giả phát triển kernel nhân ma-trận-lượng-tử × vector-FP16 cho phép giải lượng tử động các trọng số khi cần mà không cần lượng tử activation. Ở thiết lập batch-size nhỏ (như batchsize 1), phép nhân ma trận-vector bị giới hạn bởi băng thông bộ nhớ nên đọc ít dữ liệu hơn giúp tăng tốc rõ rệt (khoảng $3.25\times$ trên A100 và $4.5\times$ trên A6000) [GPTQ paper](https://arxiv.org/abs/2210.17323):

| GPU | FP16 | GPTQ 3-bit | Tăng tốc | Số GPU |
|---|---|---|---|---|
| A100 80GB | 230 ms/token | 71 ms/token | 3.24× | 5 → 1 |
| A6000 48GB | 589 ms/token | 130 ms/token | 4.53× | 8 → 2 |

- **Tác vụ không sinh văn bản / batch lớn (compute-bound)**: chi phí giải nén ma trận trước khi nhân ma trận-ma trận rất nhỏ — mất $< 1.5$ ms trên A100 và $< 3$ ms trên A6000, so với $76$ ms trên A100 và $365$ ms trên A6000 cho phép tính lớp FC2 của OPT-175B tiếp theo với batchsize $16 \times 1024$ token.

## Hạn chế (theo tác giả)
- Tăng tốc đến từ **giảm di chuyển bộ nhớ**, không giảm lượng tính toán lý thuyết / chi phí tính toán — phần cứng phổ biến chưa hỗ trợ nhân hỗn hợp độ chính xác (FP16 × INT4) [GPTQ paper](https://arxiv.org/abs/2210.17323).
- Chỉ lượng tử **trọng số**, không lượng tử activation; nghiên cứu tập trung vào tác vụ sinh văn bản [GPTQ paper](https://arxiv.org/abs/2210.17323).

## Liên quan
- [[Kỹ thuật Tokenization và Biểu diễn Không gian Vector trong LLM]]
- [[GPTQ — Bảng số liệu (nguồn)]]
- [[AWQ (Activation-aware Weight Quantization)]]
- [[Post-Training Quantization]] — nhóm phương pháp mà GPTQ thuộc về
- [[Optimal Brain Quantization (OBQ)]] — nền bậc hai mà GPTQ mở rộng
- [[Layer-wise quantization]]
- [[ZeroQuant]]
- [[RTN (Round-to-Nearest)]]
- [[Nén mô hình ngôn ngữ lớn]]
- [[LLM Serving]] — GPTQ giảm số GPU và độ trễ sinh token khi phục vụ LLM