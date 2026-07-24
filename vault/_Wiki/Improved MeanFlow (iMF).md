---
source_count: 4
sources:
- '[[2026-07-24_ImprovedMeanFlow|2026-07-24 ImprovedMeanFlow]]'
- '[[2026-07-24_ImprovedMeanFlow]]'
- '[[2026-07-23_220513147_Matryoshka]]'
- '[[2026-06-23_Everything_a_Senior_Engineer_Needs_to_Kn]]'
status: evergreen
tags:
- type/concept
type: concept
updated: '2026-07-24'
---

# Improved MeanFlow (iMF)

- Type: Mô hình tạo sinh / Phương pháp học dòng chảy (Generative Model / Flow-based Method)
- Summary: Phương pháp cải tiến MeanFlow (iMF) giúp tối ưu hóa việc tạo sinh hình ảnh chất lượng cao chỉ với một lần đánh giá hàm (1-NFE) trên [[ImageNet Benchmark and Datasets]], đạt 1.72 FID.
- Aliases: iMF, Improved MeanFlow method, improved MeanFlow (iMF)

## Cơ sở Toán học và Công thức Cốt lõi
Phương pháp [[Flow Matching]] chuẩn học trường vận tốc di chuyển từ phân phối tiền nghiệm đến phân phối dữ liệu qua lịch trình tuyến tính $z_t = (1-t)x + t e$. Mạng $v_\theta$ được tối ưu thông qua v-loss:
\[ \mathcal{L} = \mathbb{E}_{t,x,e} \| v_\theta(z_t, t) - (e - x) \|^2 \]

Khái niệm [[MeanFlow]] định nghĩa trường vận tốc trung bình giữa hai thời điểm $r$ và $t$:
\[ u(z_t, r, t) = \frac{1}{t-r} \int_r^t v(z_\tau) d\tau \]
Identity của MeanFlow được biểu diễn qua phương trình:
\[ u(z_t) = v(z_t) - (t-r) \frac{d}{dt} u(z_t) \]
Đạo theo thời gian của $u$ được tính bằng tích chập Jacobian-vector JVP:
\[ \frac{d}{dt} u(z_t) = \partial_z u(z_t) v(z_t) + \partial_t u(z_t) \triangleq \mathrm{JVP}(u; v) \]

Mục tiêu tối ưu hóa gốc của MeanFlow sử dụng hàm mục tiêu:
\[ \mathbb{E}_{t,r,x,e} \| u_\theta - \mathrm{sg}(u_{\mathrm{tgt}}) \|^2 \]
với mục tiêu $u_{\mathrm{tgt}} = (e - x) - (t-r) \mathrm{JVP}(u_\theta; e-x)$. 

Để khắc phục hiện tượng mất ổn định và phương sai cao của hàm mất mát MeanFlow gốc, improved MeanFlow (iMF) định nghĩa hàm hợp tái tham số hóa $V_\theta$:
\[ V_\theta(z_t) \triangleq u_\theta(z_t) + (t-r) \mathrm{JVP}_{\mathrm{sg}}(u_\theta; v_\theta) \]
trong đó cả $u_\theta$ và $v_\theta$ đều nhận $z_t$ làm đầu vào duy nhất. Điều kiện biên được xác định bởi quan hệ $v(z_t, t) \equiv u(z_t, t, t)$.

## Kiến trúc và Cấu hình Biến thể
improved MeanFlow (iMF) cung cấp nhiều biến thể kiến trúc từ cơ bản đến siêu lớn (XL), vận hành trên không gian tiềm ẩn của VAE tokenizer (tạo ra latent kích thước $32 \times 32 \times 4$ từ ảnh $256 \times 256 \times 3$). Các mô hình được huấn luyện với kích thước batch 256 hoặc 1024, sử dụng bộ tối ưu hóa Adam (với tham số $\beta_1 = 0.9$, $\beta_2 = 0.95$), learning rate $0.0001$, warmup trong 10 epoch, trọng số suy giảm (weight decay) $0.0$, dropout $0.0$, và hệ số phân rã EMA $\mathrm{decay} = 0.9999$.

Các cải tiến kiến trúc như loại bỏ `adaLN-zero` giúp giảm 1/3 kích thước mô hình (từ 133M xuống 89M tham số cho cấu hình Base), đồng thời tích hợp chiến lược điều kiện hóa đa token (in-context conditioning) gồm 8 token cho class và 4 token cho mỗi điều kiện khác. Việc tích hợp các kỹ thuật [[Transformer (deep learning)]] hiện đại như SwiGLU, RMSnorm (Root mean square layer normalization), và RoPE nâng cao đáng kể chất lượng tạo sinh.

## Kết quả Hiệu năng và Benchmark
Thực nghiệm đánh giá thực hiện trên ImageNet độ phân giải $256 \times 256$ với 50.000 mẫu (`FID-50K`).

| Model | Độ sâu (Depth) | Chiều rộng (Width) | Số tham số | Gflops | FID (1-NFE) | Inception Score (IS) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **MF-B/2** | 12 | 768 | 131M | 23.1 | 6.17 | 208.0 |
| **MF-M/2** | 16 | 1024 | 308M | 54.0 | 5.01 | 252.0 |
| **MF-L/2** | 24 | 1024 | 459M | 80.9 | 3.84 | 250.9 |
| **MF-XL/2** | 28 | 1152 | 676M | 119.0 | 3.43 | 247.5 |
| **iMF-B/2** | 12 | 768 | 89M | 24.9 | 3.39 | 255.3 |
| **iMF-M/2** | 24 | 768 | 174M | 49.9 | 2.27 | 257.7 |
| **iMF-L/2** | 32 | 1024 | 409M | 116.4 | 1.86 | 276.6 |
| **iMF-XL/2** | 48 | 1024 | 610M | 174.6 | 1.72 | 282.0 |

