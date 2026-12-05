---
type: concept
tags:
- type/concept
sources:
- 2026-10-04_arxiv_260903602_SV-WAM_An_Efficient_Surround-V
updated: '2026-12-06'
status: draft
source_count: 1
aliases:
- Surround-View World-Action Model
summary: "SV-WAM là mô hình world-action dùng quan sát từ 6 camera, kết hợp giám sát dự đoán video nhưng bỏ nhánh video khi triển khai."
---

# SV-WAM
**Type:** Mô hình world-action (WAM)
**Summary:** Mô hình world-action hiệu quả sử dụng quan sát surround-view từ sáu camera, kết hợp giám sát huấn luyện bằng dự đoán video tương lai nhưng loại bỏ nhánh video khi triển khai để tối ưu suy luận.
**Aliases:** Surround-View World-Action Model

## Tổng quan và Kiến trúc
SV-WAM là một [[World-Action Models|World-Action Model]] được thiết kế để lập kế hoạch quỹ đạo lái xe dựa trên quan sát từ sáu camera (surround-view). Mô hình sử dụng dự đoán video tương lai (future-video prediction) như một dạng giám sát huấn luyện dày đặc (dense training supervision) cho việc học hành động trong một mô hình sinh thành dùng chung, thay vì sử dụng nó làm đầu ra tại thời điểm suy luận.

Kiến trúc của SV-WAM bao gồm bốn thành phần chính:
1. **Input tokenization**: Mã hóa đầu vào.
2. **Surround-view world–action model**: Mô hình cốt lõi.
3. [[Drivable-area compliance regularizer]]: Bộ điều chuẩn tuân thủ vùng lái được.
4. **Cơ chế inference**: Loại bỏ nhánh future-video để tăng hiệu quả.

Về mặt kỹ thuật, SV-WAM sử dụng backbone video diffusion-transformer (DiT) là Wan2.2-5B với khoảng 5 tỷ tham số và 30 blocks. Mô hình chỉ thêm các MLP tokenizers nhỏ cho action và ego-state. Để mã hóa video, SV-WAM sử dụng frozen 3D causal VAE encoder từ Wan2.2-TI2V-5B.

## Đặc tả Dữ liệu và Tiền xử lý
SV-WAM sử dụng $N_{\mathrm{cam}}=6$ camera với $H=4$ khung hình lịch sử, mỗi view được resize về $448\times 224$. Các quan sát lịch sử và mục tiêu video tương lai được lấy mẫu ở tần số $2\,\mathrm{Hz}$ (khoảng thời gian $0.5\,\mathrm{s}$).

**Trạng thái ego ($s_{t}$):**
Được biểu diễn bằng vector 8 chiều $s_{t}=[c_{t}^{1},c_{t}^{2},c_{t}^{3},c_{t}^{4},v_{t}^{x},v_{t}^{y},a_{t}^{x},a_{t}^{y}]\in\mathbb{R}^{8}$, trong đó $c_{t}$ là lệnh lái xe one-hot 4 chiều. Các thành phần liên tục $(v^{x},v^{y},a^{x},a^{y})$ được chuẩn hóa min-max về $[-1,1]$ theo công thức:
\[\tilde{s}=2(s-s_{\min})/(s_{\max}-s_{\min})-1\]
Với $s_{\min}=(-2.0,-0.5,-5.1,-5.4)$ và $s_{\max}=(20.4,0.5,3.6,5.6)$, kết quả được clip trong khoảng $[-1,1]$.

**Action target ($a_{k}$):**
Được định nghĩa là $a_{k}=(\Delta x_{k},\Delta y_{k},\Delta\psi_{k})$ với giới hạn $a_{\min}=(0,-0.5,-8^{\circ})$ và $a_{\max}=(8,0.5,8^{\circ})$. Công thức chuẩn hóa:
\[\tilde{a}=2(a-a_{\min})/(a_{\max}-a_{\min})-1\]
(Không clip các giá trị ngoài phạm vi định mức). Mô hình dự đoán $K=12$ action tokens tương lai, trong đó 8 token đầu tiên tạo thành quỹ đạo $4\,\mathrm{s}$ tiêu chuẩn của [[NAVSIM]].

**Signed distance field (SDF):**
Được xây dựng trên lưới cục bộ $x\in[-20,80]\,\mathrm{m}$, $y\in[-40,40]\,\mathrm{m}$ với độ phân giải $0.5\,\mathrm{m}$.

