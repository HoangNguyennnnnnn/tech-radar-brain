---
type: concept
source_count: 2
sources:
- 2026-07-23_220513147_Matryoshka
- 2026-06-21_SOTA_RAG_Variants_Overview
status: draft
summary: Kỹ thuật học biểu diễn vector đa tỉ lệ lồng nhau, giúp giảm kích thước embedding
  mà không làm giảm độ chính xác.
tags:
- type/concept
updated: '2026-10-03'
aliases:
- Matryoshka Representation Learning
- MRL
- Matryoshka Representations
---

# Matryoshka Representation Learning (MRL)

- **Type:** Kỹ thuật Biểu diễn Vector & Nén Không gian Đặc trưng (Vector Embedding Compression Technique)
- **Biến thể:** MRL-E, MRL-AC, MRL-8boost / MRL-8+16boost
- **Tóm tắt:** Matryoshka Representation Learning (MRL) cho phép học các biểu diễn vector đa tỉ lệ (multi-scale [[Thuật toán — Embeddings (EmbeddingGemma)|embeddings]]) lồng nhau, giúp giảm kích thước embedding tới $14\times$ trên [[ImageNet Benchmark and Datasets|ImageNet-1K]] mà không làm giảm độ chính xác.

**Matryoshka Representation Learning** (MRL) (arXiv 2205.13147, Aditya Kusupati et al.) là phương pháp huấn luyện biểu diễn linh hoạt, cho phép một embedding duy nhất tự thích ứng với các ràng buộc tài nguyên tính toán khác nhau của các tác vụ downstream mà không cần phải huấn luyện lại hoặc phát sinh thêm chi phí khi triển khai (inference/deployment).

## Matryoshka Representations — đặc điểm của biểu diễn

**Matryoshka Representations** là các biểu diễn linh hoạt, đa dung lượng (multi-fidelity) được tạo ra bởi MRL. Chúng được thiết kế để chứa đựng thông tin ở nhiều mức độ chi tiết khác nhau trong cùng một vector embedding duy nhất.

*   **Cấu trúc lồng nhau (Nested Structure):** Tương tự như búp bê Matryoshka, các m-chiều đầu tiên của một Matryoshka Representation là một vector chiều thấp giàu thông tin. Vector này có độ chính xác tương đương với một biểu diễn m-chiều được huấn luyện độc lập, nhưng không tốn thêm chi phí huấn luyện.
*   **[[Coarse-to-fine representations]]:** Lượng thông tin trong biểu diễn tăng lên theo số chiều được sử dụng, tạo ra một biểu diễn từ thô đến tinh. Các chiều đầu tiên cung cấp thông tin tổng quát, trong khi việc bổ sung thêm chiều sẽ cung cấp các chi tiết tinh tế hơn.
*   **Đa dung lượng (Multi-fidelity):** Cung cấp sự linh hoạt cho phép hệ thống lựa chọn số chiều phù hợp nhất dựa trên các ràng buộc về tài nguyên và yêu cầu độ chính xác của tác vụ.

Nhờ các đặc tính này, Matryoshka Representations cho phép [[Adaptive Deployment (MRL)]] và [[Adaptive Retrieval (MRL)]] mà không cần thêm chi phí huấn luyện hoặc triển khai đáng kể. Chúng đảm bảo sự cân bằng gần tối ưu giữa độ chính xác và chi phí tính toán (accuracy-vs-compute trade-off), làm cho chúng trở thành một thành phần lý tưởng cho các hệ thống [[Machine Learning]] trong thế giới thực.

## Cơ chế cốt lõi

MRL học các biểu diễn từ thô đến tinh bằng cách lồng ghép thông tin có độ chi tiết khác nhau vào trong cùng một vector biểu diễn cao chiều duy nhất:

