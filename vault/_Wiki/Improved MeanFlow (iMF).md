---
aliases:
- iMF
source_count: 4
sources:
- '[[2026-07-24_ImprovedMeanFlow|2026-07-24 ImprovedMeanFlow]]'
- '[[2026-07-24_ImprovedMeanFlow]]'
- '[[2026-07-23_220513147_Matryoshka]]'
- '[[2026-06-23_Everything_a_Senior_Engineer_Needs_to_Kn]]'
status: evergreen
summary: Phương pháp iMF cải tiến MeanFlow (MF) để giải quyết mục tiêu huấn luyện
  và CFG, đạt 1.72 FID với 1-NFE trên ImageNet 256×256 mà không cần chắt lọc.
tags:
- type/concept
type: concept
updated: '2026-07-24'
---

- **Type**: Mô hình tạo sinh dòng chảy / Fastforward Generative Model
- **Summary**: Phương pháp Improved MeanFlow (iMF) cải tiến khung làm việc [[MeanFlow]] (MF) gốc nhằm giải quyết thách thức về mục tiêu huấn luyện phụ thuộc mạng và cơ chế Classifier-Free Guidance (CFG) cố định scale. iMF đạt 1.72 FID chỉ với 1 bước đánh giá hàm (1-NFE) trên ImageNet 256×256 khi huấn luyện từ đầu không qua chắt lọc (distillation).
- **Authors**: Zhengyang Geng, Yiyang Lu, Zongze Wu, Eli Shechtman, J. Zico Kolter, Kaiming He (CMU, MIT, Adobe, THU - arXiv:2512.02012v1 [cs.CV], 2025).
- **Aliases**: iMF, Improved [[MeanFlow]], improved MeanFlow (iMF)

## Nền tảng và Công thức Cốt lõi

Phương pháp [[Flow Matching]] (FM) học trường vận tốc di chuyển từ phân phối tiền nghiệm $p_{\text{prior}}$ sang phân phối dữ liệu $p_{\text{data}}$ qua lịch trình tuyến tính:
$$z_t = (1-t)x + t e, \quad x \sim p_{\text{data}}, \quad e \sim p_{\text{prior}}$$

Vận tốc điều kiện $v_c = e - x$. FM tối ưu hóa mạng $v_\theta$ thông qua v-loss:
$$\mathcal{L}_{\text{FM}} = \mathbb{E}_{t,x,e} \| v_\theta(z_t, t) - (e - x) \|^2$$

Mô hình [[MeanFlow]] (MF) định nghĩa trường vận tốc trung bình $u(z_t, r, t)$ giữa hai thời điểm $r$ và $t$:
$$u(z_t, r, t) \triangleq \frac{1}{t-r} \int_r^t v(z_\tau) d\tau$$

Để tránh việc tích phân phức tạp khi huấn luyện, MF sử dụng đẳng thức [[MeanFlow]] Identity:
$$u(z_t) = v(z_t) - (t-r) \frac{d}{dt} u(z_t)$$
trong đó đạo hàm theo thời gian $\frac{d}{dt} u(z_t)$ được tính bằng Tích chập Jacobian-Vector (JVP):
$$\frac{d}{dt} u(z_t) = \partial_z u(z_t) v(z_t) + \partial_t u(z_t) \triangleq \mathrm{JVP}(u; v)$$

### Hạn chế của MeanFlow (MF) gốc
1. **Mục tiêu phụ thuộc mạng**: MF gốc thay thế vận tốc lề $v(z_t)$ bằng vận tốc điều kiện $v_c = e - x$ và $u$ bằng dự đoán mạng $u_\theta$, tạo ra mục tiêu huấn luyện:
   $$u_{\text{tgt}} = (e - x) - (t-r) \mathrm{JVP}(u_\theta; e - x)$$
   $$\mathcal{L}_{\text{MF}} = \mathbb{E}_{t,r,x,e} \| u_\theta - \mathrm{sg}(u_{\text{tgt}}) \|^2$$
   Do đầu vào của hàm hợp chứa $e - x$ (không chỉ $z_t$), bài toán không phải là một bài toán hồi quy chuẩn, dẫn đến phương sai rất cao và hàm mất mát không giảm theo thời gian huấn luyện.
2. **Guidance cố định**: MF gốc cố định hệ số Classifier-Free Guidance (CFG) $\omega$ trước khi huấn luyện, làm mất đi tính linh hoạt khi suy luận.

## Các Cải tiến Chính trong Improved MeanFlow (iMF)

### 1. Re-parameterization: MeanFlow dưới dạng v-loss
iMF biến đổi đẳng thức MeanFlow Identity thành bài toán dự đoán vận tốc tức thời $v(z_t)$:
$$v(z_t) = u(z_t) + (t-r) \frac{d}{dt} u(z_t)$$

Định nghĩa hàm hợp tái tham số $V_\theta$:
$$V_\theta(z_t) \triangleq u_\theta(z_t) + (t-r) \mathrm{JVP}_{\text{sg}}(u_\theta; v_\theta)$$

Hàm mục tiêu trở thành hồi quy v-loss chuẩn với mục tiêu độc lập mạng $(e - x)$:
$$\mathcal{L}_{\text{iMF}} = \mathbb{E}_{t,r,x,e} \| V_\theta(z_t) - (e - x) \|^2$$

