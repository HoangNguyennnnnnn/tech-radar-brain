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
- CROWN
- α-CROWN
- alpha-CROWN
- Linear bound propagation
- Lan truyền chặn tuyến tính
summary: Thuật toán tính chặn đầu ra mạng nơ-ron bằng cách lan truyền ngược ma trận
  hệ số A từ đầu ra về đầu vào; α-CROWN tối ưu độ dốc nới lỏng ReLU cho chặn chặt
  hơn
---

# CROWN và α-CROWN (lan truyền chặn tuyến tính)

**CROWN** là thuật toán tính chặn dưới/trên cho đầu ra của mạng nơ-ron trên cả một vùng đầu vào, dùng trong [[Kiểm chứng mạng nơ-ron]]. **α-CROWN** là bản nâng cấp phổ biến: giữ nguyên trọng số mạng, tối ưu các tham số nới lỏng $\alpha$ để chặn chặt hơn. Mô tả dưới đây theo phần nền tảng của [arXiv 2612.06067](https://arxiv.org/abs/2612.06067).

> [!tip] Ý tưởng một câu (ví von, không từ nguồn)
> Thay vì tính đầu ra cho từng đầu vào, CROWN kẹp mỗi lớp phi tuyến giữa hai đường thẳng, rồi đẩy các đường thẳng đó ngược từ đầu ra về đầu vào. Cuối cùng được một công thức tuyến tính theo đầu vào, dễ tìm giá trị nhỏ nhất/lớn nhất trên cả vùng.

## Biểu thức chặn tuyến tính và ma trận A

Gọi $\mathbf{h}(\mathbf{x})\in\mathbb{R}^{n_t}$ là các **nơ-ron đích** (toàn bộ nơ-ron của một lớp, có thể là đầu vào hoặc đầu ra). CROWN giữ bất biến:

$$\mathbf{g}(\mathbf{x})\geq\underline{\mathbf{A}}\mathbf{h}(\mathbf{x})+\underline{\mathbf{d}},\qquad \mathbf{g}(\mathbf{x})\leq\overline{\mathbf{A}}\mathbf{h}(\mathbf{x})+\overline{\mathbf{d}},\qquad\forall\mathbf{x}\in\mathcal{X}.$$

- $\underline{\mathbf{A}},\overline{\mathbf{A}}\in\mathbb{R}^{m\times n_t}$ là **ma trận A**: mỗi hàng ứng với một mục tiêu chặn, mỗi cột ứng với một nơ-ron đích; $\underline{\mathbf{d}},\overline{\mathbf{d}}$ là độ lệch.
- Khi xử lý cùng lúc $B$ miền độc lập (ví dụ các bài toán con của branch-and-bound), các ma trận xếp thành tensor hình $[m,B,n_t]$.

## Lượt lan truyền ngược (bound backward)

Lượt đi từ đầu ra về đầu vào, mỗi bước một lớp, bắt đầu từ $\underline{\mathbf{A}}=\overline{\mathbf{A}}=\mathbf{C}$ và $\underline{\mathbf{d}}=\overline{\mathbf{d}}=\mathbf{0}$. Với $\mathbf{h}=f(\mathbf{h}')$:

$$\underline{\mathbf{A}}':=\operatorname{clampmult}(\underline{\mathbf{A}};\mathbf{R}^{-},\mathbf{R}^{+}),\quad \underline{\mathbf{d}}':=\underline{\mathbf{d}}+\operatorname{clampmult}(\underline{\mathbf{A}};\mathbf{b}^{-},\mathbf{b}^{+})$$
$$\overline{\mathbf{A}}':=\operatorname{clampmult}(\overline{\mathbf{A}};\mathbf{R}^{+},\mathbf{R}^{-}),\quad \overline{\mathbf{d}}':=\overline{\mathbf{d}}+\operatorname{clampmult}(\overline{\mathbf{A}};\mathbf{b}^{+},\mathbf{b}^{-})$$

với $\operatorname{clampmult}(\mathbf{A};\mathbf{P},\mathbf{N}):=\max(\mathbf{A},0)\,\mathbf{P}+\min(\mathbf{A},0)\,\mathbf{N}$, và $\mathbf{R}^{\pm},\mathbf{b}^{\pm}$ là bất kỳ cặp "đường kẹp" nào thỏa trên toàn $\mathcal{X}$:

$$\mathbf{R}^{-}\mathbf{h}'+\mathbf{b}^{-}\leq f(\mathbf{h}')\leq\mathbf{R}^{+}\mathbf{h}'+\mathbf{b}^{+}.$$

**Tính chất then chốt: độc lập theo hàng.** Mỗi hàng của kết quả chỉ phụ thuộc cùng hàng đó của đầu vào. Đây là chỗ [[Distributed αβ-CROWN]] khai thác để chia việc cho nhiều GPU.

## Cụ thể hoá chặn (concretization)

Khi đã có biểu thức theo chính đầu vào $\mathbf{x}$, bước concretize trả ra số cụ thể $(\boldsymbol{\ell},\mathbf{u}):=\operatorname{concretize}_{\mathcal{X}}(\underline{\mathbf{A}},\underline{\mathbf{d}},\overline{\mathbf{A}},\overline{\mathbf{d}})$, cũng độc lập theo hàng.

## Chặn trung gian (intermediate bounds)

Để dựng đường kẹp cho một lớp phi tuyến, cần biết chặn của giá trị trước kích hoạt ở lớp đó. CROWN tính chúng bằng **các lượt lan truyền khác**, chạy trên phần mạng tới lớp đó và bắt đầu từ ma trận đơn vị $\mathbf{I}$ (mỗi hàng chọn một nơ-ron). Các lượt này lại có thể cần chặn của lớp sớm hơn, nên CROWN giải đệ quy rồi mới chạy lượt cuối từ $\mathbf{C}$. Lượt sau chỉ dùng **vector chặn** của lượt trước, nên ma trận A của các lượt khác nhau không bao giờ tồn tại cùng lúc.

## α-CROWN

Với một ReLU có khoảng đầu vào cắt qua 0, mọi $\alpha\in[0,1]$ đều cho một đường kẹp dưới hợp lệ $\operatorname{ReLU}(z)\geq\alpha z$. α-CROWN biến các độ dốc này thành tham số tối ưu được (có thể khác nhau theo mục tiêu, miền và lượt), rồi tối đa hoá chặn dưới của lượt cuối:

$$\max_{0\leq\alpha\leq 1}\ \sum_{j,b}\ell_{jb}(\alpha).$$

**Cái giá về bộ nhớ:** tối ưu cần gradient qua toàn bộ quá trình lan truyền, nên mọi chặn tuyến tính trung gian phải được giữ lại. Chia bộ nhớ theo lớp không hiệu quả vì nhu cầu bộ nhớ mỗi lớp chênh nhau rất nhiều do cấu trúc đệ quy.

## Liên quan
- [[Kiểm chứng mạng nơ-ron]]
- [[Branch-and-Bound trong kiểm chứng mạng nơ-ron]]
- [[Objective-Parallel CROWN và Parallel α-CROWN]]
- [[Scalable Branch-and-Bound (D3L)]]
- [[Distributed αβ-CROWN]]