- **Học đa quy mô (Multi-scale)**: MRL tối ưu hóa các vector biểu diễn bằng cách thực hiện học đa quy mô thông qua việc tối ưu hóa các vector có kích thước thấp hơn (nested dimensions) theo cấu trúc lồng nhau (nested fashion) với số lượng $O(\log(d))$.
- **Hàm mất mát lồng nhau**: MRL sử dụng tập hợp các kích thước biểu diễn $M$ (với $|M| \le \lfloor \log(d) \rfloor$, ví dụ: $M = \{8, 16, \dots, 2048\}$) và tối ưu hóa hàm mất mát (loss function) tổng hợp cho từng kích thước $m \in M$ bằng cách sử dụng các bộ phân loại tuyến tính riêng biệt.
- **Triển khai thích ứng ([[Adaptive Deployment (MRL)]])**: Cho phép sử dụng các phần đầu của vector biểu diễn (ví dụ: $m$ chiều đầu tiên) để thực hiện các tác vụ như phân loại hoặc truy xuất với chi phí tính toán linh hoạt mà không cần huấn luyện lại.
- **Chia sẻ trọng số (Weight-tying)**: MRL có thể áp dụng kỹ thuật chia sẻ trọng số giữa các bộ phân loại tuyến tính (biến thể MRL-E) để giảm chi phí bộ nhớ trong quá trình huấn luyện.

## Kiến trúc và Phương pháp Tối ưu hóa

Matryoshka Representation Learning (MRL) được thiết kế dựa trên ý tưởng búp bê Nga, nơi các chiều vector nhỏ hơn nằm gọn bên trong các chiều vector lớn hơn. Cụ thể, tập hợp các chiều không gian lồng nhau được tối ưu hóa cho ResNet50 bao gồm:
\[ M = \{8, 16, 32, 64, 128, 256, 512, 1024, 2048\} \]
Trong khi đó, đối với ViT-B/16 và BERT-Base, các chiều lồng nhau được chọn là:
\[ M = \{12, 24, 48, 96, 192, 384, 768\} \]

Độ phức tạp của tập hợp các chiều được chọn $M$ thỏa mãn điều kiện lực lượng tập hợp nhỏ hơn logarit của tổng số chiều $d$:
\[ |M| \leq \lfloor \log(d) \rfloor \]

Các biến thể huấn luyện của MRL bao gồm:
- **MRL chuẩn:** Thêm các đầu ra tuyến tính (fully connected heads) tương ứng với từng kích thước trong $M$, gây ra khoảng $8\text{MB}$ chi phí lưu trữ phụ trội so với mô hình gốc.
- **MRL-E:** Sử dụng chung một đầu ra duy nhất (shared head) cho lớp fully connected cuối cùng, giúp loại bỏ hoàn toàn chi phí lưu trữ phụ trội so với ResNet50.
- **MRL-8boost / MRL-8+16boost:** Các biến thể tăng cường trọng số tầm quan trọng tương ứng với vector trọng số tầm quan trọng $c_m$ trong khoảng $M = [2, 1, 1, 1, 1, 1, 1, 1, 1]$ hoặc $M = [2, 1.5, 1, 1, 1, 1, 1, 1, 1]$, giúp cải thiện độ chính xác Top-1 tới $3\%$ ở chiều $d = 8$.

## Khả năng mở rộng đa phương thức

MRL có khả năng thích ứng mượt mà trên nhiều quy mô dữ liệu, kiến trúc và phương thức khác nhau:
- **Dữ liệu quy mô Web**: Thử nghiệm thành công trên ImageNet, JFT-300M và dữ liệu ALIGN.
- **Đa phương thức**:
  - **Vision**: ViT, ResNet.
  - **Vision + Language**: ALIGN.
  - **Language**: BERT.

## Cấu hình Thực nghiệm và Hiệu năng

Các mô hình sử dụng ResNet50 trên [[ImageNet Benchmark and Datasets|ImageNet-1K]] (khoảng $1.3\text{M}$ mẫu huấn luyện, $50\text{K}$ mẫu truy vấn qua $1000$ lớp) được huấn luyện với tốc độ học $0.475$ dùng lịch trình cyclic, kích thước batch $256$ mỗi GPU, hệ số momentum $0.9$, bộ tối ưu hóa SGD cùng weight decay $1e-4$. Các thực nghiệm tìm kiếm lân cận gần nhất gần đúng ([[Approximate Nearest Neighbor]] Search) sử dụng chỉ mục HNSW (với tham số $M = 32$) chạy trên CPU Intel Xeon $2.20\text{GHz}$ $24$ nhân, trong khi tìm kiếm chính xác thực hiện trên $2\times$ GPU [[NVIDIA]] A100-SXM4 ($40\text{GB}$ RAM mỗi card) với CUDA 11.0.