Để xác định $v_\theta$ làm đầu vào cho JVP:
- **Biến thể Điều kiện biên (Boundary condition)**: Sử dụng quan hệ $v(z_t, t) \equiv u(z_t, t, t)$, do đó $v_\theta(z_t, t) = u_\theta(z_t, t, t)$ mà không tốn thêm tham số.
- **Biến thể Auxiliary v-head**: Thêm một head phụ chung bộ nhớ ngoại trừ $L=8$ lớp cuối để dự đoán $v_\theta$, kết hợp loss phụ $\mathcal{L}_{\text{aux}} = \| v_\theta - (e - x) \|^2$. Head này chỉ dùng khi huấn luyện.

### 2. Linh hoạt hóa Classifier-Free Guidance (CFG)
iMF đưa scale $\omega$ và khoảng thời gian áp dụng CFG $[t_{\min}, t_{\max}]$ vào làm điều kiện đầu vào của mạng: $\Omega = \{\omega, t_{\min}, t_{\max}\}$.
Vận tốc guidance được tính:
$$v_{\text{cfg}} = (e - x) + \left(1 - \frac{1}{\omega}\right) \left( u_\theta(z_t \mid t, t, c) - u_\theta(z_t \mid t, t, \emptyset) \right)$$
- Khi huấn luyện, $\omega$ được lấy mẫu ngẫu nhiên từ phân phối lũy thừa $\omega \sim p(\omega) \propto \omega^{-\beta}$ ($\beta = 1$ hoặc $2$) trên khoảng $[1.0, 8.0]$.
- Khoảng CFG: $t_{\min} \sim U[0, 0.5]$ và $t_{\max} \sim U[0.5, 1.0]$. Khi $t \notin [t_{\min}, t_{\max}]$, đặt $\omega = 1.0$.

### 3. In-Context Conditioning & Cải tiến Kiến trúc
- **Loại bỏ `adaLN-zero`**: Thay thế cơ chế cộng embedding của `adaLN-zero` bằng việc nối các token điều kiện theo chiều chuỗi (In-context conditioning).
- **Phân bổ Token điều kiện**: 8 token cho nhãn lớp $c$, 4 token cho thời gian $(r, t)$, 4 token cho CFG scale $\omega$, và 4 token cho CFG interval.
- **Tối ưu dung lượng**: Giảm 1/3 số lượng tham số so với baseline `adaLN-zero` (ví dụ iMF-B/2 giảm từ 133M xuống 89M).
- **Thành phần bổ sung**: Tích hợp SwiGLU, RMSnorm, RoPE (Rotary Position Embedding) giới thiệu từ [[Attention Is All You Need]], zero residual-block initialization ($\gamma = 0$) và khởi tạo trọng số tuyến tính $\mathcal{N}(0, \sigma^2)$ với $\sigma^2 = 0.1 / \text{fan\_in}$.

## Kết quả Thực nghiệm trên ImageNet 256×256

Mô hình hoạt động trên không gian tiềm ẩn VAE tokenizer (tạo ra latent $32 \times 32 \times 4$ từ ảnh $256 \times 256 \times 3$).

### 1. Phân tích Ablation Study (iMF-B/2, 240 epochs)
| Cấu hình / Cải tiến | FID (1-NFE w/o CFG) | FID (1-NFE w/ CFG) | Số tham số |
| :--- | :--- | :--- | :--- |
| **Original MF [12]** | 32.69 | 6.17 | 131M |
| **iMF $V_\theta$ (boundary condition)** | 29.42 | 5.97 | 131M |
| **iMF $V_\theta$ (auxiliary head)** | 30.76 | 5.68 | 131M |
| **+ $\omega$-condition** | 25.15 | 5.52 | 131M |
| **+ $\Omega$-condition (CFG interval)** | 20.95 | 4.57 | 131M |
| **In-context conditioning (no adaLN-zero)** | - | 4.09 | 89M |
| **+ SwiGLU, RMSnorm, RoPE** | - | 3.82 | 89M |
| **+ Huấn luyện dài hơn (640 epochs)** | - | 3.39 | 89M |

### 2. So sánh Hệ thống với Original MeanFlow (1-NFE)
| Model | Depth | Width | Tham số | GFLOPs | FID (1-NFE) ↓ | IS ↑ |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **MF-B/2** | 12 | 768 | 131M | 23.1 | 6.17 | 208.0 |
| **MF-M/2** | 16 | 1024 | 308M | 54.0 | 5.01 | 252.0 |
| **MF-L/2** | 24 | 1024 | 459M | 80.9 | 3.84 | 250.9 |
| **MF-XL/2** | 28 | 1152 | 676M | 119.0 | 3.43 | 247.5 |
| **iMF-B/2** | 12 | 768 | 89M | 24.9 | 3.39 | 255.3 |
| **iMF-M/2** | 24 | 768 | 174M | 49.9 | 2.27 | 257.7 |
| **iMF-L/2** | 32 | 1024 | 409M | 116.4 | 1.86 | 276.6 |
| **iMF-XL/2** | 48 | 1024 | 610M | 174.6 | **1.72** | **282.0** |

### 3. So sánh SoTA trên ImageNet 256×256 (Trained from scratch)
- **1-NFE**: iCT-XL/2 (34.24), Shortcut-XL/2 (10.60), MeanFlow-XL/2 (3.43), TiM-XL/2 (3.26), $\alpha$-Flow-XL/2+ (2.58), **iMF-XL/2 (1.72)**.
- **2-NFE**: iCT-XL/2 (20.30), IMM-XL/2 (7.77), MeanFlow-XL/2+ (2.20), $\alpha$-Flow-XL/2+ (1.95), **iMF-XL/2 (1.54)**.

## Liên kết Khái niệm
- [[Coarse-to-fine representations]]
- [[Matryoshka Representation Learning (MRL)]]
- [[Attention Is All You Need]]