## Cơ chế Huấn luyện
SV-WAM áp dụng flow-matching training với lịch trình flow bị dịch chuyển (shifted flow schedule) để tạo ra các token nhiễu $\mathcal{A}_{t}$ và $\mathcal{V}^{\mathrm{fut}}_{t}$ từ $A_{0}$ và $Z_{0}^{\mathrm{fut}}$. Lịch trình flow shifted được tính bằng:
\[t=\frac{\alpha u}{1+(\alpha-1)u}\]
Với $u\sim\mathcal{U}(0,1)$ và hệ số flow-shift $\alpha=5.0$.

Mô hình sử dụng [[Action-centered causal mask]] để tạo ra sự phân tách xác suất:
\[p_{\theta}(A_{0},Z_{0}^{\mathrm{fut}}\mid\Omega)=p_{\theta}(A_{0}\mid\Omega)p_{\theta}(Z_{0}^{\mathrm{fut}}\mid\Omega,A_{0})\]

**Hàm mất mát:**
Các trường vận tốc mục tiêu được xác định bởi $v_{a}^{\star}=\epsilon_{a}-A_{0}$ và $v_{z}^{\star}=\epsilon_{z}-Z_{0}^{\mathrm{fut}}$. Transformer bị mặt nạ $f_{\theta}$ dự đoán $(\hat{v}_{a},\hat{v}_{z})=f_{\theta}(\mathcal{Y}_{t},t)$.
- Hàm mất mát [[Flow Matching|flow matching]]: $\mathcal{L}_{\mathrm{fm}}=\lambda_{\mathrm{act}}\left\|\hat{v}_{a}-v_{a}^{\star}\right\|_{2}^{2} + \lambda_{\mathrm{vid}}\left\|\hat{v}_{z}-v_{z}^{\star}\right\|_{2}^{2}$ với $\lambda_{\mathrm{act}}:\lambda_{\mathrm{vid}}=1:1$.
- Mục tiêu huấn luyện tổng thể: $\mathcal{L}=\mathcal{L}_{\mathrm{fm}}+\lambda_{\mathrm{dac}}\mathcal{L}_{\mathrm{dac}}$.

**Cấu hình huấn luyện:**
- **Dữ liệu:** NAVSIM trainval.
- **Thiết lập:** 16 GPU H800, AdamW, batch size 80, learning rate $10^{-4}$, weight decay $10^{-2}$, 10k iterations.
- **Fine-tune:** 1k iterations, effective batch size 640, learning rate giảm dần từ $10^{-5}$ xuống $10^{-6}$.
- **Thời gian:** Mỗi giai đoạn mất khoảng 24 giờ.

## Suy luận và Tối ưu hóa
Tại bước inference, SV-WAM thực hiện lập kế hoạch chỉ dựa trên hành động (action-only planning) bằng cách loại bỏ nhánh future-video. Chuỗi đầu vào trở thành $\mathcal{Y}^{\mathrm{act}}_{t}=[\mathcal{S},\mathcal{V}^{\mathrm{ref}},\mathcal{A}_{t}]$ và vận tốc hành động được dự đoán bởi $\hat{v}_{a}=f_{\theta}(\mathcal{Y}^{\mathrm{act}}_{t},t)$.

Để tăng hiệu quả, mô hình:
- Tái sử dụng cached condition prefix qua các bước khử nhiễu.
- Khử nhiễu 12 action tokens trong hai bước flow.
- Việc loại bỏ nhánh future-video dưới causal mask không làm thay đổi hiệu suất lập kế hoạch.

## Đánh giá Hiệu năng
### Kết quả Benchmark
SV-WAM đạt kết quả cao trên nhiều tập dữ liệu:

| Benchmark | Chỉ số chính | Chi tiết |
| :--- | :--- | :--- |
| **NAVSIMv2** | [[EPDMS]] 91.0 | Kết quả trên tập navtest |
| **NAVSIMv1** | PDMS 90.2 | NC 98.6, DAC 98.6, EP 83.9, TTC 95.1, C 100.0 |
| **NAVSIMv2 navhard (S1)** | [[EPDMS]] 36.1 | NC 96.6, DAC 94.9, DDC 98.8, TLC 99.8, EP 82.5, TTC 96.9, LK 97.1, HC 97.8, EC 84.4 |
| **NAVSIMv2 navhard (S2)** | [[EPDMS]] 36.1 | NC 82.9, DAC 75.8, DDC 84.3, TLC 98.0, EP 82.1, TTC 79.1, LK 48.2, HC 96.4, EC 80.1 |
| **[[nuScenes]] (Zero-shot)** | L2 Error 0.89 m | Collision Rate 0.16% |