Phương pháp đạt được 1.72 FID chỉ với một lần đánh giá hàm duy nhất (1-NFE) khi huấn luyện hoàn toàn từ đầu, mang lại cải thiện tương đối 50% so với MeanFlow nguyên bản. Khi nới lỏng NFE lên 2, iMF đạt mức FID là 1.54.

## Liên quan
- [[Flow Map Matching và Các Phương pháp Tạo sinh Dòng chảy]]
- [[ImageNet và Các Tài liệu Tham khảo Liên quan]]
- [[Các Mô hình Quỹ đạo và Dòng chảy Sinh ra Khác]]

## Cập nhật [2026-07-24]

## Cập nhật từ truy vấn (Reactive CEGAR)

> Câu hỏi: giải thích improved mean flow là gì ?

**Fact đã pin:**
- **Cơ chế "Funnel Retrieval"**: Một kỹ thuật cascade nhất quán cho phép tinh chỉnh danh sách ứng viên (shortlist) thông qua việc lặp lại quá trình xếp hạng lại (re-ranking) và lọc (shortlisting) với các biểu diễn có dung lượng tăng dần, giúp đạt độ chính xác tương đương single-shot 2048-dim với hiệu suất tính toán cao hơn 128 lần.
- **Khả năng phân tích "Hardness" của dữ liệu**: MRL có thể được sử dụng như một phương pháp để phân tích độ khó của việc phân loại giữa các thực thể và xác định các nút thắt thông tin (information bottlenecks) thông qua việc quan sát sự bất đồng (disagreement) giữa các kích thước biểu diễn khác nhau.
- **Tính chất nội suy (Interpolation behavior)**: Mặc dù MRL chỉ tối ưu hóa cho $O(\log(d))$ kích thước lồng nhau, các biểu diễn ở các kích thước trung gian (không được tối ưu trực tiếp) vẫn thể hiện hành vi nội suy thông tin, cung cấp sự linh hoạt tối đa cho việc triển khai thích ứng.

Improved Mean Flows: On the Challenges of Fastforward Generative Models
Zhengyang Geng1,2,3,* Yiyang Lu4,2,∗ Zongze Wu3 Eli Shechtman3 J. Zico Kolter1 Kaiming He2
1CMU 2MIT 3Adobe 4THU
Abstract
MeanFlow (MF) has recently been established as a frame-
work for one-step generative modeling. However, its “fastfor-
ward” nature introduces key challenges in both the training
objective and the guidance mechanism. First, the original
MF’s training target depends not only on the underlying
ground-truth fields but also on the network itself. To address
this issue, we recast the objective as a loss on the instanta-
neous velocity v, re-parameterized by a network that predicts
the average velocity u. Our reformulation yields a more stan-
dard regression problem and improves the training stability.
Second, the original MF fixes the classifier-free guidance
scale during training, which sacrifices flexibility. We tackle
this issue by formulating guidance as explicit condition-
ing variables, thereby retaining flexibility at test time. The
diverse conditions are processed through in-context condi-
tioning, which reduces model size and benefits performance.
Overall, ourimproved MeanFlow(iMF) method, trained en-
tirely from scratch, achieves1.72FID with a single function
evaluation (1-NFE) on ImageNet 256×256. iMF substan-
tially outperforms prior methods of this kind and closes the
gap with multi-step methods while using no distillation. We
hope our work will further advance fastforward generative
modeling as a stand-alone paradigm.
1. Introduction
Diffusion models [42, 18, 45] and their flow-based vari-
ants [30, 31, 1] are highly effective for generative modeling.
These models can be viewed as solving a differential equa-
tion (e.g.,an ODE) that maps a prior distribution to the data
distribution. Because these equations are typically solved
using multi-step numerical solvers, the generation process
requires a certain number of function evaluations (NFEs).
Recently, encouraging progress [46, 43, 11, 32, 10, 61,
12] has been made toward reducing sampling steps in
diffusion/flow-based models. Using the concept from physi-
cal simulation, these models can be thought of asfastforward
*Equal contribution. Part of this work was done when Z. Geng was
interning at Adobe and MIT, and when Y . Lu was interning at MIT.
(a) Original MeanFlow
 (b) Improved MeanFlow
Figure 1.Conceptual comparison. Original MeanFlow (MF) [ 12]
predictsaverage velocity u by a network uθ. As the ground-truth
u is unknown, original MF substitutes u with the network’s own
prediction. We show that the original MF objective is equivalent
to a loss on theinstantaneous velocity v (namely, v-loss), but re-
parameterized by the neural networkuθ (namely, u-pred), as shown
in(a). This re-parameterization, encompassed within the gray box,
is determined bythe MeanFlow identity[ 12]. This reformulation
reveals that the input to the compound function (in the gray box) is
not only the noisy data (here, z), but also the conditional velocity
(e−x ), which is not a standard regression problem. In(b), our
improved objective is conceptually v-loss re-parameterized by u-
pred, taking only the legitimate inputz.
approximations to the underlying differential equations. The
resulting fastforward models are capable of generating in a
very few or even one step. To achieve this goal, the training
objectives are formulated as look-ahead mappings that oper-
ate across large time intervals, and various approximations
have been proposed to address this challenging problem.
In this work, we take a deeper look at the recently pro-
posed MeanFlow (MF) framework [12]. In MF, instead of
learning theinstantaneous velocityfield (denoted by v) un-
derlying the ODE, the model learns anaverage velocityfield
(denoted by u) across time steps. To avoid infeasible inte-
gration during training, MF reformulates the problem into a
differential relation between the instantaneous and average
velocity fields. This relation,