Độ phức tạp tính toán thời gian tìm kiếm được phân định rõ giữa tìm kiếm chính xác và tìm kiếm qua HNSW:
- **Tìm kiếm chính xác (Exact Search):** $\mathcal{O}(dkN)$
- **Tìm kiếm HNSW:** $\mathcal{O}(dk \log(N))$

Trong đó $N$ là kích thước cơ sở dữ liệu, $d$ là kích thước biểu diễn, và $k$ là số lượng láng giềng.

Bảng so sánh hiệu năng của các mô hình MRL tại các kích thước biểu diễn khác nhau trên tập kiểm tra bao gồm:

| Mô hình | Kích thước Biểu diễn ($d$) | Top-1 Accuracy (%) | Độ đo / Ghi chú |
| :--- | :--- | :--- | :--- |
| ALIGN (Gốc) | 12 | 11.90% | [[Cosine similarity]]: $0.27$ |
| ALIGN-MRL | 12 | 43.57% | [[Cosine similarity]]: $0.49$ |
| JFT-ViT | 12 | 27.07% | - |
| JFT-ViT-MRL | 12 | 53.61% | - |
| JFT-ViT-MRL-E | 12 | 51.54% | - |
| ALIGN (Gốc) | 768 | 68.00% | - |
| ALIGN-MRL | 768 | 67.85% | - |
| JFT-ViT | 768 | 72.10% | - |
| JFT-ViT-MRL | 768 | 71.85% | - |
| JFT-ViT-MRL-E | 768 | 71.31% | - |
| BERT-FF (Baseline) | 12 | 60.12% | MLM validation accuracy |
| BERT-MRL | 12 | 59.92% | MLM validation accuracy |
| BERT-FF (Baseline) | 768 | 65.54% | MLM validation accuracy |
| BERT-MRL | 768 | 65.00% | MLM validation accuracy |

## Phân loại thích ứng ([[Adaptive Classification (MRL)]])

Sử dụng các cascade thích ứng với các biểu diễn kích thước thay đổi, giúp giảm đáng kể chiều dài trung bình của embedding cần thiết để đạt được một mức độ chính xác mục tiêu.
- **[[ImageNet Benchmark and Datasets|ImageNet-1K]]**: Đạt kích thước biểu diễn nhỏ hơn tới $14\times$ ở cùng mức độ chính xác so với các baseline được huấn luyện độc lập.
- Mô hình MRL-AC đạt độ chính xác $76.30\%$, tương đương mô hình Feed-Forward cố định $512$ chiều trong khi kích thước kỳ vọng chỉ khoảng $37$ chiều.

## Truy hồi thích ứng ([[Adaptive Retrieval (MRL)]])

**Quy trình:** Khi nhận được truy vấn, hệ thống thực hiện lọc ứng viên (shortlisting) bằng cách sử dụng $m$ chiều đầu tiên của embedding truy vấn, sau đó sử dụng nhiều chiều hơn để sắp xếp lại (re-ranking) tập hợp kết quả thu gọn. Kết hợp MRL với truy hồi thích ứng và phân loại thích ứng cho phép hệ thống đạt được hiệu suất vượt trội. Hệ thống truy hồi thích ứng sử dụng chiều lọc ngắn (shortlist dimension $D_s$) và chiều truy hồi đầy đủ ($D_r$). Tóm tắt của paper nêu mức tăng tốc thực tế (wall-clock time) tới $14\times$ trên ImageNet-1K và ImageNet-4K, và tăng tốc lý thuyết tới $128\times$ (tính theo FLOPS) so với truy xuất một lần (single-shot) mà không làm giảm độ chính xác; chi tiết từng tập:

- Trên [[ImageNet Benchmark and Datasets|ImageNet-1K]] ($1.3\text{M}$ mẫu database, $50\text{K}$ mẫu query), hệ thống [[Adaptive Retrieval (MRL)]] với $D_s = 16$ và $D_r = 2048$ đạt độ chính xác Top-1 tương đương tìm kiếm đơn nhịp (single-shot retrieval) với $d = 2048$, nhưng tiết kiệm khoảng $128\times$ chi phí FLOPs lý thuyết và tăng tốc độ thực tế lên tới $14\times$ wall-clock time.
- Trên [[ImageNet Benchmark and Datasets|ImageNet-4K]] (~$4.2\text{M}$ mẫu database, ~$200\text{K}$ mẫu query qua $4202$ lớp), phương pháp mang lại tốc độ lý thuyết nhanh hơn $\sim 32\times$ và tốc độ thực tế nhanh hơn $\sim 6\times$. Chi phí tìm kiếm chính xác cho ImageNet-4K là $8.6\text{ GFLOPs}$ mỗi query (so với $2.6\text{ GFLOPs}$ của ResNet50 trên [[ImageNet Benchmark and Datasets|ImageNet-1K]]).

Các cấu hình tầng lọc (shortlist cascade) với kích thước biểu diễn $d = 8$ cho kết quả cụ thể:
- Cascade `200→100→50→25→10`: Top-1 đạt $70.22\%$, mAP@10 đạt $64.06\%$.
- Cascade `400→200→50→25→10`: Top-1 đạt $70.46\%$, mAP@10 đạt $64.43\%$.
- Cascade `800→400→200→50→10`: Top-1 đạt $70.58\%$, mAP@10 đạt $64.62\%$.

## Đánh giá Oracle và Học liên tục Long-tail

Phân tích tập xác thực [[ImageNet Benchmark and Datasets|ImageNet-1K]] cho thấy có $18.46\%$ mẫu bị dự đoán sai ở mọi kích thước biểu diễn (luôn sai), trong khi $81.54\%$ còn lại cấu thành độ chính xác Oracle. Tỷ lệ mẫu được dự đoán đúng lần đầu tiên tại các kích thước lần lượt là: $67.46\%$ ($d=8$), $8.78\%$ ($d=16$), $2.58\%$ ($d=32$), $1.35\%$ ($d=64$), $0.64\%$ ($d=128$), $0.31\%$ ($d=256$), $0.20\%$ ($d=512$), $0.12\%$ ($d=1024$), và $0.06\%$ ($d=2048$).

Trong các thiết lập học liên tục long-tail (phân loại long-tail few-shot), MRL giúp cải thiện độ chính xác tới $2\%$ cho các lớp mới thuộc phần đuôi phân bố (novel-tail classes) nhờ khả năng chia sẻ thông tin ngữ nghĩa tốt hơn giữa các chiều biểu diễn, đồng thời giữ nguyên độ bền vững (robustness) của embedding gốc; hiệu năng trên ImageNet-A tăng thêm $0.6\%$ (tương đương mức tăng tương đối $20\%$).

## Nguồn
- Paper gốc: [arXiv:2205.13147](https://arxiv.org/abs/2205.13147) - Matryoshka Representation Learning (NeurIPS 2022).
- Mã nguồn và các mô hình tiền huấn luyện: [GitHub RAIVNLab/MRL](https://github.com/RAIVNLab/MRL)

## Liên quan
- [[Adaptive Classification (MRL)]]
- [[Adaptive Retrieval (MRL)]]
- [[Adaptive Deployment (MRL)]]
- [[Coarse-to-fine representations]]
- [[Embedding Cache]]
- [[Latent Context Compilation]]
- [[Encoder-decoder compressor]]
- [[Nén mô hình ngôn ngữ lớn]]
- [[Transformer (deep learning)]]
- [[Tối ưu hóa Kiến trúc Transformer và Mô hình Hỗn hợp Chuyên gia (MoE)]]
- [[Machine Learning]]
- [[Modular RAG]]
- [[Retrieval Augmented Generation]]