**Chi tiết trên [[nuScenes]]:**
- L2 displacement error: 0.89 m (1s: 0.31, 2s: 0.80, 3s: 1.57).
- Collision Rate: 0.16% (1s: 0.07, 2s: 0.13, 3s: 0.27).

### Ablation Study
**Ảnh hưởng của các thành phần (trên NAVSIMv2):**
- Không Video Sup, không DAC-reg, không FT: DAC 93.4, [[EPDMS]] 83.1.
- Có Video Sup: DAC 95.6, [[EPDMS]] 87.7.
- Có Video Sup + DAC-reg: DAC 98.6, [[EPDMS]] 90.1.
- Đầy đủ (Video Sup + DAC-reg + FT): DAC 98.8, [[EPDMS]] 91.0.

**Các yếu tố khác:**
- **Số lượng action tokens:** 12 tokens đạt [[EPDMS]] cao nhất (91.0) so với 8 tokens (90.4) và 16 tokens (90.5).
- **Trọng số $\lambda_{\mathrm{dac}}$:** 0.01 và 0.05 đạt [[EPDMS]] 91.0; 0.1 làm giảm xuống 90.5.
- **Batch size fine-tuning:** 640 đạt [[EPDMS]] 91.0; 1280 đạt 90.9; 320 đạt 90.4.
- **Causal mask:** Khi có mask, 2 bước suy luận đạt [[EPDMS]] cao nhất (91.0). Khi không có mask, tăng bước suy luận từ 2 lên 10 mới cải thiện [[EPDMS]] từ 87.3 lên 88.2.

## Phân tích Độ trễ và So sánh
### Độ trễ suy luận (Latency)
Đo trên NVIDIA H20 (batch size 1, bf16):
- **Action-only:** $341.6 \pm 2.1$ ms (Vis. Enc: 174.7 ms, Core Gen: 151.4 ms, Other: 15.5 ms).
- **Kích hoạt future-video branch:** $848.0 \pm 1.8$ ms.
- **Giải mã optional future-video VAE:** Tăng thêm $1394.3 \pm 3.3$ ms.

**So sánh độ trễ tổng cộng trên H20:**
| Model | Total Latency (ms) | Vis. Enc. | Core Gen. | Other |
| :--- | :--- | :--- | :--- | :--- |
| **SV-WAM** | $341.6 \pm 2.1$ | 174.7 | 151.4 | 15.5 |
| **DriveVLA-W0** | $514.9 \pm 3.8$ | 76.6 | 369.0 | 69.3 |
| **PWM** | $552.3 \pm 5.4$ | 210.2 | 336.0 | 6.1 |
| **Epona** | $1148.8 \pm 4.5$ | 725.4 | 415.2 | 8.2 |
| **DriveLaW** | $1383.3 \pm 19.7$ | 459.7 | 663.7 | 259.9 |

**Hiệu năng trên GPU H800:**
- **Action-only (deployed):** Total $\sim 176$ ms (Input Enc $\sim 53$ ms, Core Gen $\sim 123$ ms), Speedup $\sim 4.4\times$.
- **Joint action–video:** Total $\sim 776$ ms (Input Enc $\sim 135$ ms, Core Gen $\sim 201$ ms, VAE Dec $\sim 428$ ms), Speedup $1.0\times$.
- Tốc độ pipeline từ preprocessed-input-to-trajectory đạt xấp xỉ $2\text{ Hz}$.

### Phân tích định tính
- **Độ bao phủ camera:** Sử dụng full $C \times 6$ coverage cung cấp ngữ cảnh phía sau và hai bên, giúp quỹ đạo gần ground-truth và tâm làn đường hơn so với $C \times 1$ và $C \times 3$.
- **Attention:** Các action tokens chú ý mạnh nhất vào view front-left và rear khi thực hiện các quyết định phương ngang (lateral decisions).
- **So sánh:** SV-WAM duy trì quỹ đạo gần ground-truth nhất và tránh va chạm tốt hơn Epona và PWM trong thử nghiệm zero-shot in-house. Trong khi DriveLaW và DriveVLA-W0 chỉ dùng front-view ($C \times 1$), SV-WAM dùng surround-view ($C \times 6$).
- **Hạn chế:** Các trường hợp thất bại chung của SV-WAM, DriveLaW và DriveVLA-W0 bao gồm: hình học rẽ trái mơ hồ, tín hiệu giao thông bị mưa che khuất, và gia tốc quá thận trọng sau đèn xanh.