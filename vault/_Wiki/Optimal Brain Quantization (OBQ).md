---
type: concept
aliases:
- Thông tin đạo hàm bậc hai xấp xỉ
- OBQ
- Approximate Second-Order Information
tags:
- type/concept
sources:
- 2026-09-19_arxiv_221017323_GPTQ_Accurate_Post-Training_Qu
updated: '2026-09-20'
status: draft
source_count: 1
summary: 'Lượng tử hoá lớp-theo-lớp dựa trên Hessian 2XXᵀ (mở rộng Optimal Brain Surgeon):
  lượng tử từng trọng số và bù sai số cho trọng số còn lại — nền của GPTQ.'
---

# Optimal Brain Quantization (OBQ)

**Optimal Brain Quantization (OBQ)** (Frantar et al., 2022) là phương pháp
[[Post-Training Quantization]] lớp-theo-lớp, tổng quát hoá khung **Optimal Brain Surgeon (OBS)** —
vốn dùng thông tin bậc hai để cắt tỉa trọng số (Hassibi et al., 1993) — sang bài toán lượng tử hoá.
OBQ là nền "thông tin bậc hai xấp xỉ" mà [[GPTQ]] mở rộng [GPTQ paper](https://arxiv.org/abs/2210.17323).

## Bài toán lớp
Với trọng số $\mathbf{W}$ của một lớp tuyến tính và đầu vào $\mathbf{X}$ của vài mẫu hiệu chỉnh, tìm
trọng số lượng tử $\mathbf{\widehat{W}}$ cực tiểu
$||\mathbf{W}\mathbf{X}-\mathbf{\widehat{W}}\mathbf{X}||_{2}^{2}$. Lỗi này là tổng bình phương theo
từng hàng, nên OBQ xử lý mỗi hàng $\mathbf{w}$ độc lập [GPTQ paper](https://arxiv.org/abs/2210.17323).

## Cơ chế
Mục tiêu là hàm bậc hai với Hessian $\mathbf{H}_{F}=2\mathbf{X}_{F}\mathbf{X}_{F}^{\top}$ ($F$ = các
trọng số còn full-precision). OBQ lượng tử **từng trọng số một** theo thứ tự tham lam và **cập nhật
mọi trọng số chưa lượng tử** để bù sai số [GPTQ paper](https://arxiv.org/abs/2210.17323):

$$w_{q}=\text{argmin}_{w_{q}}\,\frac{(\text{quant}(w_{q})-w_{q})^{2}}{[\mathbf{H}_{F}^{-1}]_{qq}},\quad\bm{\delta}_{F}=-\frac{w_{q}-\text{quant}(w_{q})}{[\mathbf{H}_{F}^{-1}]_{qq}}\cdot(\mathbf{H}_{F}^{-1})_{:,q}$$

Sau mỗi bước, hàng và cột $q$ bị gỡ khỏi nghịch đảo Hessian bằng một bước khử Gauss (không tính lại
$\mathbf{H}^{-1}$ từ đầu) [GPTQ paper](https://arxiv.org/abs/2210.17323):

$$\mathbf{H}_{-q}^{-1}=\Big(\mathbf{H}^{-1}-\frac{1}{[\mathbf{H}^{-1}]_{qq}}\mathbf{H}^{-1}_{:,q}\mathbf{H}^{-1}_{q,:}\Big)_{-p}$$

## Giới hạn quy mô
Chi phí $O(d_{\text{row}}\cdot d_{\text{col}}^{3})$: lượng tử ResNet-50 (25M tham số) mất khoảng 1 giờ
trên 1 GPU — không mở rộng được tới mô hình hàng tỷ tham số [GPTQ paper](https://arxiv.org/abs/2210.17323). [[GPTQ]] giải quyết bằng 3 thay đổi:
lượng tử mọi hàng theo cùng thứ tự cột, cập nhật lười theo khối 128 cột, và phân rã Cholesky cho ổn
định số học — nhanh hơn hơn ba bậc độ lớn. So trực tiếp trên BERT-base và OPT-125M: 4-bit hai phương
pháp tương đương, 3-bit GPTQ nhỉnh hơn [GPTQ paper](https://arxiv.org/abs/2210.17323).

## Liên quan
- [[AWQ hay GPTQ — chọn mặc định cho model mới]]
- [[Phân tích Bài toán và Dữ liệu Định lượng trong OpenHermes-2.5]]
- [[GPTQ]] — mở rộng OBQ lên quy mô LLM
- [[Post-Training Quantization]]