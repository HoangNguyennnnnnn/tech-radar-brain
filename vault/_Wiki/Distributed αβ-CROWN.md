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
- Distributed alpha-beta-CROWN
- Distributed alphabeta-CROWN
- αβ-CROWN phân tán
summary: "Bộ kiểm chứng mạng nơ-ron chạy trên nhiều GPU (UIUC, 12/2026): chứng nhận bộ điều khiển Lyapunov nhanh ~30×, lần đầu kiểm chứng VLA 450M tham số"
---

# Distributed αβ-CROWN

**Distributed αβ-CROWN** mở rộng bộ kiểm chứng αβ-CROWN (đã thắng VNN-COMP) lên nhiều GPU và nhiều máy. Mục đích là chứng minh toán học nhanh hơn nhiều lần rằng một mạng nơ-ron luôn hành xử đúng trong cả một vùng đầu vào, và làm được những bài toán trước đây hết bộ nhớ. Nguồn: *Scaling Neural Network Verification with Distributed $\alpha\beta$-CROWN* ([arXiv 2612.06067](https://arxiv.org/abs/2612.06067), 03/12/2026).

- **Tác giả:** Lei Huang, Yifei Li, Xuanle Li, Raghav Chandrasekar (đóng góp ngang nhau), Robert Bates, Xiangru Zhong, Linshu Yang, Ketan Bhardwaj, Huan Zhang. Cơ quan: University of Illinois at Urbana-Champaign và Georgia Institute of Technology.
- Bài dài 24 trang, 17 hình, 19 bảng. Nhóm tác giả công bố một bộ benchmark "đủ khó" để đánh giá bộ kiểm chứng ở quy mô lớn.

> [!tip] Giải thích dễ hiểu (ví von, không từ nguồn)
> Kiểm chứng một mạng nơ-ron giống chứng minh "cánh đồng không có mìn". Việc gồm hai loại: **tính toán một lần dò rất nặng** (CROWN) và **chia cánh đồng thành hàng triệu ô rồi dò từng ô** (branch-and-bound). Trước đây chỉ một người làm (một GPU), mất cả ngày. Bài này chia **cả hai loại việc** cho 8–32 người mà không ai phải ngồi chờ ai, nên từ 2 ngày xuống 90 phút.

## Vấn đề

Kiểm chứng bài toán khó vẫn mất hàng giờ tới hàng ngày vì bộ kiểm chứng hiện đại không dùng được nhiều GPU (nền tảng: [[Kiểm chứng mạng nơ-ron]]). Hai thành phần lõi đều khó mở rộng:

- **Lan truyền chặn** ([[CROWN và α-CROWN (lan truyền chặn tuyến tính)]]) sinh ra các chặn tuyến tính lớn hơn nhiều so với chính mạng.
- **Branch-and-bound** ([[Branch-and-Bound trong kiểm chứng mạng nơ-ron]]) duyệt một cây tìm kiếm không đoán trước được, chỉ lộ ra lúc chạy.

## Ba thành phần

| | Objective-Parallel CROWN | Parallel α-CROWN | Scalable BaB |
|---|---|---|---|
| Đầu vào | Mạng và các miền | Mạng và các miền | Tính chất cần kiểm |
| Đầu ra | Chặn | Chặn chặt hơn | Kết luận đúng/sai |
| Trục chia việc | Mục tiêu chặn | Mục tiêu chặn | Các miền |
| Giúp mở rộng theo | Kích thước mạng | Kích thước mạng | Độ lớn của tìm kiếm BaB |

- Hai thành phần đầu song song hoá **một** phép tính chặn: chia các hàng ma trận A cho nhiều GPU, với α-CROWN thêm gradient checkpointing và chia nhỏ $\alpha$. Chi tiết: [[Objective-Parallel CROWN và Parallel α-CROWN]].
- Thành phần thứ ba cho nhiều worker cùng làm trên một frontier toàn cục (D3L), kèm batch động và pipeline bất đồng bộ. Chi tiết: [[Scalable Branch-and-Bound (D3L)]].
- Trong thí nghiệm, hai nhóm (song song hoá phép tính chặn, và song song hoá BaB) được đánh giá riêng.

## Kết quả

### 1. Bộ điều khiển nơ-ron Lyapunov (Scalable BaB, input split)

Chứng nhận 4 bộ điều khiển Cartpole và 4 bộ 2D-quadrotor (của Li et al., 2025) trên 32 GPU, chia thành 4 node × 8 GPU.

| Bộ điều khiển | 1 GPU (s) | 8 GPU | 16 GPU | 32 GPU |
|---|--:|:--:|:--:|:--:|
| Cartpole 1 | 72,345 | 7.64× | 15.13× | 29.88× |
| Cartpole 2 | 42,725 | 7.60× | 14.99× | 29.60× |
| Cartpole 3 | 61,088 | 7.61× | 15.11× | 29.83× |
| Cartpole 4 | 99,534 | 7.69× | 15.20× | 29.88× |
| 2D quadrotor 1 | 54,448 | 7.89× | 15.63× | 30.80× |
| 2D quadrotor 2 | 150,889 | 7.81× | 15.55× | 30.88× |
| 2D quadrotor 3 | 167,480 | 7.87× | 15.60× | 31.07× |
| 2D quadrotor 4 | 76,477 | 7.88× | 15.65× | 30.91× |

- Một GPU mất 12–47 giờ cho mỗi bộ điều khiển; 32 GPU chỉ còn 24–90 phút, tức nhanh **29.60–31.07×**, gần tuyến tính theo số GPU.
- Với 2D quadrotor, Li et al. (2025) báo cáo mất 29 giờ trên một GPU; bài này chứng nhận cả 4 bộ trong 30–90 phút.
- Số miền phải duyệt giữ nguyên trong phạm vi 0.3% ở mọi số GPU, nên mức tăng tốc là thật, không do tìm kiếm ít hơn.

### 2. Benchmark VNN-COMP đã làm khó hơn (Scalable BaB, activation split)

Các tính chất của ResNet CIFAR-100, TinyImageNet và ViT được nới rộng bán kính đầu vào để một GPU mất 7–58 phút, rồi chia thành ba nhóm theo thời gian chạy trên một GPU.

| Nhóm | Số ca | 1 GPU (s) | 8 GPU | 16 GPU | 32 GPU |
|---|:--:|--:|:--:|:--:|:--:|
| CIFAR-100 ngắn | 7 | 884 | 6.08× | 9.77× | 12.43× |
| CIFAR-100 vừa | 7 | 1,399 | 7.19× | 12.06× | 16.26× |
| CIFAR-100 dài | 7 | 2,118 | 8.59× | 14.72× | 21.20× |
| TinyImageNet ngắn | 5 | 1,159 | 6.67× | 10.28× | 13.05× |
| TinyImageNet vừa | 4 | 1,444 | 8.56× | 13.70× | 16.72× |
| TinyImageNet dài | 4 | 2,246 | 10.23× | 18.34× | 24.15× |
| ViT ngắn | 10 | 697 | 4.99× | 7.67× | 9.85× |
| ViT vừa | 9 | 1,353 | 6.58× | 10.53× | 14.71× |
| ViT dài | 9 | 2,272 | 7.95× | 13.60× | 19.33× |
| Thông lượng (1 ca CIFAR-100 chưa giải xong, miền/s) | 1 | 1,166 | 8.57× | 16.84× | 33.29× |

- Tìm kiếm càng dài thì tăng tốc càng tốt.
- Mọi lần chạy nhiều GPU chứng nhận đủ 64 ca; một GPU bỏ ngỏ 2 ca ViT, nên bảng chỉ tính 62 ca.
- Số miền duyệt đổi tối đa 1.10× từ 1 lên 32 GPU.

### 3. Parallel CROWN trên VGGNet (B200, batch 1, khúc mục tiêu 128)

| Ảnh | 1 GPU (s) | 8 GPU | 16 GPU | 32 GPU |
|---|--:|:--:|:--:|:--:|
| Terrier | 612.31 | 7.72× | 15.09× | 27.59× |
| Eel | 618.20 | 7.70× | 15.05× | 27.90× |
| Wardrobe | 617.30 | 7.66× | 15.01× | 26.63× |
| Hourglass (không chứng nhận được) | 937.45 | 7.70× | 15.06× | 29.15× |

- Với 3 ca được chứng nhận, 32 GPU rút thời gian CROWN từ 612–618 s xuống 22–23 s.
- Do dùng kernel GPU không tất định, chặn song song lệch so với một GPU tối đa $5\times10^{-6}$ ở các ca được chứng nhận (chặn nhỏ nhất là 1.16). Với Hourglass (chặn $-1.65\times10^{9}$), độ lệch tương đối tới $1.3\times10^{-3}$.
- Dùng kernel tất định thì 7 ca VGGNet, kể cả Hourglass, cho chặn trùng từng bit từ 1 đến 24 GPU L40S.

### 4. Parallel α-CROWN trên VGGNet: chứng nhận được tính chất mới

Mô hình là VGG-16 phân loại ImageNet, 138M tham số, ảnh $224\times224\times3$, bán kính $\ell_\infty$ từ $6.5\times10^{-6}$ đến $10^{-5}$. Chạy trên GPU RTX PRO 6000 Blackwell 96 GB, khúc $k=64$ (Toaster: 48). Chặn dưới cuối cùng dương nghĩa là tính chất được chứng nhận.

| Tính chất | 1 GPU, không checkpoint | 1 GPU, có checkpoint | 4 GPU | 8 GPU | 16 GPU | Chặn dưới |
|---|:--:|:--:|:--:|:--:|:--:|:--:|
| Yurt | OOM | 4,607 s | 1,381 s | 736 s | 423 s | +0.01274 |
| Mosquito net | OOM | OOM | 1,645 s | 921 s | 482 s | +0.24546 |
| Toaster | OOM | OOM | OOM | 3,586 s | 1,949 s | +0.20635 |
| Strawberry | OOM | OOM | OOM | 2,386 s | 1,150 s | +0.21840 |
| Seat belt | OOM | OOM | 1,523 s | 817 s | 412 s | +0.02015 |

Bộ nhớ đỉnh / bộ nhớ $\alpha$ mỗi GPU (GiB); bộ nhớ $\alpha$ gồm gradient, moment Adam và giá trị tốt nhất:

| Tính chất | 1 GPU | 4 GPU | 8 GPU | 16 GPU |
|---|:--:|:--:|:--:|:--:|
| Yurt | 83.7 / 24.9 | 66.8 / 6.6 | 63.9 / 3.4 | 62.6 / 2.1 |
| Mosquito net | OOM | 71.3 / 15.4 | 66.7 / 7.9 | 61.3 / 4.5 |
| Toaster | OOM | OOM | 88.1 / 48.2 | 66.9 / 25.5 |
| Strawberry | OOM | OOM | 85.0 / 28.2 | 74.2 / 15.7 |
| Seat belt | OOM | 77.7 / 20.5 | 68.9 / 10.8 | 64.5 / 6.1 |

- Không dùng checkpointing thì một GPU hết bộ nhớ ở cả 5 tính chất. Có checkpointing: 1 GPU chứng nhận được Yurt, 4 GPU chứng nhận 3 tính chất, 8 và 16 GPU chứng nhận cả 5.
- Gấp đôi số GPU nhanh hơn 1.74–2.07×; 16 GPU nhanh hơn 4 GPU 3.27–3.69×; Yurt trên 16 GPU nhanh hơn trên 1 GPU 10.9×.
- Chặn ghi nhận ở mọi lần cập nhật là như nhau với mọi số GPU, trừ Toaster: bản 8 và 16 GPU bắt đầu lệch từ lần cập nhật thứ 10, kết thúc ở +0.20635 và +0.20266.

### 5. Parallel CROWN trên mô hình robot SmolVLA-450M

SmolVLA là mô hình VLA nhận ảnh camera, trạng thái robot và câu lệnh, rồi xuất 50 hành động tiếp theo, mỗi hành động 6 thành phần. Nhóm tác giả cố định một ảnh tham chiếu $64\times64$, một trạng thái và một câu lệnh, rồi làm nhiễu một đầu vào trong bán kính $\epsilon$. Tính chất đúng nếu cả **300 thành phần hành động** đều nằm trong sai số $\delta$ quanh giá trị tham chiếu.

- **Nhiễu trạng thái robot:** $\|s-s^{*}\|_{\infty}\leq\epsilon$.
- **Nhiễu ảnh:** từng pixel nhiễu độc lập, $\|x-x^{*}\|_{\infty}\leq\epsilon$.
- **Độ sáng + tương phản:** mỗi pixel $x^{*}_{i}\mapsto c\,x^{*}_{i}+b$ với $|c-1|\leq\epsilon$ và $|b|\leq\epsilon$.

Kết quả trên GPU L40S (FP32, tắt TF32, khúc mục tiêu trung gian/cuối 512/64):

| Tính chất | $\epsilon$ | $\delta$ | 1 GPU (giờ) | 8 GPU | 16 GPU | 24 GPU |
|---|:--:|:--:|:--:|:--:|:--:|:--:|
| Nhiễu trạng thái robot | $1\times10^{-4}$ | $2\times10^{-3}$ | 12.55 | 7.52× | 13.99× | 20.43× |
| Độ sáng + tương phản | $3\times10^{-4}$ | $3.6\times10^{-4}$ | 20.19 | 7.34× | 13.57× | 19.85× |
| Nhiễu ảnh | $3\times10^{-6}$ | $1.1\times10^{-3}$ | 20.04 | 7.40× | 13.53× | 19.77× |

- Mọi số GPU đều chứng nhận đủ 3 tính chất. 24 GPU rút 12.5–20.2 giờ xuống còn 37–61 phút.
- Trên B200, 24 GPU nhanh hơn 18.80–21.52×. Ở kích thước ảnh gốc $512\times512$ của SmolVLA, tính chất nhiễu trạng thái robot ($\delta=1.4\times10^{-3}$) mất 34.43 giờ (123,946.2 s) trên 1 GPU và 95.98 phút (5,758.7 s) trên 24 GPU.
- Theo tác giả, đây là lần đầu chứng nhận được tính chất của một mô hình VLA hiện đại 450 triệu tham số.

## Điểm cần lưu ý (từ số liệu nguồn)

- **Thời gian khởi động bị loại khỏi các bảng** và tăng theo số GPU. Ví dụ CIFAR-100: trung bình 8.8 s trên 1 GPU, 35.1 s trên 32 GPU; ViT: 20.5 s và 50.6 s. α-CROWN trên VGGNet tốn trung bình 208.9 s khởi động.
- **Bài toán ngắn tăng tốc kém hơn**: ví dụ nhóm ViT ngắn chỉ 9.85× trên 32 GPU.
- Kiểm chứng VLA chỉ dùng CROWN (không α-CROWN), với bán kính nhiễu rất nhỏ ($10^{-4}$ trở xuống) và phần lớn trên ảnh $64\times64$ thay vì ảnh gốc.
- Mỗi ô trong bảng B200 của SmolVLA chỉ là một lần chạy; khoảng giá trị trong bài phản ánh sự khác nhau giữa các ca, không phải sai số lặp lại.
- Tác giả khai báo đã dùng nhiều công cụ AI tạo sinh (OpenAI Codex, Anthropic Claude Code) để hỗ trợ viết bài, lập trình và quy trình thí nghiệm, và chịu trách nhiệm về nội dung cuối.

## Liên quan

- [[Kiểm chứng mạng nơ-ron]]
- [[CROWN và α-CROWN (lan truyền chặn tuyến tính)]]
- [[Branch-and-Bound trong kiểm chứng mạng nơ-ron]]
- [[Objective-Parallel CROWN và Parallel α-CROWN]]
- [[Scalable Branch-and-Bound (D3L)]]