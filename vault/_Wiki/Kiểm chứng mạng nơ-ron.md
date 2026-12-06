---
type: concept
tags:
- type/concept
sources:
- 2026-12-06_arxiv_261206067_Scaling_Neural_Network_Verific
updated: '2026-12-06'
status: draft
source_count: 1
aliases:
- Neural Network Verification
- NNV
- Formal verification of neural networks
- Kiểm chứng hình thức mạng nơ-ron
summary: Chứng minh toán học một tính chất đúng với MỌI đầu vào trong một vùng, quy
  về bài toán tính chặn dưới/trên cho đầu ra của mạng
---

# Kiểm chứng mạng nơ-ron

**Kiểm chứng mạng nơ-ron** (neural network verification, NNV) kiểm tra một tính chất có đúng với **mọi** đầu vào trong một miền cho trước hay không, và cho ra bảo đảm hình thức (formal guarantee) về hành vi của mô hình ([arXiv 2612.06067](https://arxiv.org/abs/2612.06067)).

> [!tip] Khác kiểm thử thế nào (ví von, không từ nguồn)
> Kiểm thử giống thử 1.000 ảnh nhiễu và thấy mô hình đều đúng, nhưng ảnh thứ 1.001 vẫn có thể sai. Kiểm chứng giống chứng minh một định lý: với vô số ảnh nằm trong vùng nhiễu đó, mô hình **không thể** sai.

## Quy về bài toán tính chặn

Bài báo xét các tính chất viết dưới dạng chặn của tổ hợp tuyến tính các đầu ra. Cho đầu ra mạng $\mathbf{o}(\mathbf{x})\in\mathbb{R}^{n_{\mathrm{out}}}$, miền đầu vào $\mathcal{X}$ và ma trận đặc tả $\mathbf{C}\in\mathbb{R}^{m\times n_{\mathrm{out}}}$, đặt các **mục tiêu chặn** (bounding objectives) $\mathbf{g}(\mathbf{x}):=\mathbf{C}\mathbf{o}(\mathbf{x})$. Bài toán là tìm số $\boldsymbol{\ell},\mathbf{u}\in\mathbb{R}^{m}$ sao cho

$$\boldsymbol{\ell}\leq\mathbf{g}(\mathbf{x})\leq\mathbf{u},\qquad\forall\mathbf{x}\in\mathcal{X}.$$

(bất đẳng thức xét từng phần tử)

- Với tính chất $\mathbf{g}(\mathbf{x})\geq\mathbf{0}$: nếu tính được $\boldsymbol{\ell}\geq\mathbf{0}$ thì tính chất **được chứng nhận** (certified).
- Chặn dưới âm thì **chưa kết luận được**: có thể do chặn còn lỏng, không nhất thiết tính chất sai.
- Một **phản ví dụ** (counterexample) hợp lệ thì bác bỏ tính chất.

Cách tính chặn chính là [[CROWN và α-CROWN (lan truyền chặn tuyến tính)]]; khi một lần tính chặn chưa đủ chặt thì dùng [[Branch-and-Bound trong kiểm chứng mạng nơ-ron]] để chia nhỏ miền.

## Ví dụ tính chất trong bài

- **Robustness của bộ phân loại ảnh:** trong một quả cầu $\ell_\infty$ quanh ảnh gốc, nhãn dự đoán không đổi (VGG-16, ResNet, ViT).
- **Bộ điều khiển nơ-ron Lyapunov:** ghép bộ điều khiển nơ-ron với hàm Lyapunov học được $V$; chứng nhận nghĩa là chứng minh $V$ giảm dọc theo động lực vòng kín trên cả một vùng trạng thái, tức hệ tự ổn định.
- **Mô hình robot VLA:** khi đầu vào bị nhiễu trong bán kính $\epsilon$, mọi thành phần hành động vẫn nằm trong sai số $\delta$ quanh giá trị tham chiếu.

## Vì sao khó

Các bài toán khó vẫn mất hàng giờ đến hàng ngày, hoặc hết bộ nhớ, vì các bộ kiểm chứng hiện đại không tận dụng được nhiều GPU. Trên một GPU, chứng nhận một bộ điều khiển Lyapunov bằng αβ-CROWN mất 12 đến 47 giờ, còn mô hình nền lớn như VLA thì vướng cả bộ nhớ lẫn tính toán. αβ-CROWN là bộ kiểm chứng đã thắng cuộc thi VNN-COMP. Cách mở rộng lên nhiều GPU: [[Distributed αβ-CROWN]].

## Liên quan
- [[CROWN và α-CROWN (lan truyền chặn tuyến tính)]]
- [[Branch-and-Bound trong kiểm chứng mạng nơ-ron]]
- [[Distributed αβ-CROWN]]
- [[CEGAR (Counterexample-Guided Abstraction Refinement)]]